#!/usr/bin/env python3
"""플랜테갤러리 스마트스토어를 네이버 커머스API로 다루는 도구.

  python naver.py ip                      이 컴퓨터의 인터넷 주소(커머스API센터에 등록할 IP)
  python naver.py key                     애플리케이션 ID와 시크릿 저장(화면에 보이지 않게 입력)
  python naver.py check                   연결 시험(조회만)
  python naver.py orders [--days 14]      보낼 주문 목록(조회만)
  python naver.py ship 송장.csv [--go]    송장 등록과 발송 처리. --go 없이는 미리보기만
  python naver.py questions [--days 14]   답 안 한 문의(조회만)
  python naver.py answer 상품|고객 문의번호 답변.txt [--go]

송장.csv 한 줄: 종류,번호,성함,송장번호
  종류가 '상품'이면 그 상품주문번호 하나만, '주문'이면 그 주문번호의 상품 줄 전부에 같은 송장을 넣는다.
키는 이 폴더가 아니라 사용자 폴더의 .naver-commerce.json 에만 저장한다. 저장소에 올리지 않는다.
"""
import argparse, base64, csv, getpass, json, os, re, sys, time
import urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = os.environ.get("NAVER_COMMERCE_BASE", "https://api.commerce.naver.com/external")
KEYFILE = Path(os.environ.get("NAVER_COMMERCE_KEY", Path.home() / ".naver-commerce.json"))
KST = timezone(timedelta(hours=9))
GAP = float(os.environ.get("NAVER_COMMERCE_GAP", "0.6"))  # 요청이 몰리면 네이버가 429로 막는다
PO = "/v1/pay-order/seller"


class Stop(Exception):
    """사람에게 그대로 보여 줄 안내."""


HINT = {
    "GW.IP_NOT_ALLOWED": "이 컴퓨터의 인터넷 주소가 등록되어 있지 않습니다. 'python naver.py ip'로 본 주소를 커머스API센터의 API호출 IP에 추가하세요.",
    "GW.AUTHN": "ID나 시크릿이 맞지 않거나, 애플리케이션이 휴면 상태입니다. 커머스API센터를 확인하세요.",
    "GW.NOT_FOUND": "없는 주소입니다. API 그룹 권한과 문서가 바뀌었는지 확인하세요.",
}


def stamp(d):
    return d.astimezone(KST).isoformat(timespec="milliseconds")


def sign(cid, secret, ms):
    import bcrypt
    # 22번째 salt 글자는 앞 2비트만 쓰인다. 최신 bcrypt는 남는 비트가 있으면 거절하므로(공식 예시 시크릿도 그렇다) 지운다.
    abc = "./ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    if len(secret) >= 29 and secret[28] in abc:
        secret = secret[:28] + abc[abc.index(secret[28]) & 0x30]
    return base64.b64encode(bcrypt.hashpw(f"{cid}_{ms}".encode(), secret.encode())).decode()


