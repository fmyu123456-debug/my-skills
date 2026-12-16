const pptxgen = require("pptxgenjs");
const React = require("react");
const RDS = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa6");
const fs = require("fs");
const { applyTheme } = require("/root/.claude/skills/synced/d9ef7ebb-96ce-40b1-b3f7-4f8a80aa1c84_5bd60d34-a3da-4031-add7-162c9c208674/pptx/scripts/apply_theme.js");

const OUT = __dirname + "/AI_아는만큼_쓰는_강의.pptx";
const IMG = __dirname + "/img/";
const FONT = "Malgun Gothic";
const HEX = { ink: "2B2A33", muted: "5F5E6B", orange: "F08A24", purple: "7B61FF", red: "E5484D", tint: "FFF3E6", line: "E7E3EE", grey: "B9B7C2" };
const THEME = {
  name: "아는 만큼 쓰는 AI",
  headFontFace: FONT, bodyFontFace: FONT,
  colors: { dk1: HEX.ink, lt1: "FFFFFF", dk2: HEX.muted, lt2: HEX.tint, accent1: HEX.orange, accent2: HEX.purple, accent3: HEX.red, accent4: "FFD9B3", accent5: "E9E4FF", accent6: HEX.line, hlink: HEX.purple, folHlink: HEX.muted },
};

