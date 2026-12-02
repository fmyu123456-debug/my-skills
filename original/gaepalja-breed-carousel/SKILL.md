---
name: "gaepalja-breed-carousel"
description: "개팔자 연구소(@gaepalja.lab) 견종 공감 캐러셀(○○ 특)을 주제→말티즈 등 견종 확인 사진→타이트사주 스타일 포스터→캡션 순서로 만들 때. '개팔자 ㄱ', '○○ 특 ㄱ', '견종 특 만들어'."
---

# 개팔자 연구소 — 견종 공감 캐러셀 (○○ 특)

강아지 사주·성격·관상 인스타 계정 **개팔자 연구소** (아이디 @gaepalja.lab, 이름 칸 `강아지 사주·성격 | 개팔자 연구소`).
목표: 정보가 아니라 **공감 → DM 보내기(친구 공유)·댓글**을 늘리는 것. 업로드는 사용자가 "올려"라고 할 때만.

## 절대 원칙
1. **정보보다 공감.** 공감 소재는 반드시 커뮤니티·밈에서 가져온다 (더쿠·인스티즈·네이트판·블라인드·당근 견주모임·강아지 카페·드라마/예능 화제 대사).
2. **그 견종만의 특징만.** "초인종 출동"처럼 어느 개나 하는 행동은 빼고, 견주가 "이건 진짜 ○○만 그래" 할 소재만 남긴다.
3. 최근 화제 이슈(예: 2026.10 '유미의 세포들' "말티즈, 걔네 똥도 먹지 않나요?")가 있으면 한 장은 꼭 넣는다.
4. 정보는 양념: 강형욱 견종백과·로얄캐닌 등으로 공감을 "진짜였네" 뒷받침할 때만.
5. 견종 표기는 사람들이 실제로 쓰는 말로 (몰티즈 ✗ → **말티즈** ○, 포메·비숑 등 통용 표기).
6. 이 계정 포스터에는 **흰/빨강 강조 규칙을 쓰지 않는다** (다른 채널 썸네일 규칙과 별개).

## 작업 순서 (반드시 이 순서)
1. **주제·장면 확정** — 견종 밈/별명 조사(WebSearch 여러 번) → 장면 6개 + 표지 + 마무리 = 8장 표를 만든다.
   | # | 제목 2줄 | 부제 | 필요한 사진 |
2. **장면별 사진 수집** — Unsplash에서 장면마다 따로 검색.
   - 사진 설명/alt에 견종명(Maltese 등)이 적힌 것 우선, 없으면 이전에 확인된 견종 폴더(드라이브 '강아지사주_견종사진')에서.
   - 번호 붙인 컨택트 시트로 **견종을 눈으로 검수**. 포메·사모예드·스피츠·푸들/비숑 컷·믹스는 탈락. 확신 없으면 쓰지 않는다.
   - 장면에 맞는 견종 확인 사진이 없으면 가장 가까운 사진으로 대체하고 사용자에게 어떤 장면이 대체인지 알린다 (직접 찍은 사진 요청).
   - 쓴 사진은 `mcp__Unsplash__download_asset`으로 다운로드 기록, 사진출처.txt 작성.
3. **포스터 제작** (아래 스펙) → 미리보기 시트로 크롭·가독성 점검(머리 잘림, 흰 털 위 글씨) → 수정.
4. **전달** — 8장 SendUserFile + 복붙용 캡션·첫 댓글. 끝나면 "포스팅완료" 폰 알림.

## 포스터 스펙 (참고: 인스타 '타이트사주' 계정)
- 1080×1350, 사진 풀블리드.
- 아래 38%부터 검정 그라데이션(최대 약 94%), 상단 14%에 옅은 그림자.
- 로고: 상단 가운데 `개팔자 연구소`, Pretendard ExtraBold 30px, 핑크 (240,140,160).
- 제목: 하단 왼쪽(x=60), **Pretendard SemiBold 88px, 2줄, 행간 106, 자간 -3%, 흰색 + 약한 그림자.** 강조색 없음.
- 부제: 제목 아래 Pretendard Medium 28px, 회색 (215,215,215), `견주 공감편  |  말티즈 특`처럼 `|` 구분.
- 표지에만 작은 태그 알약(흰 바탕+핑크 글씨 22px): 견종명·공감.
- 버튼·페이지 번호 없음. 마지막 장 부제 = `○○ 키우는 친구한테 보내기 →`.
- 폰트 설치: `cd /tmp && npm pack pretendard && mkdir -p pt && tar xzf pretendard*.tgz -C pt` → `/tmp/pt/package/dist/public/static/Pretendard-*.otf`