class Api:
    def __init__(self, cid, secret):
        self.cid, self.secret, self.token = cid, secret, None

    def _send(self, method, path, headers, data):
        time.sleep(GAP)
        req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
                return r.status, json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            raw = e.read()
            try:
                return e.code, json.loads(raw)
            except ValueError:
                return e.code, {"message": raw[:200].decode("utf-8", "replace")}
        except (urllib.error.URLError, TimeoutError) as e:
            raise Stop(f"네이버에 연결하지 못했습니다: {e}. 발송 처리 중이었다면 다시 하기 전에 네이버 화면을 먼저 확인하세요.")

    def login(self):
        ms = int(time.time() * 1000)
        try:
            s = sign(self.cid, self.secret, ms)
        except ImportError:
            raise Stop("bcrypt가 없습니다. 'python -m pip install bcrypt'를 먼저 실행하세요.")
        except ValueError:
            raise Stop("시크릿 모양이 맞지 않습니다. 커머스API센터에서 [보기]를 누른 뒤 $2a$로 시작하는 값을 다시 저장하세요.")
        form = {"client_id": self.cid, "timestamp": ms, "grant_type": "client_credentials", "client_secret_sign": s, "type": "SELF"}
        code, d = self._send("POST", "/v1/oauth2/token", {"Content-Type": "application/x-www-form-urlencoded"}, urllib.parse.urlencode(form).encode())
        if code != 200 or "access_token" not in d:
            self.fail(code, d)
        self.token = d["access_token"]

    def fail(self, code, d):
        c = str(d.get("code", ""))
        raise Stop(f"네이버 오류 {code} {c}: {d.get('message', '')} {HINT.get(c, '')}".strip())

    def call(self, method, path, query=None, body=None):
        if not self.token:
            self.login()
        if query:
            path += "?" + urllib.parse.urlencode(query, doseq=True)
        data = json.dumps(body, ensure_ascii=False).encode() if body is not None else None
        for n in range(4):
            h = {"Authorization": "Bearer " + self.token, "Accept": "application/json"}
            if data is not None:
                h["Content-Type"] = "application/json"
            code, d = self._send(method, path, h, data)
            if 200 <= code < 300:
                return d
            if code == 401 and n == 0:
                self.login()
            elif code == 429 and n < 3:  # 처리되지 않고 거절된 것이라 다시 보내도 된다
                time.sleep(GAP * 2 ** (n + 1))
            else:
                self.fail(code, d)
        self.fail(code, d)


def rows(d):
    """조회 응답의 모양(목록, contents/content)이 달라도 주문 줄만 꺼낸다."""
    if isinstance(d, list):
        return [r for x in d for r in rows(x)]
    if isinstance(d, dict):
        return [d] if isinstance(d.get("productOrder"), dict) else [r for v in d.values() for r in rows(v)]
    return []


def flat(r):
    p, o, v = r["productOrder"], r.get("order") or {}, r.get("delivery") or {}
    return dict(id=str(p.get("productOrderId", "")), order=str(o.get("orderId", "")), status=p.get("productOrderStatus"),
                claim=p.get("claimStatus"), placed=p.get("placeOrderStatus"), due=str(p.get("shippingDueDate") or "")[:10],
                product=p.get("productName") or "", option=p.get("productOption") or "", qty=p.get("quantity"),
                names={x.strip() for x in ((p.get("shippingAddress") or {}).get("name"), o.get("ordererName")) if x},
                track=re.sub(r"\D", "", str(v.get("trackingNumber") or "")))


def detail(api, ids):
    out = {}
    for i in range(0, len(ids), 300):
        for r in rows(api.call("POST", PO + "/product-orders/query", body={"productOrderIds": ids[i:i + 300], "quantityClaimCompatibility": True})):
            f = flat(r)
            out[f["id"]] = f
    return out


def pending(api, days):
    now, out = datetime.now(KST), {}
    for n in range(days):  # 한 번에 24시간씩만 조회된다
        a = now - timedelta(days=n + 1)
        page = 1
        while True:
            got = rows(api.call("GET", PO + "/product-orders", {"from": stamp(a), "to": stamp(now - timedelta(days=n)), "rangeType": "PAYED_DATETIME",
                       "productOrderStatuses": "PAYED", "pageSize": 300, "page": page, "quantityClaimCompatibility": "true"}))
            out.update((f["id"], f) for f in map(flat, got))
            if len(got) < 300:
                break
            page += 1
    return sorted(out.values(), key=lambda f: f["id"])


OKCLAIM = {None, "", "CANCEL_REJECT", "RETURN_REJECT", "EXCHANGE_REJECT", "ADMIN_CANCEL_REJECT"}


def read_csv(path):
    out = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for n, r in enumerate(csv.reader(f), 1):
            r = [x.strip() for x in r]
            if not any(r) or r[0].startswith("#") or r[0] == "종류":
                continue
            if len(r) != 4 or r[0] not in ("상품", "주문") or not r[1].isdigit() or not r[2]:
                raise Stop(f"{n}번째 줄을 읽을 수 없습니다. '상품 또는 주문,번호,성함,송장번호' 모양이어야 합니다.")
            t = re.sub(r"[\s-]", "", r[3])
            if not re.fullmatch(r"\d{10,14}", t):
                raise Stop(f"{n}번째 줄의 송장번호가 숫자 10~14자리가 아닙니다.")
            out.append((r[0], r[1], r[2], t))
    if not out:
        raise Stop("송장 파일이 비어 있습니다.")
    return out


