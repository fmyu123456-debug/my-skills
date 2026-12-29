"""실제 스토어 없이 가짜 네이버 서버로 하는 시험. 실행: python test_naver.py (bcrypt 필요)"""
import contextlib, io, json, os, tempfile, threading, unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

os.environ["NAVER_COMMERCE_GAP"] = "0"
import naver

CID, SECRET = "aaaabbbbcccc", "$2a$10$abcdefghijklmnopqrstuv"


def order(i, o, name, status="PAYED", claim=None, track=None, placed="NOT_YET"):
    return {"order": {"orderId": o, "ordererName": name}, "delivery": {"trackingNumber": track} if track else None,
            "productOrder": {"productOrderId": i, "productOrderStatus": status, "claimStatus": claim, "placeOrderStatus": placed,
                             "shippingDueDate": "2026-12-30T23:59:59.000+09:00", "productName": "시험상품", "productOption": "A", "quantity": 1,
                             "shippingAddress": {"name": name}}}


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def out(self, code, d=None):
        raw = json.dumps(d).encode() if d is not None else b""
        self.send_response(code); self.send_header("Content-Length", str(len(raw))); self.end_headers(); self.wfile.write(raw)

    def go(self):
        S, u = self.server, urlparse(self.path)
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()
        S.log.append((self.command, u.path, raw))
        if u.path == "/v1/oauth2/token":
            f = {k: v[0] for k, v in parse_qs(raw).items()}
            ok = f["type"] == "SELF" and f["client_secret_sign"] == naver.sign(CID, SECRET, f["timestamp"])
            return self.out(200, {"access_token": "T", "expires_in": 10800}) if ok else self.out(400, {"code": "GW.AUTHN", "message": "x"})
        if S.errors:
            return self.out(*S.errors.pop(0))
        db, body = S.db, json.loads(raw) if raw else {}
        if u.path.endswith("/query"):
            return self.out(200, {"data": [db[i] for i in body["productOrderIds"] if i in db]})
        if u.path.endswith("/product-order-ids"):
            return self.out(200, {"data": [i for i, r in db.items() if r["order"]["orderId"] == u.path.split("/")[-2]]})
        if u.path.endswith("/confirm"):
            return self.out(200, {"data": {"successProductOrderInfos": [{"productOrderId": i} for i in body["productOrderIds"]], "failProductOrderInfos": []}})
        if u.path.endswith("/dispatch"):
            ok, bad = [], []
            for x in body["dispatchProductOrders"]:
                if x["productOrderId"] in S.reject:
                    bad.append({"productOrderId": x["productOrderId"], "code": "E", "message": "거절"}); continue
                db[x["productOrderId"]]["delivery"] = {"trackingNumber": x["trackingNumber"]}; ok.append(x["productOrderId"])
            return self.out(200, {"data": {"successProductOrderIds": ok, "failProductOrderInfos": bad}})
        if u.path.endswith("/seller/product-orders"):
            return self.out(200, {"data": {"contents": [{"productOrderId": i, "content": r} for i, r in db.items()]}})
        if u.path == "/v1/contents/qnas":
            return self.out(200, {"contents": [{"questionId": 7, "question": "뚜껑?", "productName": "P"}]})
        if u.path == "/v1/pay-user/inquiries":
            return self.out(200, {"content": [{"inquiryNo": 8, "title": "배송", "inquiryContent": "언제?"}]})
        self.out(204 if self.command == "PUT" else 200, None if self.command == "PUT" else {})
    do_GET = do_POST = do_PUT = go


