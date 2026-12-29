#!/usr/bin/env python3
"""파사모 카페 posts*.txt (DSL) → spec.json → batch_page. 사용: python3 pa_build.py out posts1.txt ...
pt_build DSL 그대로 + 파사모 끝맺음(@end 상품·가격 | 댓글 유도), 태그는 글마다 12개 전부 적는다(고정 태그 없음),
맨 앞에 '게시판: 업체 브리더 알림' 할 일 칸."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import kit, pt_build as pb
from PIL import Image, ImageDraw
from mp_build import parse


def banner():
    p = f'{kit.OUT}/banner_파사모.png'
    if os.path.exists(p): return p
    bg, acc, _ = kit.TH['플랜테']
    im = Image.new('RGB', (1080, 300), bg); d = ImageDraw.Draw(im)
    kit.card_box(d, (40, 40, 1030, 250), (255, 253, 248))
    d.text((535, 128), '파사모 회원님께', font=kit.F('BlackHanSans.ttf', 92), fill=acc, anchor='mm')
    d.text((535, 212), '부산 수제 크레 사육장 · 플랜테갤러리', font=kit.F('Jua.ttf', 34), fill=(110, 110, 100), anchor='mm')
    im.save(p); return p


def ending(prod, ask, mode='post'):
    """mode '' = 12/24까지, 'late' = 12/25 (크리스마스 전 주문 줄 뺌), 'post' = 12/26부터 (클래스 카드·한 줄도 뺌)."""
    prod = prod.replace('\\n', '\n')
    ship = '🚚 오후 2시 전 주문 시 당일 출고돼요.' + ('' if mode else ' 크리스마스 전에 받아 보시려면 조금 서둘러 주세요. (택배사 사정으로 도착일은 달라질 수 있어요.)')
    out = [f'''🛒 이 글에 나온 상품
{prod}

{ship}
🏠 스토어: https://smartstore.naver.com/plantaegallery

💬 {ask}''']
    if mode not in ('post', 'jan'):  # 'jan' = pt_build 기본값 (2026-12-29 크리스마스 언급 중단)
        out += [{'img': pb.classcard('21de996f'), 'cap': '🎄 12월 한정 크리스마스 원데이클래스'},
                '🎄 12월 한정 크리스마스 원데이클래스도 열려요. 수강료·일정은 예약 페이지에서 확인해 주세요.\n📅 예약: https://naver.me/G4wvUDGW']
    return out + [pb.AI]


pb.banner = banner
pb.ending = ending
pb.FIX = ''

if __name__ == '__main__':
    out = sys.argv[1]
    posts = []
    for fn in sys.argv[2:]:
        for p in parse(fn):
            print('…', p['id'], flush=True)
            s = pb.make(p)
            s['tags'] = s['tags'].strip()
            s['pieces'].insert(0, {'todo': '게시판: 업체 브리더 알림'})
            posts.append(s)
    spec = {'brand': '파사모 카페', 'theme': '#2e7d32', 'posts': posts}
    json.dump(spec, open(out + '.spec.json', 'w'), ensure_ascii=False, indent=0)
    subprocess.run(['python3', kit.R + '/scripts/batch_page.py', out + '.spec.json', out], check=True)