def plan(api, lines):
    want, bad = {}, []
    for kind, no, name, t in lines:
        ids = [no]
        if kind == "주문":
            d = api.call("GET", f"{PO}/orders/{no}/product-order-ids").get("data") or []
            ids = [str(x) for x in (d if isinstance(d, list) else d.get("productOrderIds") or [])]
            if not ids:
                bad.append((no, "주문을 찾지 못함"))
        for i in ids:
            if i in want and want[i] != (name, t):
                raise Stop(f"상품주문번호 {i}에 서로 다른 송장이나 성함이 적혀 있습니다. 파일을 고쳐 주세요.")
            want[i] = (name, t)
    info, go, done = detail(api, list(want)), [], []
    for i, (name, t) in want.items():
        f = info.get(i)
        if not f:
            bad.append((i, "주문을 찾지 못함"))
        elif name not in f["names"]:
            bad.append((i, "성함이 다름"))
        elif f["track"]:
            done.append(i) if f["track"] == t else bad.append((i, "다른 송장번호가 이미 있음"))
        elif f["claim"] not in OKCLAIM:
            bad.append((i, f"취소·반품·교환 진행 중({f['claim']})"))
        elif f["status"] != "PAYED":
            bad.append((i, f"보낼 수 있는 상태가 아님({f['status']})"))
        else:
            go.append((f, t))
    return go, done, bad


def result(d):
    d = d.get("data") or {}
    ok = {str(x.get("productOrderId") if isinstance(x, dict) else x) for k in ("successProductOrderIds", "successProductOrderInfos") for x in d.get(k) or []}
    return ok, {str(x.get("productOrderId")): x.get("message") or x.get("code") or "이유 모름" for x in d.get("failProductOrderInfos") or []}


def ship(api, lines, go_now, company):
    go, done, bad = plan(api, lines)
    print(f"등록할 것 {len(go)}줄 · 이미 된 것 {len(done)}줄 · 못 하는 것 {len(bad)}줄")
    for f, t in go:
        print(f"  {'/'.join(sorted(f['names']))} · {f['product']} {f['option']} · {f['id']} → {t}")
    for i, why in bad:
        print(f"  [건너뜀] {i}: {why}")
    if not go_now:
        print("미리보기입니다. 아무것도 바꾸지 않았습니다. 맞으면 끝에 --go를 붙여 다시 실행하세요.")
        return 0
    sent = 0
    for n in range(0, len(go), 30):  # 한 번에 30개까지
        part = go[n:n + 30]
        new = [f["id"] for f, _ in part if f["placed"] == "NOT_YET"]
        nope = {}
        if new:
            nope = result(api.call("POST", PO + "/product-orders/confirm", body={"productOrderIds": new}))[1]
            bad += [(i, "발주확인 실패: " + m) for i, m in nope.items()]
        body = [{"productOrderId": f["id"], "deliveryMethod": "DELIVERY", "deliveryCompanyCode": company, "trackingNumber": t,
                 "dispatchDate": stamp(datetime.now(KST))} for f, t in part if f["id"] not in nope]
        if not body:
            continue
        fail = result(api.call("POST", PO + "/product-orders/dispatch", body={"dispatchProductOrders": body}))[1]
        after = detail(api, [b["productOrderId"] for b in body])  # 네이버에 실제로 들어갔는지 다시 본다
        for b in body:
            i = b["productOrderId"]
            if after.get(i, {}).get("track") == b["trackingNumber"]:
                sent += 1
            else:
                bad.append((i, fail.get(i, "등록 후 확인되지 않음. 네이버 화면을 보세요")))
    print(f"끝: 등록 {sent}줄 · 이미 되어 있던 것 {len(done)}줄 · 못 한 것 {len(bad)}줄")
    for i, why in bad:
        print(f"  {i}: {why}")
    return 1 if bad else 0