class T(unittest.TestCase):
    def setUp(self):
        self.s = HTTPServer(("127.0.0.1", 0), Fake)
        self.s.log, self.s.errors, self.s.reject = [], [], set()
        self.s.db = {"11": order("11", "900", "가나다"), "12": order("12", "900", "가나다"), "13": order("13", "901", "라마바", claim="CANCEL_REQUEST"),
                     "14": order("14", "902", "사아자", track="111122223333"), "15": order("15", "903", "차카타", placed="OK")}
        threading.Thread(target=self.s.serve_forever, daemon=True).start()
        naver.BASE = f"http://127.0.0.1:{self.s.server_port}"
        self.d = tempfile.TemporaryDirectory()
        naver.KEYFILE = Path(self.d.name) / "k.json"
        naver.KEYFILE.write_text(json.dumps({"id": CID, "secret": SECRET}))

    def tearDown(self):
        self.s.shutdown(); self.s.server_close(); self.d.cleanup()

    def run_(self, *a, text=None):
        if text is not None:
            f = Path(self.d.name) / "in.txt"; f.write_text(text, encoding="utf-8"); a = [str(f) if x == "F" else x for x in a]
        o = io.StringIO()
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(o):
            code = naver.main(list(a))
        return code, o.getvalue()

    def sent(self, end):
        return [json.loads(r) for m, p, r in self.s.log if p.endswith(end)]

    def test_sign(self):
        self.assertEqual(naver.sign(CID, SECRET, 1643961623299), "JDJhJDEwJGFiY2RlZmdoaWprbG1ub3BxcnN0dXVCVldZSk42T0VPdEx1OFY0cDQxa2IuTnpVaUEzbmsy")

    def test_preview_changes_nothing(self):
        code, o = self.run_("ship", "F", text="주문,900,가나다,6022-8137-0001")
        self.assertEqual(code, 0); self.assertIn("등록할 것 2줄", o)
        self.assertFalse(self.sent("/dispatch") or self.sent("/confirm"))

    def test_go(self):
        code, o = self.run_("ship", "F", "--go", text="종류,번호,성함,송장번호\n주문,900,가나다,6022-8137-0001\n상품,15,차카타,602281370002\n")
        self.assertEqual(code, 0, o); self.assertIn("등록 3줄", o)
        self.assertEqual(self.sent("/confirm"), [{"productOrderIds": ["11", "12"]}])
        x = self.sent("/dispatch")[0]["dispatchProductOrders"]
        self.assertEqual([(y["productOrderId"], y["trackingNumber"], y["deliveryCompanyCode"]) for y in x],
                         [("11", "602281370001", "CJGLS"), ("12", "602281370001", "CJGLS"), ("15", "602281370002", "CJGLS")])

    def test_skips(self):
        code, o = self.run_("ship", "F", "--go", text="상품,11,다른이,602281370001\n상품,13,라마바,602281370001\n상품,14,사아자,602281370001\n상품,99,없음,602281370001")
        self.assertEqual(code, 1); self.assertFalse(self.sent("/dispatch"))
        for w in ("성함이 다름", "진행 중", "다른 송장번호가 이미", "찾지 못함"):
            self.assertIn(w, o)

    def test_repeat_is_safe(self):
        self.run_("ship", "F", "--go", text="상품,15,차카타,602281370002")
        code, o = self.run_("ship", "F", "--go", text="상품,15,차카타,602281370002")
        self.assertEqual((code, len(self.sent("/dispatch"))), (0, 1)); self.assertIn("이미 되어 있던 것 1줄", o)

    def test_reject_reported(self):
        self.s.reject = {"15"}
        code, o = self.run_("ship", "F", "--go", text="상품,15,차카타,602281370002")
        self.assertEqual(code, 1); self.assertIn("거절", o)

    def test_batches_of_30(self):
        self.s.db = {str(i): order(str(i), "905", "가나다") for i in range(100, 165)}
        code, o = self.run_("ship", "F", "--go", text="주문,905,가나다,602281370001")
        self.assertIn("등록 65줄", o)
        self.assertEqual([len(b["dispatchProductOrders"]) for b in self.sent("/dispatch")], [30, 30, 5])

    def test_bad_file(self):
        for t in ("상품,11,가나다,123", "상품,11,가나다", "상품,11,가나다,602281370001\n주문,900,가나다,602281370009"):
            self.assertEqual(self.run_("ship", "F", "--go", text=t)[0], 2)
        self.assertFalse(self.sent("/dispatch"))

    def test_errors(self):
        self.s.errors = [(429, {"code": "GW.RATE_LIMIT"}), (200, {"data": []})]
        self.assertEqual(self.run_("check")[0], 0)
        self.s.errors = [(401, {"code": "GW.AUTHN"})]
        self.assertEqual(self.run_("check")[0], 0)
        self.s.errors = [(403, {"code": "GW.IP_NOT_ALLOWED", "message": "no"})]
        code, o = self.run_("check")
        self.assertEqual(code, 2); self.assertIn("API호출 IP", o); self.assertNotIn(SECRET, o)

    def test_orders_questions_answer(self):
        o = self.run_("orders", "--days", "2")[1]
        self.assertIn("모두 5줄", o); self.assertIn("확인 필요 CANCEL_REQUEST", o)
        o = self.run_("questions")[1]
        self.assertIn("[상품 7]", o); self.assertIn("[고객 8]", o)
        self.run_("answer", "상품", "7", "F", text="넵!")
        self.assertFalse(self.sent("/qnas/7"))
        self.run_("answer", "상품", "7", "F", "--go", text="넵!")
        self.run_("answer", "고객", "8", "F", "--go", text="넵!")
        self.assertEqual(self.sent("/qnas/7"), [{"commentContent": "넵!"}])
        self.assertEqual(self.sent("/8/answer"), [{"answerComment": "넵!"}])


if __name__ == "__main__":
    unittest.main()