### 렌더 스크립트 (PIL)
```python
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350; PT='/tmp/pt/package/dist/public/static/Pretendard-%s.otf'
F=lambda w,s: ImageFont.truetype(PT%w,s); BRAND=(240,140,160); SUB=(215,215,215)
def cover(p,fx=.5,fy=.3):
    im=Image.open(p).convert('RGB'); r=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-W)*fx); y=int((im.height-H)*fy); return im.crop((x,y,x+W,y+H))
def shade(im):
    g=Image.new('L',(1,H)); t2=Image.new('L',(1,H))
    for y in range(H):
        t=max(0,(y/H-.38)/.62); g.putpixel((0,y),int(240*t**1.1))
        t2.putpixel((0,y),int(120*max(0,1-y/(H*.14))))
    b=Image.new('RGB',(W,H),(8,8,10)); im=Image.composite(b,im,g.resize((W,H)))
    return Image.composite(b,im,t2.resize((W,H)))
def tt(d,xy,s,f,fill,tr=-.03,sh=True):
    x,y=xy
    for c in s:
        if sh: d.text((x+2,y+3),c,font=f,fill=(0,0,0,140))
        d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+f.size*tr
def tw(d,s,f,tr=-.03): return sum(d.textlength(c,font=f) for c in s)+f.size*tr*(len(s)-1)
def pill(d,x,y,s):
    f=F('SemiBold',22); w=d.textlength(s,font=f)
    d.rounded_rectangle([x,y,x+w+24,y+36],radius=18,fill=(255,255,255)); d.text((x+12,y+5),s,font=f,fill=BRAND); return x+w+32
def make(photo,out,lines,sub,tags=None,focus=(.5,.3)):
    im=shade(cover(photo,*focus)).convert('RGBA'); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    bf=F('ExtraBold',30); b='개팔자 연구소'; tt(d,((W-tw(d,b,bf,.02))/2,46),b,bf,BRAND,.02,False)
    tf=F('SemiBold',88); lh=106; y0=H-120-len(lines)*lh-(52 if sub else 0)
    if tags:
        x=62
        for t in tags: x=pill(d,x,y0-54,t)
    for i,l in enumerate(lines): tt(d,(60,y0+i*lh),l,tf,(255,255,255))
    if sub: tt(d,(64,y0+len(lines)*lh+18),sub,F('Medium',28),SUB,-.01)
    Image.alpha_composite(im,ov).convert('RGB').save(out,quality=93)
```
사진이 잘리면 장마다 `focus=(fx,fy)`로 조정 (피사체가 오른쪽이면 fx↑, 머리가 로고에 걸리면 fy↓).

## 장면 구성 템플릿 (말티즈 예시 — 견종마다 밈만 교체)
| # | 제목 | 부제 | 사진 |
|---|---|---|---|
| 01 | 말티즈 키우면 / 100% 아는 것 | 견주 공감편 \| 말티즈 특 (+태그) | 정면 클로즈업 |
| 02 | 말티즈는 / 참지 않긔 | 3kg인데 동네 대형견 다 이김 | 짖는·입 벌린 모습 |
| 03 | 우리 집 1순위는 / 따로 있음 | 밥 주는 건 난데 아빠한테 감 | 사람 품에 안긴 모습 |
| 04 | 미용실에선 천사 / 나 보면 돌변 | 선생님이 "얘 엄청 순해요"래 | 미용 직후·리본 |
| 05 | 미용하고 오면 / 백숙 돼서 옴 | 누구세요…? | 털 짧게 민 모습 |
| 06 | 눈물자국과의 / 10년 전쟁 | 닦아도 닦아도 갈색 | 눈물자국 클로즈업 |
| 07 | 가끔… / 잡수십니다 | 반박 못 해서 분함 \| 유미의 세포들 본 사람? | 풀·땅 냄새/무는 모습 |
| 08 | 몇 개 해당돼? / 댓글로 숫자 남겨줘 | 말티즈 키우는 친구한테 보내기 → | 카메라 응시 |

말티즈 밈 근거: '말티즈는 참지 않긔', 강형욱 견종백과(가족 내 1순위·미용실에선 순함), 로얄캐닌(짖음 5/5·눈물자국), 유미의 세포들 대사(2026.10).

## 캡션 틀 (복붙용으로 제공)
```
○○ 키우는 사람 이거 보고 안 웃으면 거짓말 🐶
하나라도 맞으면 ○○ 키우는 친구한테 바로 보내기 💌

01 …
02 …
(장면 제목 한 줄씩)

우리 집 ○○는 몇 개? 댓글로 숫자 남겨줘 👇

#○○ #○○특 #(대표밈해시태그) #강아지공감 #개팔자연구소
```
첫 댓글: "연구소장네 ○○는 N개 전부 해당… 특히 N번은 반박 불가 😇 + 쉽게 답할 고르기 질문(예: 1순위 엄마 vs 아빠)".

## 마무리 보고
- 대체한 장면·견종 확신 없는 사진은 솔직히 알린다.
- 다음 견종 제안 (푸들·포메·비숑·시츄·치와와·요키·웰시코기·골든·진돗개·시바·닥스 순).