async function icon(Comp, color) {
  const svg = RDS.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  return "image/png;base64," + (await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer()).toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.title = "그래서 이걸로 뭘 해? → 이것도 할 수 있구나!";
  pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "DARK", background: { color: C.text1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.2, w: 5.0, h: 1.9, fontSize: 34, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.3, w: 5.0, h: 0.9, fontSize: 18, color: C.accent4, valign: "top", align: "left", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT", background: { color: C.background1 },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 28, bold: true, color: C.text1, valign: "middle", margin: 0 }, text: "" } }],
    slideNumber: { x: 9.1, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.text2, align: "right" },
  });

  const titles = [];
  const add = (master, section, title, notes) => {
    const s = pres.addSlide({ masterName: master, sectionTitle: section });
    s.addText(title, { placeholder: "title" });
    s.addNotes(notes);
    titles.push([title.replace(/\n/g, " "), notes]);
    return s;
  };
  const card = (s, x, y, w, h, o = {}) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h, rectRadius: o.r || 0.12, fill: { color: o.fill || C.background1 },
    line: { color: o.line || C.accent6, width: o.lw || 1.25 },
    shadow: o.shadow === false ? undefined : { type: "outer", color: "000000", opacity: 0.08, blur: 6, offset: 2, angle: 90 },
    objectName: o.name || "카드",
  });
  const T = (s, text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 18, color: C.text1, valign: "top" }, o));
  const sz = {};
  for (const f of ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "stop"]) { const m = await sharp(IMG + f + ".png").metadata(); sz[f] = m.width / m.height; }
  const pic = (s, f, cx, y, h, name) => { const w = h * sz[f]; s.addImage({ path: IMG + f + ".png", x: cx - w / 2, y, w, h, altText: name, objectName: name }); };
  const dot = async (s, x, y, d, Comp, fill, color, name) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill, width: 0 }, objectName: name + " 원" });
    const k = d * 0.56;
    s.addImage({ data: await icon(Comp, color), x: x + (d - k) / 2, y: y + (d - k) / 2, w: k, h: k, altText: name, objectName: name });
  };
  const arrow = (s, x, y, w, h, color, name) => s.addShape(pres.shapes.RIGHT_ARROW, { x, y, w, h, fill: { color: color || C.accent4 }, line: { color: color || C.accent4, width: 0 }, objectName: name || "화살표" });
  const bubble = (s, x, y, w, h, text, fill, color, size, name) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: h / 2, fill: { color: fill }, line: { color: fill, width: 0 }, objectName: name });
    T(s, text, { x, y, w, h, fontSize: size, bold: true, color, align: "center", valign: "middle", objectName: name + " 글자" });
  };

  // ── 1 표지
  pres.addSection({ title: "시작" });
  let s = add("DARK", "시작", "그래서 이걸로\n뭘 해?",
    "AI를 처음 쓰면 다들 이렇게 물어요. 그래서 이걸로 뭘 해? 오늘 강의가 끝날 때는 이 질문이 이걸로 이것도 할 수 있구나로 바뀌어 있을 거예요.");
  s.addText([{ text: "→ ", options: { color: C.background1 } }, { text: "이것도 할 수 있구나!", options: { bold: true } }], { placeholder: "body" });
  s.addShape(pres.shapes.OVAL, { x: 6.05, y: 0.95, w: 3.5, h: 3.5, fill: { color: C.background1 }, line: { color: C.background1, width: 0 }, objectName: "표지 원" });
  pic(s, "s1", 7.0, 1.55, 2.2, "사람 그림");
  pic(s, "s8", 8.55, 1.55, 2.2, "AI 비서 그림");
  pic(s, "s3", 7.8, 2.85, 1.5, "AI 그림");

  // ── 2 공감
  pres.addSection({ title: "질문 바꾸기" });
  s = add("CONTENT", "질문 바꾸기", "처음엔 다들 같은 질문을 해요",
    "AI를 깔고 나면 대부분 막막해해요. 대화는 되는데, 그래서 이걸로 뭘 하지? 저도 처음엔 똑같았어요. 이 질문이 나오는 게 정상이에요.");
  pic(s, "s3", 2.2, 1.4, 3.2, "고민하는 AI 그림");
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 4.3, y: 1.7, w: 5.2, h: 1.5, rectRadius: 0.3, fill: { color: C.background2 }, line: { color: C.accent4, width: 1.5 }, objectName: "말풍선" });
  T(s, "\"그래서 이걸로 뭘 해?\"", { x: 4.3, y: 1.7, w: 5.2, h: 1.5, fontSize: 30, bold: true, align: "center", valign: "middle", objectName: "말풍선 글자" });
  T(s, "AI를 처음 쓴 사람이 가장 많이 하는 말", { x: 4.3, y: 3.45, w: 5.2, h: 0.4, fontSize: 18, color: C.text2, align: "center", objectName: "말풍선 설명" });

  // ── 3 핵심
  s = add("CONTENT", "질문 바꾸기", "AI는 아는 만큼 쓸 수 있는 도구예요",
    "AI는 내가 아는 만큼 쓸 수 있는 게 많아지는 도구예요. 그래서 오늘 목표는 하나예요. 그래서 이걸로 뭘 해라는 질문을, 이걸로 이것도 할 수 있구나로 바꾸는 거예요.");
  bubble(s, 0.5, 1.9, 3.6, 1.1, "그래서 이걸로 뭘 해?", "EEEDF2", C.text2, 22, "이전 질문");
  arrow(s, 4.35, 2.15, 1.3, 0.6, C.accent1, "바뀌는 화살표");
  bubble(s, 5.9, 1.9, 3.6, 1.1, "이것도 할 수 있구나!", C.accent1, C.background1, 22, "바뀐 생각");
  card(s, 0.5, 3.6, 9.0, 1.2, { fill: C.background2, line: C.background2, shadow: false, name: "목표 상자" });
  T(s, [{ text: "오늘의 목표  ", options: { bold: true, color: C.accent1 } }, { text: "이 질문을 바꾸는 것" }], { x: 0.8, y: 3.6, w: 8.4, h: 1.2, fontSize: 22, valign: "middle", objectName: "오늘의 목표" });

  // ── 4 선순환
  s = add("CONTENT", "질문 바꾸기", "쓸수록 보이고, 보일수록 편해져요",
    "제가 써 보면서 느낀 건, 하면 할수록 할 수 있는 게 눈에 보이기 시작한다는 거예요. 그러면 욕심이 나고, 할 수 있는 게 많아지고, 더 편해지고 싶어져요. 그래서 또 쓰게 돼요.");
  const loop = [[fa.FaHand, "써 본다"], [fa.FaLightbulb, "할 수 있는 게\n보인다"], [fa.FaStar, "욕심이 난다"], [fa.FaLayerGroup, "할 수 있는 게\n많아진다"], [fa.FaHeart, "더 편해지고\n싶어진다"]];
  for (let i = 0; i < loop.length; i++) {
    const x = 0.5 + i * 1.86;
    card(s, x, 1.45, 1.6, 2.4, { name: "순환 카드 " + (i + 1) });
    await dot(s, x + 0.45, 1.7, 0.7, loop[i][0], C.background2, HEX.orange, "순환 아이콘 " + (i + 1));
    T(s, loop[i][1], { x: x + 0.08, y: 2.6, w: 1.44, h: 1.0, fontSize: 17, bold: true, align: "center", objectName: "순환 단계 " + (i + 1) });
    if (i < loop.length - 1) arrow(s, x + 1.62, 2.5, 0.22, 0.3, C.accent4, "순환 화살표 " + (i + 1));
  }
  await dot(s, 0.5, 4.25, 0.55, fa.FaArrowRotateRight, C.accent1, "FFFFFF", "반복 아이콘");
  T(s, "그래서 또 써요. 이 고리가 계속 돌아요", { x: 1.25, y: 4.25, w: 8.0, h: 0.55, fontSize: 20, bold: true, valign: "middle", objectName: "반복 설명" });

  // ── 5 나를 가르치기
  pres.addSection({ title: "1단계 나를 가르치기" });
  s = add("CONTENT", "1단계 나를 가르치기", "클로드를 받으면 먼저 나를 가르쳐요",
    "그래서 클로드를 받으면 제일 먼저 할 일은, 이 친구에게 나에 대해 많이 알려 주는 거예요. 처음엔 나를 하나도 몰라요. 내 이야기를 많이 들려줄수록 나한테 딱 맞게 일해요.");
  card(s, 0.5, 1.3, 3.6, 3.85, { fill: C.background2, line: C.background2, shadow: false, name: "그림 카드" });
  pic(s, "s1", 1.6, 1.7, 2.4, "사람 그림");
  pic(s, "s3", 3.15, 2.75, 1.5, "AI 그림");
  const teach = [["1", "처음엔 나를 하나도 몰라요"], ["2", "내 이야기를 많이 들려줄수록"], ["3", "나에게 딱 맞게 일해요"]];
  teach.forEach((t, i) => {
    const y = 1.55 + i * 1.15;
    s.addShape(pres.shapes.OVAL, { x: 4.5, y, w: 0.6, h: 0.6, fill: { color: i === 2 ? C.accent1 : C.background2 }, line: { color: C.background1, width: 0 }, objectName: "순서 원 " + t[0] });
    T(s, t[0], { x: 4.5, y, w: 0.6, h: 0.6, fontSize: 20, bold: true, align: "center", valign: "middle", color: i === 2 ? C.background1 : C.accent1, objectName: "순서 " + t[0] });
    T(s, t[1], { x: 5.35, y, w: 4.2, h: 0.6, fontSize: 22, bold: i === 2, valign: "middle", objectName: "가르치기 " + t[0] });
  });

  // ── 6 가르칠 것
  s = add("CONTENT", "1단계 나를 가르치기", "이런 것들을 알려 주면 돼요",
    "알려 줄 건 정말 다양해요. 나에 대한 기본 정보, 평소에 찍는 사진과 영상과 글, 가고 싶은 곳, 취미, 인간관계, 고민, 진로, 좋아하는 것과 싫어하는 것까지. 생각날 때마다 하나씩 말해 주면 돼요.");
  const learn = [[fa.FaUser, "나에 대한 정보"], [fa.FaCamera, "사진·영상·글"], [fa.FaPlaneDeparture, "가고 싶은 곳"], [fa.FaGuitar, "나의 취미"], [fa.FaUserGroup, "나의 인간관계"], [fa.FaCircleQuestion, "나의 고민"], [fa.FaRoute, "나의 진로"], [fa.FaHeart, "좋아하는 것"], [fa.FaHeartCrack, "싫어하는 것"]];
  for (let i = 0; i < learn.length; i++) {
    const col = i % 3, row = Math.floor(i / 3), x = 0.5 + col * 3.08, y = 1.3 + row * 1.3;
    card(s, x, y, 2.84, 1.1, { name: "가르칠 것 카드 " + (i + 1) });
    await dot(s, x + 0.25, y + 0.25, 0.6, learn[i][0], i >= 7 ? C.accent5 : C.background2, i >= 7 ? HEX.purple : HEX.orange, "가르칠 것 아이콘 " + (i + 1));
    T(s, learn[i][1], { x: x + 1.05, y: y + 0.25, w: 1.7, h: 0.6, fontSize: 18, bold: true, valign: "middle", objectName: "가르칠 것 " + (i + 1) });
  }

  // ── 7 나를 닮아가요
  s = add("CONTENT", "1단계 나를 가르치기", "가르칠수록 AI가 나를 닮아가요",
    "이렇게 알려 주다 보면 AI가 점점 나를 닮아가요. 내 말투로 쓰고, 내가 좋아하는 걸 먼저 챙겨요. 결국 세상에서 나를 가장 잘 이해하는 AI가 돼요.");
  card(s, 0.5, 1.3, 3.4, 3.0, { name: "나 카드" });
  pic(s, "s1", 2.2, 1.5, 2.1, "나 그림");
  T(s, "나", { x: 0.5, y: 3.7, w: 3.4, h: 0.45, fontSize: 22, bold: true, align: "center", objectName: "나 이름" });
  card(s, 6.1, 1.3, 3.4, 3.0, { line: C.accent1, lw: 2, name: "AI 카드" });
  pic(s, "s3", 7.8, 1.5, 2.1, "AI 그림");
  T(s, "나를 닮은 AI", { x: 6.1, y: 3.7, w: 3.4, h: 0.45, fontSize: 22, bold: true, align: "center", color: C.accent1, objectName: "AI 이름" });
  await dot(s, 4.45, 2.15, 1.1, fa.FaHeart, C.accent1, "FFFFFF", "닮아감 아이콘");
  T(s, "닮아가요", { x: 4.0, y: 3.35, w: 2.0, h: 0.4, fontSize: 18, bold: true, align: "center", color: C.accent1, objectName: "닮아감" });
  T(s, "결국 나를 가장 잘 이해하는 AI가 돼요", { x: 0.5, y: 4.55, w: 9.0, h: 0.5, fontSize: 22, bold: true, align: "center", objectName: "결론" });

  // ── 8 정답 없음
  s = add("CONTENT", "1단계 나를 가르치기", "AI 사용법에는 정답이 없어요",
    "그래서 AI는 이렇게 써야 한다는 정답이 없어요. 사람마다 성향이 다 다르니까, 똑같은 AI도 사람마다 제각각으로 자라요. 남이 쓰는 방법을 따라 하기보다 나한테 맞게 키우는 게 중요해요.");
  const ppl = [["꼼꼼한 사람", "꼼꼼하게 챙기는 AI"], ["여행을 좋아하는 사람", "여행 계획을 짜는 AI"], ["장사하는 사람", "홍보를 돕는 AI"]];
  ppl.forEach((p, i) => {
    const x = 0.5 + i * 3.08;
    card(s, x, 1.35, 2.84, 2.9, { name: "성향 카드 " + (i + 1) });
    T(s, p[0], { x: x + 0.2, y: 1.6, w: 2.44, h: 0.5, fontSize: 18, color: C.text2, align: "center", objectName: "성향 " + (i + 1) });
    s.addShape(pres.shapes.DOWN_ARROW, { x: x + 1.22, y: 2.25, w: 0.4, h: 0.6, fill: { color: C.accent4 }, line: { color: C.accent4, width: 0 }, objectName: "성향 화살표 " + (i + 1) });
    T(s, p[1], { x: x + 0.2, y: 3.05, w: 2.44, h: 0.9, fontSize: 20, bold: true, align: "center", color: C.accent1, objectName: "자란 AI " + (i + 1) });
  });
  T(s, "성향이 다르니 AI도 제각각으로 자라요", { x: 0.5, y: 4.55, w: 9.0, h: 0.5, fontSize: 20, bold: true, align: "center", objectName: "정답 없음 결론" });

  // ── 9 클로드 코드
  pres.addSection({ title: "2단계 나만의 앱" });
  s = add("CONTENT", "2단계 나만의 앱", "다음 단계는 클로드 코드로 코딩해 보는 거예요",
    "나를 충분히 가르쳤다면 다음 단계는 클로드 코드예요. 앱에서 이 꺾쇠 표시 있는 곳이에요. 코딩이라고 하면 어려워 보이지만, 클로드 코드는 내 말을 코드로 바꿔 주기 때문에 누구나 할 수 있어요.");
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 1.35, w: 3.6, h: 3.6, rectRadius: 0.3, fill: { color: C.text1 }, line: { color: C.text1, width: 0 }, objectName: "코드 표시 상자" });
  T(s, "</>", { x: 0.5, y: 1.35, w: 3.6, h: 3.0, fontSize: 96, bold: true, color: C.accent1, align: "center", valign: "middle", objectName: "코드 표시" });
  T(s, "클로드 코드", { x: 0.5, y: 4.2, w: 3.6, h: 0.5, fontSize: 20, bold: true, color: C.background1, align: "center", objectName: "코드 이름" });
  const code = [["앱에서 </> 표시가 있는 곳", false], ["내 말을 코드로 바꿔 줘요", false], ["그래서 코딩을 몰라도 돼요", true]];
  code.forEach((c, i) => {
    const y = 1.6 + i * 1.1;
    s.addShape(pres.shapes.OVAL, { x: 4.6, y: y + 0.12, w: 0.35, h: 0.35, fill: { color: c[1] ? C.accent1 : C.accent4 }, line: { color: C.background1, width: 0 }, objectName: "점 " + (i + 1) });
    T(s, c[0], { x: 5.2, y, w: 4.3, h: 0.6, fontSize: 22, bold: c[1], valign: "middle", objectName: "클로드 코드 설명 " + (i + 1) });
  });

  // ── 10 목표
  s = add("CONTENT", "2단계 나만의 앱", "코딩으로 내 삶을 조금 더 편하게 만들어요",
    "코딩으로 뭘 하냐면, 지금 내 삶을 조금 더 편하게 만드는 거예요. 남이 만든 앱에 나를 맞추는 게 아니라, 내 생활에 딱 맞는 나만의 앱을 만드는 게 포인트예요.");
  card(s, 0.5, 1.35, 4.25, 3.4, { fill: "F3F2F6", line: "F3F2F6", shadow: false, name: "남의 앱 카드" });
  await dot(s, 2.2, 1.65, 0.85, fa.FaMobileScreen, "FFFFFF", HEX.grey, "남의 앱 아이콘");
  T(s, "남이 만든 앱", { x: 0.7, y: 2.75, w: 3.85, h: 0.5, fontSize: 22, bold: true, align: "center", color: C.text2, objectName: "남의 앱" });
  T(s, "내가 앱에 맞춰요", { x: 0.7, y: 3.35, w: 3.85, h: 0.5, fontSize: 18, align: "center", color: C.text2, objectName: "남의 앱 설명" });
  card(s, 5.25, 1.35, 4.25, 3.4, { fill: C.background2, line: C.accent1, lw: 2, name: "나만의 앱 카드" });
  await dot(s, 6.95, 1.65, 0.85, fa.FaMobileScreen, C.accent1, "FFFFFF", "나만의 앱 아이콘");
  T(s, "나만의 맞춤형 앱", { x: 5.45, y: 2.75, w: 3.85, h: 0.5, fontSize: 22, bold: true, align: "center", color: C.accent1, objectName: "나만의 앱" });
  T(s, "앱이 내 생활에 맞춰요", { x: 5.45, y: 3.35, w: 3.85, h: 0.5, fontSize: 18, align: "center", objectName: "나만의 앱 설명" });

  // ── 11 체험단 예시 문제
  s = add("CONTENT", "2단계 나만의 앱", "예를 들어, 체험단은 아침마다 사이트를 하나씩 돌아요",
    "예를 들어 볼게요. 제가 리뷰 체험단이라면 아침에 일어나서 오늘 어떤 체험이 있는지 봐야 해요. 레뷰, 디너의여왕처럼 사이트가 많은데, 하나씩 들어가서 확인하느라 시간이 많이 걸려요.");
  const sites = ["레뷰", "디너의여왕", "다른 체험단 사이트", "또 다른 사이트…"];
  sites.forEach((t, i) => {
    const y = 1.35 + i * 0.9;
    card(s, 0.5, y, 4.4, 0.72, { name: "사이트 카드 " + (i + 1) });
    T(s, (i + 1) + "  " + t, { x: 0.8, y, w: 3.0, h: 0.72, fontSize: 18, bold: i < 2, valign: "middle", color: i < 2 ? C.text1 : C.text2, objectName: "사이트 " + (i + 1) });
    T(s, "들어가서 확인", { x: 3.4, y, w: 1.35, h: 0.72, fontSize: 14, color: C.text2, valign: "middle", objectName: "사이트 확인 " + (i + 1) });
  });
  await dot(s, 6.45, 1.55, 1.5, fa.FaHourglassHalf, C.background2, HEX.orange, "시간 아이콘");
  T(s, "매일 아침\n시간이 많이 걸려요", { x: 5.4, y: 3.25, w: 3.6, h: 1.1, fontSize: 24, bold: true, align: "center", objectName: "시간 설명" });

  // ── 12 말 한마디씩
  s = add("CONTENT", "2단계 나만의 앱", "불편할 때마다 말 한마디로 앱을 고쳐요",
    "그래서 코딩으로 이걸 한 번에 모아 보게 만들어요. 그런데 중복 업체가 너무 많이 뜨면 중복은 빼고 하나만 보여 달라고 해요. 나랑 상관없는 게 많으면 내 관심사 먼저 보여 달라고 하고요, 이미 나를 알고 있으니까요. 너무 난잡하면 카테고리로 나눠 달라고 하면 돼요.");
  T(s, "이럴 때", { x: 0.5, y: 1.2, w: 2.9, h: 0.35, fontSize: 14, bold: true, color: C.text2, objectName: "열 제목 1" });
  T(s, "이렇게 말하면", { x: 3.65, y: 1.2, w: 3.0, h: 0.35, fontSize: 14, bold: true, color: C.text2, objectName: "열 제목 2" });
  T(s, "이렇게 바뀌어요", { x: 6.95, y: 1.2, w: 2.6, h: 0.35, fontSize: 14, bold: true, color: C.text2, objectName: "열 제목 3" });
  const fix = [["하나씩 보기 힘들다", "\"한 번에 모아 줘\"", "한 화면에 전부"], ["중복 업체가 너무 많다", "\"중복은 빼 줘\"", "한 곳씩만 깔끔하게"], ["나랑 상관없는 게 많다", "\"내 관심사 먼저\"", "나에게 맞는 순서로"], ["너무 난잡하다", "\"카테고리로 나눠 줘\"", "한눈에 정리"]];
  fix.forEach((f, i) => {
    const y = 1.6 + i * 0.82;
    T(s, f[0], { x: 0.5, y, w: 3.0, h: 0.62, fontSize: 18, valign: "middle", objectName: "문제 " + (i + 1) });
    bubble(s, 3.55, y, 2.95, 0.62, f[1], C.accent1, C.background1, 18, "말 " + (i + 1));
    arrow(s, 6.6, y + 0.17, 0.3, 0.28, C.accent4, "결과 화살표 " + (i + 1));
    T(s, f[2], { x: 7.0, y, w: 2.55, h: 0.62, fontSize: 18, bold: true, valign: "middle", objectName: "결과 " + (i + 1) });
  });
  T(s, "1단계에서 나를 가르쳐 뒀기 때문에 \"내 관심사\"만 말해도 알아들어요", { x: 0.5, y: 4.95, w: 8.5, h: 0.35, fontSize: 14, color: C.accent2, objectName: "관심사 메모" });

  // ── 13 3년 → 30분
  s = add("CONTENT", "2단계 나만의 앱", "3년 걸리던 개발이 이제 몇 시간이면 돼요",
    "예전에는 이런 프로그램 하나 만드는 데 3년이 걸렸다면, 지금은 짧으면 30분, 길면 3시간이에요. 개발자만 하던 일을 이제 누구나 하는 시대예요.");
  T(s, "예전", { x: 0.5, y: 1.55, w: 3.6, h: 0.45, fontSize: 20, color: C.text2, align: "center", objectName: "예전 이름" });
  T(s, "3년", { x: 0.5, y: 2.05, w: 3.6, h: 1.4, fontSize: 72, bold: true, color: HEX.grey, align: "center", valign: "middle", objectName: "예전 시간" });
  arrow(s, 4.3, 2.45, 1.0, 0.6, C.accent1, "시간 화살표");
  T(s, "지금", { x: 5.5, y: 1.55, w: 4.0, h: 0.45, fontSize: 20, color: C.accent1, bold: true, align: "center", objectName: "지금 이름" });
  T(s, "30분~3시간", { x: 5.3, y: 2.05, w: 4.4, h: 1.4, fontSize: 44, bold: true, color: C.accent1, align: "center", valign: "middle", objectName: "지금 시간" });
  T(s, "개발자만 하던 일을 이제 누구나 해요", { x: 0.5, y: 4.2, w: 9.0, h: 0.5, fontSize: 22, bold: true, align: "center", objectName: "시간 결론" });

  // ── 14 하루 관찰
  s = add("CONTENT", "2단계 나만의 앱", "오늘부터 내 하루를 관찰해 보세요",
    "그러려면 먼저 내 하루를 관찰해 보세요. 어디서 시간이 많이 드는지, 어디가 불편한지요. 그리고 그 불편한 점, 오늘 있었던 일, 오늘의 영감 같은 걸 AI에게 계속 말해 주세요. 그게 또 학습이 돼요.");
  const obs = [[fa.FaClock, "시간이 새는 곳"], [fa.FaFaceFrown, "불편한 점"], [fa.FaLightbulb, "오늘의 일과 영감"]];
  for (let i = 0; i < obs.length; i++) {
    const x = 0.5 + i * 2.4;
    card(s, x, 1.35, 2.2, 2.6, { name: "관찰 카드 " + (i + 1) });
    await dot(s, x + 0.65, 1.65, 0.9, obs[i][0], C.background2, HEX.orange, "관찰 아이콘 " + (i + 1));
    T(s, obs[i][1], { x: x + 0.15, y: 2.8, w: 1.9, h: 0.9, fontSize: 18, bold: true, align: "center", objectName: "관찰 " + (i + 1) });
  }
  arrow(s, 7.75, 2.4, 0.35, 0.45, C.accent1, "AI 화살표");
  pic(s, "s3", 8.85, 1.5, 1.7, "AI 그림");
  T(s, "AI에게\n계속 말해 주기", { x: 8.15, y: 3.3, w: 1.4, h: 0.8, fontSize: 16, bold: true, align: "center", color: C.accent1, objectName: "AI에게 말하기" });
  T(s, "불편한 게 곧 만들 앱이에요", { x: 0.5, y: 4.4, w: 9.0, h: 0.5, fontSize: 22, bold: true, objectName: "관찰 결론" });

  // ── 15 뇌와 손발
  pres.addSection({ title: "3단계 손발 붙이기" });
  s = add("CONTENT", "3단계 손발 붙이기", "클로드는 뇌, 연결 프로그램은 손발이에요",
    "그런데 문제가 하나 있어요. 클로드 코드만으로는 일을 다 할 수 없어요. 클로드는 뇌를 담당해요. 뇌가 아무리 좋아도 손발이 없으면 아무것도 못 하잖아요. 그 손발을 해 주는 프로그램들이 따로 있어요.");
  card(s, 0.5, 1.35, 4.25, 2.9, { line: C.accent2, lw: 2, name: "뇌 카드" });
  await dot(s, 2.15, 1.6, 0.95, fa.FaBrain, C.accent5, HEX.purple, "뇌 아이콘");
  T(s, "뇌 = 클로드", { x: 0.7, y: 2.75, w: 3.85, h: 0.5, fontSize: 24, bold: true, align: "center", color: C.accent2, objectName: "뇌" });
  T(s, "생각하고 판단해요", { x: 0.7, y: 3.35, w: 3.85, h: 0.5, fontSize: 18, align: "center", objectName: "뇌 설명" });
  card(s, 5.25, 1.35, 4.25, 2.9, { line: C.accent1, lw: 2, name: "손발 카드" });
  await dot(s, 6.9, 1.6, 0.95, fa.FaHand, C.background2, HEX.orange, "손발 아이콘");
  T(s, "손발 = 연결 프로그램", { x: 5.45, y: 2.75, w: 3.85, h: 0.5, fontSize: 24, bold: true, align: "center", color: C.accent1, objectName: "손발" });
  T(s, "가져오고, 만들고, 올려요", { x: 5.45, y: 3.35, w: 3.85, h: 0.5, fontSize: 18, align: "center", objectName: "손발 설명" });
  T(s, "뇌가 좋아도 손발이 없으면 아무것도 못 해요", { x: 0.5, y: 4.5, w: 9.0, h: 0.5, fontSize: 22, bold: true, align: "center", objectName: "뇌 손발 결론" });

  // ── 16 손발 목록
  s = add("CONTENT", "3단계 손발 붙이기", "손발 프로그램은 외우지 말고 이해만 해요",
    "손발 프로그램은 이런 것들이 있어요. 지금 다 외우려고 하면 힘드니까, 이런 게 있구나 하고 이해만 하고 넘어가세요. 집에 가서 하나씩 깔아서 써 보면 금방 익숙해져요.");
  const hands = [[fa.FaGoogleDrive, "자료 보관", "구글 드라이브"], [fa.FaPalette, "그림·영상", "힉스필드"], [fa.FaMicrophone, "목소리·음악", "ElevenLabs"], [fa.FaPenRuler, "디자인", "Canva"], [fa.FaMagnifyingGlass, "자료 찾기", "웹 검색·Firecrawl"], [fa.FaChartLine, "분석", "vidIQ"], [fa.FaEnvelope, "메일·일정", "Gmail·캘린더"], [fa.FaNoteSticky, "문서 정리", "Notion"]];
  for (let i = 0; i < hands.length; i++) {
    const col = i % 4, row = Math.floor(i / 4), x = 0.5 + col * 2.3, y = 1.3 + row * 1.75;
    card(s, x, y, 2.1, 1.55, { line: i === 0 ? C.accent1 : C.accent6, lw: i === 0 ? 2 : 1.25, name: "손발 카드 " + (i + 1) });
    await dot(s, x + 0.2, y + 0.18, 0.55, hands[i][0], C.background2, HEX.orange, "손발 아이콘 " + (i + 1));
    T(s, hands[i][1], { x: x + 0.2, y: y + 0.8, w: 1.8, h: 0.35, fontSize: 18, bold: true, objectName: "손발 역할 " + (i + 1) });
    T(s, hands[i][2], { x: x + 0.2, y: y + 1.14, w: 1.8, h: 0.3, fontSize: 14, color: C.text2, objectName: "손발 이름 " + (i + 1) });
  }
  T(s, "오늘은 이해만, 설치는 집에 가서 하나씩", { x: 0.5, y: 4.85, w: 8.5, h: 0.4, fontSize: 18, bold: true, color: C.accent1, objectName: "손발 안내" });

  // ── 17 구글 드라이브 자료
  s = add("CONTENT", "3단계 손발 붙이기", "구글 드라이브는 클로드의 자료 창고예요",
    "대표적으로 구글 드라이브는 자료 담당이에요. 내 사진과 영상을 드라이브에 올려 두면, 클로드가 필요한 이미지를 알아서 찾아서 가져다 써요. 그래서 드라이브에 자료를 모아 두는 걸 기본으로 해요.");
  const flow = [[fa.FaCamera, "내 사진·영상·글", "올려 두기", C.background2, HEX.orange], [fa.FaGoogleDrive, "구글 드라이브", "자료 창고", C.accent1, "FFFFFF"], [fa.FaBrain, "클로드", "알아서 찾아 써요", C.accent5, HEX.purple]];
  for (let i = 0; i < flow.length; i++) {
    const x = 0.5 + i * 3.2;
    card(s, x, 1.45, 2.6, 2.7, { line: i === 1 ? C.accent1 : C.accent6, lw: i === 1 ? 2 : 1.25, name: "흐름 카드 " + (i + 1) });
    await dot(s, x + 0.8, 1.7, 1.0, flow[i][0], flow[i][3], flow[i][4], "흐름 아이콘 " + (i + 1));
    T(s, flow[i][1], { x: x + 0.15, y: 2.9, w: 2.3, h: 0.45, fontSize: 20, bold: true, align: "center", objectName: "흐름 이름 " + (i + 1) });
    T(s, flow[i][2], { x: x + 0.15, y: 3.4, w: 2.3, h: 0.45, fontSize: 18, color: C.text2, align: "center", objectName: "흐름 설명 " + (i + 1) });
    if (i < 2) arrow(s, x + 2.7, 2.6, 0.4, 0.4, C.accent4, "흐름 화살표 " + (i + 1));
  }
  T(s, "자료는 드라이브에 모아 두는 게 기본이에요", { x: 0.5, y: 4.5, w: 9.0, h: 0.5, fontSize: 22, bold: true, align: "center", objectName: "드라이브 결론" });

  // ── 18 AI 비서 소통
  s = add("CONTENT", "3단계 손발 붙이기", "AI 비서끼리는 드라이브로 대화해요",
    "드라이브는 AI끼리의 소통 창구도 돼요. AI 비서 뮤즈나 피클과 연결하면, 뮤즈가 인스타에서 본 좋은 영감이나 재밌는 영상을 드라이브로 클로드에게 전해 줘요. 클로드는 그걸 확인하고 그걸 토대로 영상을 만들어요. 이렇게 서로 주고받으며 일해요.");
  const chat = [["s8", "AI 비서 (뮤즈·피클)", "인스타에서 본 영감·\n재밌는 영상을 전해요", C.accent2], ["s6", "구글 드라이브", "둘의 소통 창구", C.accent1], ["s4", "클로드", "확인하고\n영상으로 만들어요", C.accent1]];
  chat.forEach((c, i) => {
    const x = 0.5 + i * 3.2;
    card(s, x, 1.3, 2.6, 3.4, { line: c[3], lw: 2, name: "소통 카드 " + (i + 1) });
    pic(s, c[0], x + 1.3, 1.45, 1.45, c[1] + " 그림");
    T(s, c[1], { x: x + 0.1, y: 3.0, w: 2.4, h: 0.45, fontSize: 18, bold: true, align: "center", color: c[3], objectName: "소통 이름 " + (i + 1) });
    T(s, c[2], { x: x + 0.15, y: 3.5, w: 2.3, h: 0.9, fontSize: 16, align: "center", objectName: "소통 설명 " + (i + 1) });
    if (i < 2) arrow(s, x + 2.7, 2.75, 0.4, 0.4, C.accent4, "소통 화살표 " + (i + 1));
  });
  T(s, "서로 주고받으며 일해요", { x: 0.5, y: 4.85, w: 9.0, h: 0.4, fontSize: 20, bold: true, align: "center", objectName: "소통 결론" });

  // ── 19 마무리
  pres.addSection({ title: "마무리" });
  s = add("DARK", "마무리", "이제 \"이것도 할 수\n있구나!\" 할 차례예요",
    "오늘 집에 가서 딱 세 가지만 해 보세요. 클로드를 받아서 나를 가르치고, 내 하루에서 불편한 것 하나를 적고, 클로드 코드로 그걸 해결하는 첫 앱을 만들어 보세요. 그러면 그래서 이걸로 뭘 해가 이것도 할 수 있구나로 바뀌어 있을 거예요.");
  s.addText("집에 가서 이 세 가지만 해 보세요", { placeholder: "body" });
  const home = [["1단계", "클로드 받고 나를 가르치기"], ["2단계", "불편한 일 하나 적기"], ["3단계", "클로드 코드로 첫 앱 만들기"]];
  home.forEach((n, i) => {
    const y = 1.05 + i * 1.2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.8, y, w: 3.7, h: 1.0, rectRadius: 0.12, fill: { color: C.background1 }, line: { color: C.background1, width: 0 }, objectName: "숙제 카드 " + (i + 1) });
    T(s, n[0], { x: 6.0, y: y + 0.12, w: 3.3, h: 0.35, fontSize: 16, bold: true, color: i === 2 ? C.accent2 : C.accent1, objectName: "숙제 단계 " + (i + 1) });
    T(s, n[1], { x: 6.0, y: y + 0.48, w: 3.4, h: 0.4, fontSize: 18, bold: true, objectName: "숙제 " + (i + 1) });
  });

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  const md = ["# 그래서 이걸로 뭘 해? → 이것도 할 수 있구나! — 강의 대본", "", titles.length + "장. 장마다 2~4문장, 전부 읽으면 약 15분이에요.", ""];
  titles.forEach((t, i) => md.push(`**${i + 1}. ${t[0]}**`, t[1], ""));
  fs.writeFileSync(__dirname + "/AI_아는만큼_쓰는_강의_대본.md", md.join("\n"));
  console.log("written", titles.length);
})();
