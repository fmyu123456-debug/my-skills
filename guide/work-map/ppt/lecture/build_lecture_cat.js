// 사주냥이 '스티커 도감' 포스터 스타일 + 갑냥이 16종으로 꾸민 강의 PPT (38장)
const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const fs = require("fs");
const { applyTheme } = require("/root/.claude/skills/synced/d9ef7ebb-96ce-40b1-b3f7-4f8a80aa1c84_5bd60d34-a3da-4031-add7-162c9c208674/pptx/scripts/apply_theme.js");

const HF = "" + __dirname + "/img_hf/";
const OUT = __dirname + "/AI_아는만큼_쓰는_강의_갑냥이.pptx";
const CAT = "" + __dirname + "/img_cat/";
const FONT = "Jua", HEAD = "Black Han Sans", LABEL = "Jua"; // 사주냥이 포스터와 같은 글꼴: 제목 블랙한산스, 본문 주아
const THEME = {
  name: "갑냥이 스티커", headFontFace: HEAD, bodyFontFace: FONT,
  colors: { dk1: "211C17", lt1: "FFFFFF", dk2: "4A423A", lt2: "F6F1E7", accent1: "C8452D", accent2: "2E7D32", accent3: "F5C33B", accent4: "DCEBC8", accent5: "6D645A", accent6: "D9CFBF", hlink: "C8452D", folHlink: "4A423A" },
};

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.title = "그래서 이걸로 뭘 해? → 이것도 할 수 있구나!";
  pres.theme = { headFontFace: HEAD, bodyFontFace: FONT };
  const C = pres.SchemeColor;

  const band = [
    { rect: { x: 0, y: 5.3, w: 10, h: 0.325, fill: { color: C.text1 } } },
    { text: { text: "아는 만큼 쓰는 AI · 갑냥이와 함께", options: { x: 0.6, y: 5.3, w: 6, h: 0.325, fontFace: HEAD, fontSize: 12, color: C.accent3, valign: "middle", margin: 0 } } },
  ];
  pres.defineSlideMaster({
    title: "PAPER", background: { color: C.background2 },
    objects: band.concat([{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.32, w: 8.8, h: 0.8, fontSize: 26, color: C.text1, valign: "middle", align: "left", margin: 0, fontFace: HEAD }, text: "" } }]),
    slideNumber: { x: 8.9, y: 5.33, w: 0.7, h: 0.26, fontSize: 11, color: C.accent3, align: "right", fontFace: HEAD },
  });
  pres.defineSlideMaster({
    title: "COVER", background: { color: C.accent3 },
    objects: band.concat([{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.3, w: 4.9, h: 1.8, fontSize: 40, color: C.text1, valign: "bottom", align: "left", margin: 0, fontFace: HEAD }, text: "" } }]),
  });

  const titles = [];
  const add = (master, section, title, notes, titleW) => {
    const s = pres.addSlide({ masterName: master, sectionTitle: section });
    s.addText(title, Object.assign({ placeholder: "title" }, titleW ? { w: titleW } : {}));
    s.addNotes(notes);
    titles.push([title.replace(/\n/g, " "), notes]);
    return s;
  };
  // 굵게는 가짜 굵기 대신 블랙한산스로 (두 글꼴 모두 굵기가 하나뿐)
  const unbold = (o) => (o && o.bold ? Object.assign({}, o, { bold: false, fontFace: HEAD }) : o);
  const T = (s, text, o) => s.addText(Array.isArray(text) ? text.map(r => ({ text: r.text, options: unbold(r.options) })) : text,
    unbold(Object.assign({ isTextBox: true, margin: 0, fontSize: 20, color: C.text1, valign: "top", fontFace: FONT }, o)));
  // 형광펜: 글자 뒤에 옅은 띠를 깔아 손으로 밑줄 친 느낌
  const { execFileSync } = require("child_process");
  const tw = (str, pt) => parseFloat(execFileSync("python3", ["-c", "import sys;from PIL import ImageFont;f=ImageFont.truetype('" + __dirname + "/fonts/Jua.ttf',1000);print(f.getlength(sys.argv[1])*1.06/1000)", str]).toString()) * pt / 72;
  const mark = (s, x, y, str, pt, color, o = {}) => {
    const w = tw(str, pt) + 0.12;
    s.addShape(pres.shapes.RECTANGLE, { x: x - 0.06, y: y + pt / 72 * 0.62, w, h: pt / 72 * 0.55, fill: { color: color || C.accent3 }, line: { color: color || C.accent3, width: 0 }, objectName: "형광펜 " + str.slice(0, 8) });
    T(s, str, Object.assign({ x, y, w: w + 0.9, h: pt / 72 * 1.4, fontSize: pt, bold: true }, o, { objectName: str.slice(0, 12) }));
  };
  const meta = {};
  for (const f of fs.readdirSync(HF)) { const m = await sharp(HF + f).metadata(); meta[f.replace(".png", "")] = m.width / m.height; }
  // 그림을 상자 안에 비율 유지해서 가운데 맞춤
  const pic = (s, f, x, y, w, h, name) => {
    const r = meta[f]; let iw = w, ih = w / r; if (ih > h) { ih = h; iw = h * r; }
    s.addImage({ path: HF + f + ".png", x: x + (w - iw) / 2, y: y + (h - ih), w: iw, h: ih, altText: name, objectName: name });
  };
  const icon = (s, f, x, y, size, name) => pic(s, f, x, y, size, size, name);
  // 스티커 도감 카드: 먹색 두꺼운 테두리 + 둥근 모서리 + 딱 떨어지는 그림자, 위에 이름표 탭
  const card = (s, path, r, x, y, w, h, name, label) => {
    const pad = 0.1, top = label ? 0.2 : 0; let cw = w - 0.12, ch = h - 0.12 - top;
    if ((cw - 2 * pad) / (ch - 2 * pad) > r) cw = (ch - 2 * pad) * r + 2 * pad; else ch = (cw - 2 * pad) / r + 2 * pad;
    const cx = x + (w - 0.12 - cw) / 2, cy = y + top + (h - 0.12 - top - ch) / 2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: cx + 0.08, y: cy + 0.08, w: cw, h: ch, rectRadius: 0.2, fill: { color: C.text1 }, line: { color: C.text1, width: 0 }, objectName: "카드 그림자" });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: cx, y: cy, w: cw, h: ch, rectRadius: 0.2, fill: { color: C.background1 }, line: { color: C.text1, width: 3.5 }, objectName: "스티커 카드" });
    s.addImage({ path, x: cx + pad, y: cy + pad, w: cw - 2 * pad, h: ch - 2 * pad, altText: name, objectName: name });
    if (label) {
      const lw = Math.min(cw - 0.2, label.length * 0.16 + 0.45);
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: cx + (cw - lw) / 2, y: cy - 0.2, w: lw, h: 0.38, rectRadius: 0.19, fill: { color: C.text1 }, line: { color: C.text1, width: 0 }, objectName: "이름표" });
      T(s, label, { x: cx + (cw - lw) / 2, y: cy - 0.2, w: lw, h: 0.38, fontSize: 14, fontFace: LABEL, color: C.background2, align: "center", valign: "middle", objectName: "이름표 글자" });
    }
  };
  const cat = (s, m, x, y, w, h, name) => card(s, CAT + "0" + m + ".png", 1, x, y, w, h, name || ("갑냥이 " + m), "갑냥이 · " + m);
  const art = (s, f, x, y, w, h, name) => card(s, HF + f + ".png", meta[f], x, y, w, h, name);
  const num = (s, n, x, y, active) => {
    s.addShape(pres.shapes.OVAL, { x, y: y + 0.04, w: 0.42, h: 0.42, fill: { color: active ? C.accent1 : C.accent4 }, line: { color: C.text1, width: 2 }, objectName: "번호 " + n });
    T(s, String(n), { x, y: y + 0.04, w: 0.42, h: 0.42, fontSize: 16, bold: true, align: "center", valign: "middle", color: active ? C.background1 : C.text1, objectName: "번호 글자 " + n });
  };
  const line = (s, x, y, w) => s.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color: C.accent6, width: 1.5, dashType: "dash" }, objectName: "점선" });

  // 1 표지
  pres.addSection({ title: "시작" });
  let s = add("COVER", "시작", "그래서 이걸로\n뭘 해?",
    "AI를 처음 쓰면 다들 이렇게 물어요. 그래서 이걸로 뭘 해? 오늘 강의가 끝날 때는 이 질문이 이걸로 이것도 할 수 있구나로 바뀌어 있을 거예요.");
  T(s, "아는 만큼 쓰는 AI 강의", { x: 0.6, y: 0.85, w: 4, h: 0.4, fontSize: 16, bold: true, color: C.accent2, objectName: "강의 이름" });
  mark(s, 0.6, 3.35, "→ 이것도 할 수 있구나!", 26, C.background1, { color: C.accent1 });
  cat(s, "ENFP", 5.1, 0.5, 4.6, 4.7);

  // 2
  pres.addSection({ title: "질문 바꾸기" });
  s = add("PAPER", "질문 바꾸기", "처음엔 다들 같은 질문을 해요",
    "AI를 깔고 나면 대부분 막막해해요. 대화는 되는데, 그래서 이걸로 뭘 하지? 저도 처음엔 똑같았어요. 이 질문이 나오는 게 정상이에요.");
  mark(s, 0.6, 2.0, "“그래서 이걸로 뭘 해?”", 32, C.accent4);
  T(s, "AI를 처음 쓴 사람이\n가장 많이 하는 말", { x: 0.6, y: 3.0, w: 4.5, h: 0.9, fontSize: 20, color: C.text2, objectName: "설명" });
  cat(s, "INTP", 5.4, 1.3, 4.2, 3.9);

  // 3
  s = add("PAPER", "질문 바꾸기", "AI는 아는 만큼 쓸 수 있는 도구예요",
    "AI는 내가 아는 만큼 쓸 수 있는 게 많아지는 도구예요. 그래서 오늘 목표는 하나예요. 그래서 이걸로 뭘 해라는 질문을, 이걸로 이것도 할 수 있구나로 바꾸는 거예요.");
  T(s, "그래서 이걸로 뭘 해?", { x: 0.6, y: 1.75, w: 4.6, h: 0.5, fontSize: 24, color: C.text2, strike: "sngStrike", objectName: "이전 질문" });
  T(s, "↓", { x: 0.6, y: 2.35, w: 1, h: 0.5, fontSize: 24, bold: true, color: C.accent1, objectName: "화살표" });
  mark(s, 0.6, 2.95, "이것도 할 수 있구나!", 30, C.accent3);
  T(s, [{ text: "오늘의 목표  ", options: { bold: true, color: C.accent2 } }, { text: "이 질문을 바꾸기" }], { x: 0.6, y: 4.2, w: 4.6, h: 0.5, fontSize: 20, objectName: "오늘의 목표" });
  cat(s, "ENTJ", 5.4, 1.3, 4.2, 3.9);

  // 4
  s = add("PAPER", "질문 바꾸기", "쓸수록 보이고, 보일수록 편해져요",
    "제가 써 보면서 느낀 건, 하면 할수록 할 수 있는 게 눈에 보이기 시작한다는 거예요. 그러면 욕심이 나고, 할 수 있는 게 많아지고, 더 편해지고 싶어져요. 그래서 또 쓰게 돼요.");
  ["써 본다", "할 수 있는 게 보인다", "욕심이 난다", "할 수 있는 게 많아진다", "더 편해지고 싶어진다"].forEach((t, i) => {
    const y = 1.45 + i * 0.6; num(s, i + 1, 0.6, y, i === 4);
    T(s, t, { x: 1.2, y, w: 4.0, h: 0.5, fontSize: 20, bold: i === 4, valign: "middle", objectName: "단계 " + (i + 1) });
  });
  T(s, "→ 그래서 또 써요", { x: 0.6, y: 4.6, w: 4.4, h: 0.45, fontSize: 18, bold: true, color: C.accent1, objectName: "반복" });
  cat(s, "ESTP", 5.3, 1.3, 4.3, 3.9);

  // 로드맵
  s = add("PAPER", "질문 바꾸기", "오늘은 이 순서로 가요",
    "오늘은 세 단계로 갈게요. 먼저 클로드에게 나를 가르쳐요. 그다음 나를 잘 아는 클로드로 내가 편해지는 앱을 만들어요. 마지막으로 AI 비서 뮤즈, 피클 같은 친구들과 연결해서 같이 일하게 해요.");
  [["나를 가르치기", "AI가 나를 알게 해요"], ["내가 편해지는 앱 만들기", "클로드 코드에 말로 부탁해요"], ["AI 비서 뮤즈·피클과 일하기", "손발을 붙여 같이 움직여요"]].forEach((t, i) => {
    const y = 1.45 + i * 1.15; num(s, i + 1, 0.6, y, i === 2);
    T(s, t[0], { x: 1.2, y, w: 4.3, h: 0.5, fontSize: 21, bold: true, valign: "middle", objectName: "로드맵 " + (i + 1) });
    T(s, t[1], { x: 1.2, y: y + 0.5, w: 4.3, h: 0.4, fontSize: 17, color: C.text2, objectName: "로드맵 설명 " + (i + 1) });
  });
  cat(s, "ISTJ", 5.2, 1.5, 4.5, 3.5);

  // 5
  pres.addSection({ title: "1단계 나를 가르치기" });
  s = add("PAPER", "1단계 나를 가르치기", "클로드를 받으면 먼저 나를 가르쳐요",
    "그래서 클로드를 받으면 제일 먼저 할 일은, 이 친구에게 나에 대해 많이 알려 주는 거예요. 처음엔 나를 하나도 몰라요. 내 이야기를 많이 들려줄수록 나한테 딱 맞게 일해요.");
  T(s, "1단계", { x: 0.6, y: 1.35, w: 2, h: 0.4, fontSize: 16, bold: true, color: C.accent2, objectName: "단계 표시" });
  ["처음엔 나를 하나도 몰라요", "내 이야기를 많이 들려줄수록", "나에게 딱 맞게 일해요"].forEach((t, i) => {
    const y = 1.95 + i * 0.85; num(s, i + 1, 0.6, y, i === 2);
    T(s, t, { x: 1.2, y, w: 4.1, h: 0.5, fontSize: 21, bold: i === 2, valign: "middle", objectName: "가르치기 " + (i + 1) });
  });
  cat(s, "INFP", 5.3, 1.3, 4.3, 3.9);

  // 6 가르칠 것 9가지
  s = add("PAPER", "1단계 나를 가르치기", "이런 것들을 알려 주면 돼요",
    "알려 줄 건 정말 다양해요. 나에 대한 기본 정보, 평소에 찍는 사진과 영상과 글, 가고 싶은 곳, 취미, 인간관계, 고민, 진로, 좋아하는 것과 싫어하는 것까지. 생각날 때마다 하나씩 말해 주면 돼요.");
  ["나에 대한 정보", "사진·영상·글", "가고 싶은 곳", "나의 취미", "나의 인간관계", "나의 고민", "나의 진로", "좋아하는 것", "싫어하는 것"].forEach((t, i) => {
    const col = i % 3, row = Math.floor(i / 3), x = 0.6 + col * 3.0, y = 1.45 + row * 1.25;
    icon(s, i === 0 ? "k0" : "s" + i, x, y, 0.95, t + " 그림");
    T(s, t, { x: x + 1.1, y: y + 0.2, w: 1.85, h: 0.55, fontSize: 19, bold: true, valign: "middle", objectName: "가르칠 것 " + (i + 1) });
  });

  // 7
  s = add("PAPER", "1단계 나를 가르치기", "가르칠수록 AI가 나를 닮아가요",
    "이렇게 알려 주다 보면 AI가 점점 나를 닮아가요. 내 말투로 쓰고, 내가 좋아하는 걸 먼저 챙겨요. 결국 세상에서 나를 가장 잘 이해하는 AI가 돼요.");
  T(s, "내 말투로 쓰고", { x: 0.6, y: 1.7, w: 4.4, h: 0.5, fontSize: 22, objectName: "닮음 1" });
  T(s, "내가 좋아하는 걸 먼저 챙겨요", { x: 0.6, y: 2.35, w: 4.6, h: 0.5, fontSize: 22, objectName: "닮음 2" });
  T(s, "결국", { x: 0.6, y: 3.3, w: 2, h: 0.45, fontSize: 18, color: C.text2, objectName: "결국" });
  mark(s, 0.6, 3.75, "나를 가장 잘 이해하는 AI", 26, C.accent4);
  cat(s, "ENFJ", 5.3, 1.3, 4.3, 3.9);

  // 8
  s = add("PAPER", "1단계 나를 가르치기", "AI 사용법에는 정답이 없어요",
    "그래서 AI는 이렇게 써야 한다는 정답이 없어요. 사람마다 성향이 다 다르니까, 똑같은 AI도 사람마다 제각각으로 자라요. 남이 쓰는 방법을 따라 하기보다 나한테 맞게 키우는 게 중요해요.");
  ["ISTJ", "ENFP", "ESFJ"].forEach((m, i) => cat(s, m, 1.0 + i * 2.95, 1.25, 2.1, 2.45));
  [["꼼꼼한 사람", "꼼꼼히 챙기는 AI"], ["여행 좋아하는 사람", "여행 계획 짜는 AI"], ["장사하는 사람", "홍보 돕는 AI"]].forEach((p, i) => {
    const x = 0.75 + i * 2.95;
    T(s, p[0], { x, y: 3.85, w: 2.6, h: 0.4, fontSize: 17, color: C.text2, align: "center", objectName: "성향 " + (i + 1) });
    T(s, p[1], { x, y: 4.25, w: 2.6, h: 0.45, fontSize: 20, bold: true, color: C.accent1, align: "center", objectName: "자란 AI " + (i + 1) });
  });

  // 다리: 나를 가르쳤으면 → 편해지는 앱
  pres.addSection({ title: "2단계 나만의 앱" });
  s = add("PAPER", "2단계 나만의 앱", "나를 가르쳤으면, 이제 편해질 차례예요",
    "여기까지가 나를 가르치는 단계였어요. 클로드가 나를 잘 알게 됐으면, 이제 그 클로드로 내 생활을 편하게 해 줄 앱을 만들어요. 나를 아니까 나한테 딱 맞는 앱이 나와요.");
  cat(s, "INFP", 0.6, 1.4, 3.6, 2.7);
  T(s, "1  나를 가르치기 ✓", { x: 0.6, y: 4.25, w: 3.6, h: 0.45, fontSize: 20, bold: true, align: "center", color: C.text2, objectName: "1단계 끝" });
  T(s, "→", { x: 4.4, y: 2.4, w: 1.0, h: 0.8, fontSize: 44, bold: true, align: "center", color: C.accent1, objectName: "화살표" });
  cat(s, "ISFJ", 5.6, 1.4, 3.9, 2.7);
  T(s, "2  내가 편해지는 앱 만들기", { x: 5.3, y: 4.25, w: 4.4, h: 0.45, fontSize: 20, bold: true, align: "center", color: C.accent1, objectName: "2단계 시작" });

  // 9 클로드 코드
  s = add("PAPER", "2단계 나만의 앱", "다음 단계는 클로드 코드예요",
    "나를 충분히 가르쳤다면 다음 단계는 클로드 코드예요. 앱에서 이 꺾쇠 표시 있는 곳이에요. 코딩이라고 하면 어려워 보이지만, 클로드 코드는 내 말을 코드로 바꿔 주기 때문에 누구나 할 수 있어요.");
  T(s, "2단계", { x: 0.6, y: 1.35, w: 2, h: 0.4, fontSize: 16, bold: true, color: C.accent2, objectName: "단계 표시" });
  T(s, "</>", { x: 0.6, y: 1.75, w: 2.5, h: 1.0, fontSize: 54, bold: true, color: C.accent1, objectName: "코드 표시" });
  T(s, "앱에서 이 표시가 있는 곳", { x: 0.6, y: 2.85, w: 4.6, h: 0.45, fontSize: 20, objectName: "설명 1" });
  T(s, "내 말을 코드로 바꿔 줘요", { x: 0.6, y: 3.4, w: 4.6, h: 0.45, fontSize: 20, objectName: "설명 2" });
  mark(s, 0.6, 4.05, "코딩을 몰라도 돼요", 24, C.accent3);
  cat(s, "ENTP", 5.3, 1.3, 4.3, 3.9);

  // 10
  s = add("PAPER", "2단계 나만의 앱", "코딩으로 내 삶을 조금 더 편하게 만들어요",
    "코딩으로 뭘 하냐면, 지금 내 삶을 조금 더 편하게 만드는 거예요. 남이 만든 앱에 나를 맞추는 게 아니라, 내 생활에 딱 맞는 나만의 앱을 만드는 게 포인트예요.");
  T(s, "남이 만든 앱", { x: 0.6, y: 1.7, w: 4.4, h: 0.45, fontSize: 20, bold: true, color: C.text2, objectName: "남의 앱" });
  T(s, "내가 앱에 맞춰요", { x: 0.6, y: 2.15, w: 4.4, h: 0.45, fontSize: 20, color: C.text2, objectName: "남의 앱 설명" });
  line(s, 0.6, 2.9, 4.2);
  mark(s, 0.6, 3.2, "나만의 맞춤형 앱", 26, C.accent3);
  T(s, "앱이 내 생활에 맞춰요", { x: 0.6, y: 3.95, w: 4.4, h: 0.45, fontSize: 20, bold: true, objectName: "나만의 앱 설명" });
  cat(s, "ESFJ", 5.3, 1.3, 4.3, 3.9);

  // 11
  s = add("PAPER", "2단계 나만의 앱", "체험단은 아침마다 사이트를 하나씩 돌아요",
    "예를 들어 볼게요. 제가 리뷰 체험단이라면 아침에 일어나서 오늘 어떤 체험이 있는지 봐야 해요. 레뷰, 디너의여왕처럼 사이트가 많은데, 하나씩 들어가서 확인하느라 시간이 많이 걸려요.");
  T(s, "예를 들어", { x: 0.6, y: 1.35, w: 2, h: 0.4, fontSize: 16, bold: true, color: C.accent2, objectName: "예시 표시" });
  ["레뷰", "디너의여왕", "그 밖의 사이트들…"].forEach((t, i) => {
    const y = 1.9 + i * 0.6; num(s, i + 1, 0.6, y, false);
    T(s, t, { x: 1.2, y, w: 3.8, h: 0.5, fontSize: 20, valign: "middle", color: i === 2 ? C.text2 : C.text1, objectName: "사이트 " + (i + 1) });
  });
  mark(s, 0.6, 4.0, "매일 아침 시간이 많이 걸려요", 22, C.accent3);
  cat(s, "ISFJ", 5.2, 1.3, 4.4, 3.9);

  // 12 말 한마디
  s = add("PAPER", "2단계 나만의 앱", "불편할 때마다 말 한마디로 고쳐요",
    "그래서 코딩으로 이걸 한 번에 모아 보게 만들어요. 그런데 중복 업체가 너무 많이 뜨면 중복은 빼고 하나만 보여 달라고 해요. 나랑 상관없는 게 많으면 내 관심사 먼저 보여 달라고 하고요, 이미 나를 알고 있으니까요. 너무 난잡하면 카테고리로 나눠 달라고 하면 돼요.");
  T(s, "이럴 때", { x: 0.6, y: 1.35, w: 2.4, h: 0.35, fontSize: 14, bold: true, color: C.text2, objectName: "열 제목 1" });
  T(s, "이렇게 말해요", { x: 3.2, y: 1.35, w: 2.8, h: 0.35, fontSize: 14, bold: true, color: C.text2, objectName: "열 제목 2" });
  [["하나씩 보기 힘들다", "“한 번에 모아 줘”"], ["중복 업체가 많다", "“중복은 빼 줘”"], ["상관없는 게 많다", "“내 관심사 먼저”"], ["너무 난잡하다", "“카테고리로 나눠 줘”"]].forEach((f, i) => {
    const y = 1.8 + i * 0.78;
    T(s, f[0], { x: 0.6, y, w: 2.5, h: 0.5, fontSize: 19, valign: "middle", objectName: "문제 " + (i + 1) });
    mark(s, 3.2, y + 0.02, f[1], 19, C.accent3, { color: C.accent1 });
    if (i < 3) line(s, 0.6, y + 0.66, 5.6);
  });
  T(s, "* 1단계에서 나를 가르쳐 둬서 “내 관심사”만 말해도 알아들어요", { x: 0.6, y: 4.95, w: 6.2, h: 0.3, fontSize: 12, color: C.text2, objectName: "메모" });
  cat(s, "ESFP", 6.6, 2.0, 3.0, 3.0);

  // 13
  s = add("PAPER", "2단계 나만의 앱", "3년 걸리던 개발이 이제 몇 시간이면 돼요",
    "예전에는 이런 프로그램 하나 만드는 데 3년이 걸렸다면, 지금은 짧으면 30분, 길면 3시간이에요. 개발자만 하던 일을 이제 누구나 하는 시대예요.");
  T(s, "예전", { x: 0.6, y: 1.5, w: 2, h: 0.4, fontSize: 18, color: C.text2, objectName: "예전" });
  T(s, "3년", { x: 0.6, y: 1.9, w: 3, h: 0.9, fontSize: 48, bold: true, color: C.accent5, strike: "sngStrike", objectName: "예전 시간" });
  T(s, "지금", { x: 0.6, y: 2.95, w: 2, h: 0.4, fontSize: 18, bold: true, color: C.accent1, objectName: "지금" });
  T(s, "30분~3시간", { x: 0.6, y: 3.35, w: 4.6, h: 0.9, fontSize: 48, bold: true, color: C.accent1, objectName: "지금 시간" });
  T(s, "개발자만 하던 일을 이제 누구나 해요", { x: 0.6, y: 4.45, w: 4.8, h: 0.45, fontSize: 18, bold: true, objectName: "결론" });
  cat(s, "ESTJ", 5.3, 1.3, 4.3, 3.9);

  // 14
  s = add("PAPER", "2단계 나만의 앱", "오늘부터 내 하루를 관찰해 보세요",
    "그러려면 먼저 내 하루를 관찰해 보세요. 어디서 시간이 많이 드는지, 어디가 불편한지요. 그리고 그 불편한 점, 오늘 있었던 일, 오늘의 영감 같은 걸 AI에게 계속 말해 주세요. 그게 또 학습이 돼요.");
  [["o0", "시간이 새는 곳"], ["o1", "불편한 점"], ["o2", "오늘의 일과 영감"]].forEach((o, i) => {
    const y = 1.45 + i * 0.85; icon(s, o[0], 0.6, y, 0.7, o[1] + " 그림");
    T(s, o[1], { x: 1.5, y: y + 0.1, w: 3.6, h: 0.5, fontSize: 21, bold: true, valign: "middle", objectName: "관찰 " + (i + 1) });
  });
  mark(s, 0.6, 4.2, "→ AI에게 계속 말해 주기", 22, C.accent4);
  cat(s, "INFJ", 5.3, 1.3, 4.3, 3.9);

  // 15 뇌와 손발
  pres.addSection({ title: "3단계 손발 붙이기" });
  s = add("PAPER", "3단계 손발 붙이기", "클로드는 뇌, 연결 프로그램은 손발이에요",
    "그런데 문제가 하나 있어요. 클로드 코드만으로는 일을 다 할 수 없어요. 클로드는 뇌를 담당해요. 뇌가 아무리 좋아도 손발이 없으면 아무것도 못 하잖아요. 그 손발을 해 주는 프로그램들이 따로 있어요.");
  T(s, "3단계", { x: 0.6, y: 1.35, w: 2, h: 0.4, fontSize: 16, bold: true, color: C.accent2, objectName: "단계 표시" });
  icon(s, "o3", 0.6, 1.9, 0.75, "뇌 그림");
  T(s, [{ text: "뇌 ", options: { bold: true } }, { text: "= 클로드", options: { bold: true, color: C.accent1 } }], { x: 1.55, y: 1.9, w: 3.6, h: 0.45, fontSize: 22, objectName: "뇌" });
  T(s, "생각하고 판단해요", { x: 1.55, y: 2.35, w: 3.6, h: 0.4, fontSize: 18, color: C.text2, objectName: "뇌 설명" });
  icon(s, "t3", 0.6, 3.0, 0.75, "연필과 자 그림");
  T(s, [{ text: "손발 ", options: { bold: true } }, { text: "= 연결 프로그램", options: { bold: true, color: C.accent1 } }], { x: 1.55, y: 3.0, w: 3.8, h: 0.45, fontSize: 22, objectName: "손발" });
  T(s, "가져오고, 만들고, 올려요", { x: 1.55, y: 3.45, w: 3.8, h: 0.4, fontSize: 18, color: C.text2, objectName: "손발 설명" });
  T(s, "뇌가 좋아도 손발이 없으면 아무것도 못 해요", { x: 0.6, y: 4.4, w: 4.8, h: 0.5, fontSize: 17, bold: true, objectName: "결론" });
  cat(s, "INTJ", 5.3, 1.3, 4.3, 3.9);

  // 16 손발 목록
  s = add("PAPER", "3단계 손발 붙이기", "손발 프로그램은 외우지 말고 이해만 해요",
    "손발 프로그램은 이런 것들이 있어요. 지금 다 외우려고 하면 힘드니까, 이런 게 있구나 하고 이해만 하고 넘어가세요. 집에 가서 하나씩 깔아서 써 보면 금방 익숙해져요.");
  [["자료 보관", "구글 드라이브"], ["그림·영상", "힉스필드"], ["목소리", "ElevenLabs"], ["디자인", "Canva"], ["자료 찾기", "웹 검색"], ["분석", "vidIQ"], ["메일·일정", "Gmail·캘린더"], ["문서 정리", "Notion"]].forEach((h, i) => {
    const col = i % 4, row = Math.floor(i / 4), x = 0.6 + col * 1.62, y = 1.45 + row * 1.6;
    icon(s, "t" + i, x, y, 0.8, h[0] + " 그림");
    T(s, h[0], { x, y: y + 0.88, w: 1.55, h: 0.35, fontSize: 17, bold: true, objectName: "역할 " + (i + 1) });
    T(s, h[1], { x, y: y + 1.22, w: 1.55, h: 0.3, fontSize: 13, color: C.text2, objectName: "이름 " + (i + 1) });
  });
  T(s, "오늘은 이해만, 설치는 집에 가서 하나씩", { x: 0.6, y: 4.85, w: 6.2, h: 0.4, fontSize: 17, bold: true, color: C.accent1, objectName: "안내" });
  cat(s, "ISTP", 7.0, 1.9, 2.7, 3.0);

  // 17
  s = add("PAPER", "3단계 손발 붙이기", "구글 드라이브는 클로드의 자료 창고예요",
    "대표적으로 구글 드라이브는 자료 담당이에요. 내 사진과 영상을 드라이브에 올려 두면, 클로드가 필요한 이미지를 알아서 찾아서 가져다 써요. 그래서 드라이브에 자료를 모아 두는 걸 기본으로 해요.");
  ["내 사진·영상·글", "구글 드라이브에 올려 두면", "클로드가 알아서 찾아 써요"].forEach((t, i) => {
    const y = 1.55 + i * 0.85; num(s, i + 1, 0.6, y, i === 2);
    T(s, t, { x: 1.2, y, w: 4.1, h: 0.5, fontSize: 21, bold: i === 2, valign: "middle", objectName: "흐름 " + (i + 1) });
  });
  mark(s, 0.6, 4.2, "자료는 드라이브에 모아 두기", 22, C.accent4);
  cat(s, "ISFP", 5.3, 1.3, 4.3, 3.9);

  // 뮤즈·피클 소개
  s = add("PAPER", "3단계 손발 붙이기", "AI 비서 뮤즈와 피클을 소개해요",
    "여기서 AI 비서를 소개할게요. 뮤즈와 피클이에요. 클로드가 뇌라면, 이 친구들은 옆에서 같이 일하는 비서예요. 뮤즈는 인스타에서 본 좋은 영감이나 재밌는 영상을 챙겨 줘요. 이 친구들은 구글 드라이브로 클로드와 이야기해요.");
  art(s, "i31", 1.5, 1.2, 7.0, 2.75, "AI 비서 뮤즈와 피클");
  [["뮤즈", "인스타에서 본 영감·영상을 챙겨요"], ["피클", "내 일을 옆에서 거들어요"]].forEach((c, i) => {
    const x = 1.95 + i * 3.05;
    T(s, c[0], { x, y: 4.0, w: 3.2, h: 0.45, fontSize: 22, bold: true, align: "center", color: i === 0 ? C.accent1 : C.accent2, objectName: c[0] + " 이름" });
    T(s, c[1], { x, y: 4.45, w: 3.2, h: 0.4, fontSize: 16, align: "center", objectName: c[0] + " 설명" });
  });

  // 18
  s = add("PAPER", "3단계 손발 붙이기", "AI 비서끼리는 드라이브로 대화해요",
    "드라이브는 AI끼리의 소통 창구도 돼요. AI 비서 뮤즈나 피클과 연결하면, 뮤즈가 인스타에서 본 좋은 영감이나 재밌는 영상을 드라이브로 클로드에게 전해 줘요. 클로드는 그걸 확인하고 그걸 토대로 영상을 만들어요. 이렇게 서로 주고받으며 일해요.");
  art(s, "i32", 1.0, 1.15, 8.0, 2.7, "뮤즈와 피클이 폴더에 편지를 넣고 AI 친구가 받는 모습");
  [["AI 비서 (뮤즈·피클)", "인스타에서 본 영감을 올려요"], ["구글 드라이브", "둘의 소통 창구"], ["클로드", "확인하고 영상으로 만들어요"]].forEach((c, i) => {
    const x = 0.6 + i * 3.0;
    T(s, c[0], { x, y: 3.95, w: 2.8, h: 0.4, fontSize: 18, bold: true, align: "center", color: i === 1 ? C.accent2 : C.accent1, objectName: "소통 이름 " + (i + 1) });
    T(s, c[1], { x, y: 4.35, w: 2.8, h: 0.4, fontSize: 16, align: "center", objectName: "소통 설명 " + (i + 1) });
  });

  // 보너스: 명령어 50
  pres.addSection({ title: "보너스 명령어 50" });
  const CMDS = JSON.parse(fs.readFileSync(__dirname + "/cmds.json", "utf8"));
  const CT = ["AI는 놓친 돈과 혜택도 찾아 줘요", "어려운 서류·계약·민원도 맡길 수 있어요", "사진 한 장으로 집안일과 건강을 챙겨요", "질문으로 나를 가르치고 알아가요", "말하기 어려운 순간도 AI와 연습해요", "배우고 일할 때 옆자리 선생님이 돼요", "클로드 코드로 나만의 앱을 만들어요"];
  s = add("PAPER", "보너스 명령어 50", "생각도 못한 명령어 50개를 모았어요",
    "이제 '이것도 할 수 있구나'를 직접 느껴 볼 차례예요. 실제로 써 보면 정말 유용한 명령어 50개를 일곱 갈래로 모았어요. 그대로 따라 말하고, 괄호 안만 내 상황으로 바꾸면 돼요.");
  CMDS.forEach((c, i) => {
    const col = i % 4, row = Math.floor(i / 4), x = 0.6 + col * 2.25 + (row === 1 ? 1.1 : 0), y = 1.45 + row * 1.75;
    icon(s, "c" + i, x + 0.55, y, 0.85, c.name + " 그림");
    T(s, c.name.replace("클로드 코드로 ", ""), { x, y: y + 0.95, w: 1.95, h: 0.6, fontSize: 15, bold: true, align: "center", objectName: "갈래 " + (i + 1) });
  });
  mark(s, 0.6, 4.7, "그대로 따라 말하고 [ ]만 내 상황으로 바꿔요", 16, C.accent4);
  const runs = (str) => str.split(/(\[[^\]]+\])/).filter(Boolean).map(p => p.startsWith("[") ? { text: p, options: { bold: true, color: C.accent1 } } : { text: p });
  CMDS.forEach((c, ci) => {
    for (let k = 0; k < c.items.length; k += 4) {
      const part = c.items.slice(k, k + 4), pg = k / 4 + 1, tot = Math.ceil(c.items.length / 4);
      s = add("PAPER", "보너스 명령어 50", CT[ci],
        c.name + " 명령어예요. " + part.map(it => it[0] + "번, “" + it[1] + "”.").join(" ") + " 이렇게 그대로 말하면 돼요.", 8.0);
      T(s, (ci + 1) + ". " + c.name + "   " + pg + "/" + tot, { x: 0.6, y: 1.05, w: 6, h: 0.35, fontSize: 14, bold: true, color: C.accent2, objectName: "갈래 표시" });
      icon(s, "c" + ci, 8.7, 0.35, 0.85, c.name + " 그림");
      part.forEach((it, j) => {
        const y = 1.55 + j * 0.92;
        s.addShape(pres.shapes.OVAL, { x: 0.6, y: y + 0.02, w: 0.46, h: 0.46, fill: { color: C.accent4 }, line: { color: C.text1, width: 1.25 }, objectName: "번호 " + it[0] });
        T(s, String(it[0]), { x: 0.6, y: y + 0.02, w: 0.46, h: 0.46, fontSize: 14, bold: true, align: "center", valign: "middle", objectName: "번호 글자 " + it[0] });
        const full = "“" + it[1] + "”", tot = tw(full, 17), nl = Math.ceil(tot / 7.6);
        const bw = nl > 1 ? Math.min(7.9, tot / nl + 1.4) : 7.9; // 줄 길이를 고르게 해서 마지막 줄에 한 단어만 남지 않게
        T(s, runs(full), { x: 1.25, y, w: bw, h: 0.85, fontSize: 17, objectName: "명령어 " + it[0] });
      });
    }
  });
  s = add("PAPER", "보너스 명령어 50", "쓸 때는 이 세 가지만 지켜요",
    "명령어를 쓸 때 세 가지만 기억해 주세요. 주민번호나 계좌번호 같은 건 가리고 넣고, 지원금이나 계약, 건강처럼 중요한 건 공식 사이트나 전문가에게 한 번 더 확인하고, 답이 마음에 안 들면 계속 고쳐 달라고 하세요.");
  [["개인정보는 가리고 넣기", "주민번호·계좌번호·상세 주소 대신 나이대·지역만"], ["중요한 건 한 번 더 확인", "지원금·세금·계약·건강은 공식 사이트나 전문가에게"], ["마음에 안 들면 계속 고치기", "“더 짧게”, “이건 빼 줘”처럼 다시 부탁해요"]].forEach((t, i) => {
    const y = 1.45 + i * 1.15; num(s, i + 1, 0.6, y, i === 2);
    T(s, t[0], { x: 1.2, y, w: 4.3, h: 0.5, fontSize: 21, bold: true, valign: "middle", objectName: "지킬 것 " + (i + 1) });
    T(s, t[1], { x: 1.2, y: y + 0.5, w: 4.4, h: 0.4, fontSize: 15, color: C.text2, objectName: "지킬 것 설명 " + (i + 1) });
  });
  cat(s, "ENTJ", 5.5, 1.3, 4.1, 3.9);

  // 19 마무리
  pres.addSection({ title: "마무리" });
  s = add("PAPER", "마무리", "이제 “이것도 할 수 있구나!” 할 차례예요",
    "오늘 집에 가서 딱 세 가지만 해 보세요. 클로드를 받아서 나를 가르치고, 내 하루에서 불편한 것 하나를 적고, 클로드 코드로 그걸 해결하는 첫 앱을 만들어 보세요. 그러면 그래서 이걸로 뭘 해가 이것도 할 수 있구나로 바뀌어 있을 거예요.");
  T(s, "집에 가서 이 세 가지만", { x: 0.6, y: 1.4, w: 4, h: 0.4, fontSize: 16, bold: true, color: C.accent2, objectName: "숙제 안내" });
  ["클로드 받고 나를 가르치기", "불편한 일 하나 적기", "클로드 코드로 첫 앱 만들기"].forEach((t, i) => {
    const y = 2.0 + i * 0.85; num(s, i + 1, 0.6, y, i === 2);
    T(s, t, { x: 1.2, y, w: 4.1, h: 0.5, fontSize: 21, bold: true, valign: "middle", objectName: "숙제 " + (i + 1) });
  });
  cat(s, "ENFJ", 5.3, 1.3, 4.3, 3.9);

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  // 한글 글꼴 고정: ea 문자셋을 중국어(-122)→한국어(-127), 테마 ea/cs 채우기
  const JSZip = require("jszip");
  const zip = await JSZip.loadAsync(fs.readFileSync(OUT));
  for (const name of Object.keys(zip.files)) {
    if (!/^ppt\/(slides|slideLayouts|slideMasters|theme|notesSlides|notesMasters)\/[^/]+\.xml$/.test(name)) continue;
    let x = await zip.file(name).async("string");
    x = x.replace(/charset="-122"/g, 'charset="-127"').replace(/lang="en-US"/g, 'lang="ko-KR" altLang="en-US"')
         .replace(/<a:majorFont>([\s\S]*?)<\/a:majorFont>/, (m) => m.replace(/<a:(ea|cs) typeface=""\/>/g, `<a:$1 typeface="${HEAD}"/>`))
         .replace(/<a:minorFont>([\s\S]*?)<\/a:minorFont>/, (m) => m.replace(/<a:(ea|cs) typeface=""\/>/g, `<a:$1 typeface="${FONT}"/>`));
    zip.file(name, x);
  }
  fs.writeFileSync(OUT, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  console.log("written", titles.length);
})();
