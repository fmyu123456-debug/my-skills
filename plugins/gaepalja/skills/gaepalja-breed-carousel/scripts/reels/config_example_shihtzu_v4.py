# v4 최종: (v4b 0.5초 시트 점검 후) 1번 펀치 얼굴을 글씨 아래로·번쩍임은 펀치 컷에만·번호/체크 조금 크게·TP 여유
# v4b: (v4a 점검 후) 잠자는 사진 교체·얼굴 잘림 focus 조정·끝 체크 줄을 눈 아래로·5번 글씨를 눈 아래로
# v4a: 펀치마다 다른 '반응' 사진, 체크리스트(01/06 + ✓ 줄), 순서 = 점점 세게(연기·컹 마지막),
#      풀블리드(개가 화면 60% 이상), 글씨는 가운데 띠 또는 위쪽, 2-pass 9Mbps, -14 LUFS
STYLE=dict(
    title_w='ExtraBold', title_size=88, emph_color=(255,170,195), emph_dark=(206,48,102),
    mid_y=1010, top_y=470, text_maxw=900, tr=-0.035, band=0.5,
    header_y=190, logo_size=38, num_x=44, check_delay=0.3,
    text_delay=0.0, flash=0.09, bpm=122, bgm_vol=0.5, sfx_cut_vol=0.3, sfx_text_vol=0.5, tick_vol=0.6,
    vbitrate='9M', bigrow_y=1160,
)
A=1.2; B=1.7; P=96
SCENES=[
 dict(title=[('시츄는',132,'big'),('멍청한 게 아님',132,'big'),('귀찮을 뿐임',112,'pill')], emph=['귀찮을'], no_pop=True, pos=1330, band=0.55, checks=False,
      shots=[dict(img='cover_8A1Lhx99XTE.jpg',focus=(.45,.35),dur=1.2,z0=1.0,z1=1.03,reveal=2),
             dict(img='cover_8A1Lhx99XTE.jpg',focus=(.45,.35),dur=1.4,z0=1.06,z1=1.1,whip=0.08,reveal=3,sfx='boing',flash=0)]),
 dict(num=1, title=['"앉아" 다 알아들음',('못 들은 척할 뿐',P,'pill')], emph=['척'], pos='mid',
      shots=[dict(img='sit_dYA9l2UN_w.jpg',focus=(.62,.5),dur=A,z0=1.0,z1=1.05,reveal=1),
             dict(img='ignore_H3qEuZ5E7uI.jpg',over=1.22,focus=(.6,0.0),dur=B,z0=1.0,z1=1.05,whip=0.18,reveal=2,check=True,sfx='boing')]),
 dict(num=2, title=['공 던져주면?',('안 쫓아감. 피함',P,'pill')], emph=['피함'], pos='top',
      shots=[dict(img='ballhand_xdu_0gljaQ8.jpg',focus=(.5,.5),dur=A,z0=1.0,z1=1.08,reveal=1),
             dict(img='ballhide_9rR2Cjpl3gc.jpg',focus=(.6,.45),dur=B,z0=1.0,z1=1.05,whip=0.2,reveal=2,check=True,sfx='boing')]),
 dict(num=3, title=['주인이 외출해도?',('분리불안? 거의 없음',P,'pill')], emph=['없음'], pos=1350,
      shots=[dict(img='lookup_O0TduhpbJnE.jpg',focus=(.72,.5),dur=A,z0=1.0,z1=1.05,reveal=1),
             dict(img='sleep_YfaOwuBsXMo.jpg',focus=(.5,.4),dur=B,z0=1.0,z1=1.05,whip=0.18,reveal=2,check=True)]),
 dict(num=4, title=['처음 보는 사람한텐 애교',('나는 소 닭 보듯 봄',P,'pill')], emph=['소 닭'], pos='top',
      shots=[dict(img='guest_LHIfNdQ1vPw.jpg',focus=(.5,.6),dur=1.3,z0=1.0,z1=1.05,reveal=1),
             dict(img='snub_vmdu-a0Tp4Q.jpg',focus=(0.0,.4),dur=B,z0=1.0,z1=1.05,whip=0.2,reveal=2,check=True,sfx='boing')]),
 dict(num=5, title=['혼낼 때 이 불쌍한 표정',('100% 연기임',P+8,'pill')], emph=['연기'], pos=1420,
      shots=[dict(img='sad_DSxtNbX3tBQ.jpg',focus=(.68,.5),dur=1.4,z0=1.0,z1=1.08,reveal=1),
             dict(img='tongue_kA967nN0jAA.jpg',focus=(.55,.4),dur=B,z0=1.0,z1=1.05,whip=0.22,reveal=2,check=True,sfx='boing')]),
 dict(num=6, title=['평소엔 조용한데',('밥 늦으면 "컹!" 한 번',P+4,'pill')], emph=['"컹!"'], pos='top',
      shots=[dict(img='bowl_O1uVXHc2tl4.jpg',focus=(.5,.5),dur=1.3,z0=1.0,z1=1.05,reveal=1),
             dict(img='bark_FnNNIsFZado.jpg',focus=(.45,.5),dur=1.8,z0=1.0,z1=1.05,whip=0.25,shake=True,reveal=2,check=True,sfx='bark')]),
 dict(title=['몇 개 체크됐어?',('댓글에 숫자로 남겨줘',84,'pill')], emph=['숫자'], pos=1420, bigchecks=True, checks=False,
      shots=[dict(img='stare_5nkpjFX6FqE.jpg',focus=(.5,.4),dur=1.9,z0=1.0,z1=1.06,reveal=2)]),
 dict(title=[('시츄 친구한테 보내기 →',84,'pill')], emph=['보내기'], pos=1420, band=0.35,
      shots=[dict(img='cover_8A1Lhx99XTE.jpg',focus=(.45,.35),dur=1.7,z0=1.0,z1=1.03,reveal=1,sfx='ding')]),
]
