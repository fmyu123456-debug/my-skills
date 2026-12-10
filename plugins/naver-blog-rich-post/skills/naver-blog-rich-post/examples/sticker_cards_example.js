// render_cards.js 입력 예시: 스티커 1개 + 카드 1장. 캐릭터 그림 경로만 바꿔 쓰면 된다.
const CHAR = 'file:///home/user/saju-web-v0/deploy/chars/0ENFP.webp'; // 예: 160+ 갑목 ENFP
const sticker = (name, text, pic) => ({ name, png: true, w: 760, h: 200, html:
  `<div style="width:760px;height:200px;display:flex;align-items:center;gap:14px;padding:10px 24px">
   <div style="width:176px;height:176px;border-radius:50%;background:#FFFDF8;border:5px solid #211C17;overflow:hidden;flex:none"><img src="${pic}" style="width:166px;height:166px;object-fit:contain"></div>
   <div class="bh" style="background:#211C17;color:#F5C33B;border-radius:24px;padding:18px 30px;font-size:50px;white-space:nowrap;box-shadow:6px 6px 0 #C8452D">${text}</div></div>` });
module.exports = { cards: [
  sticker('s1_한눈에핵심', '📌 한눈에 핵심', CHAR),
  { name: 'c01_항목카드', html: `<div class="pg grid">
    <div style="position:absolute;left:60px;top:60px"><span class="pill">① 항목 이름</span></div>
    <div class="bh" style="position:absolute;left:60px;top:150px;font-size:84px;line-height:1.1;width:600px">큰 한 줄 결론</div>
    <img class="fr" src="${CHAR}" style="position:absolute;right:56px;top:96px;width:380px;height:380px;object-fit:contain;transform:rotate(3deg)">
    <div class="card" style="position:absolute;left:60px;right:60px;top:560px;padding:30px 40px;font-size:40px;line-height:1.6">
      <div><span class="bh" style="background:#211C17;color:#F5C33B;border-radius:12px;padding:2px 16px">👍 좋은 점</span> 내용</div>
      <div style="margin-top:16px"><span class="bh" style="background:#C8452D;color:#fff;border-radius:12px;padding:2px 16px">⚠️ 조심</span> 내용</div></div>
    <div class="stk ink" style="left:60px;top:880px;font-size:34px;transform:rotate(-3deg)"># 키워드</div>
    <div class="foot">브랜드 이름</div></div>` } ] };