def questions(api, days):
    now = datetime.now(KST)
    a = now - timedelta(days=days)
    q = api.call("GET", "/v1/contents/qnas", {"fromDate": stamp(a), "toDate": stamp(now), "answered": "false", "page": 1, "size": 100})
    c = api.call("GET", "/v1/pay-user/inquiries", {"startSearchDate": a.strftime("%Y-%m-%d"), "endSearchDate": now.strftime("%Y-%m-%d"), "answered": "false", "page": 1, "size": 200})
    out = [("상품", x.get("questionId"), x.get("productName"), x.get("question")) for x in q.get("contents") or []]
    out += [("고객", x.get("inquiryNo"), x.get("productName"), f"{x.get('title')} / {x.get('inquiryContent')}") for x in c.get("content") or []]
    return out


def load():
    try:
        d = json.loads(KEYFILE.read_text(encoding="utf-8"))
        return Api(d["id"], d["secret"])
    except FileNotFoundError:
        raise Stop("저장된 키가 없습니다. 'python naver.py key'를 먼저 실행하세요.")
    except (ValueError, KeyError):
        raise Stop("키 파일이 깨졌습니다. 'python naver.py key'로 다시 저장하세요.")


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("ip", "key", "check"):
        sub.add_parser(c)
    for c in ("orders", "questions"):
        sub.add_parser(c).add_argument("--days", type=int, default=14)
    p = sub.add_parser("ship")
    p.add_argument("file")
    p.add_argument("--go", action="store_true")
    p.add_argument("--company", default="CJGLS", help="택배사 코드. 기본은 CJ대한통운")
    p = sub.add_parser("answer")
    p.add_argument("kind", choices=["상품", "고객"])
    p.add_argument("no", type=int)
    p.add_argument("file")
    p.add_argument("--go", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "ip":
            with urllib.request.urlopen("https://api.ipify.org", timeout=15) as r:
                print(r.read().decode())
        elif a.cmd == "key":
            cid, sec = input("애플리케이션 ID: ").strip(), getpass.getpass("시크릿(보이지 않습니다): ").strip()
            if not cid or not sec.startswith("$2"):
                raise Stop("시크릿은 $2a$로 시작해야 합니다. [보기]를 누른 뒤 복사하세요.")
            fd = os.open(KEYFILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump({"id": cid, "secret": sec}, f)
            print("저장했습니다:", KEYFILE)
        elif a.cmd == "check":
            print(f"연결됐습니다. 최근 하루 동안 결제되고 아직 안 보낸 상품 줄: {len(pending(load(), 1))}개")
        elif a.cmd == "orders":
            got = pending(load(), a.days)
            for f in got:
                print(f"{f['due']} · {'/'.join(sorted(f['names']))} · {f['product']} {f['option']} x{f['qty']} · 상품 {f['id']} · 주문 {f['order']}"
                      + (f" · 확인 필요 {f['claim']}" if f["claim"] not in OKCLAIM else "") + (" · 발주확인 전" if f["placed"] == "NOT_YET" else ""))
            print(f"모두 {len(got)}줄")
        elif a.cmd == "ship":
            return ship(load(), read_csv(a.file), a.go, a.company)
        elif a.cmd == "questions":
            got = questions(load(), a.days)
            for k, no, prod, text in got:
                print(f"[{k} {no}] {prod or ''}\n  {text}")
            print(f"답 안 한 문의 {len(got)}건")
        else:
            text = Path(a.file).read_text(encoding="utf-8-sig").strip()
            if not text:
                raise Stop("답변 파일이 비어 있습니다.")
            print(text)
            if not a.go:
                print("---\n미리보기입니다. 올리려면 --go를 붙이세요.")
            elif a.kind == "상품":
                load().call("PUT", f"/v1/contents/qnas/{a.no}", body={"commentContent": text})
                print("---\n상품 문의에 답을 올렸습니다.")
            else:
                load().call("POST", f"/v1/pay-merchant/inquiries/{a.no}/answer", body={"answerComment": text})
                print("---\n고객 문의에 답을 올렸습니다.")
        return 0
    except (Stop, OSError) as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
