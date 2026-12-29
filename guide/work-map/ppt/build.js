const pptxgen = require("pptxgenjs");
const React = require("react");
const RDS = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa6");
const { applyTheme } = require("/root/.claude/skills/synced/d9ef7ebb-96ce-40b1-b3f7-4f8a80aa1c84_5bd60d34-a3da-4031-add7-162c9c208674/pptx/scripts/apply_theme.js");

const IMG = __dirname + "/img/";
const FONT = "Malgun Gothic";
const HEX = { ink: "2B2A33", muted: "5F5E6B", orange: "F08A24", purple: "7B61FF", red: "E5484D", tint: "FFF3E6", line: "E7E3EE" };
const THEME = {
  name: "AI 비서 작업지도",
  headFontFace: FONT,
  bodyFontFace: FONT,
  colors: {
    dk1: HEX.ink, lt1: "FFFFFF", dk2: HEX.muted, lt2: HEX.tint,
    accent1: HEX.orange, accent2: HEX.purple, accent3: HEX.red,
    accent4: "FFD9B3", accent5: "E9E4FF", accent6: HEX.line,
    hlink: HEX.purple, folHlink: HEX.muted,
  },
};

async function icon(Comp, color) {
  const svg = RDS.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.title = "AI 비서와 콘텐츠 자동화 한눈에 보기";
  pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "DARK",
    background: { color: C.text1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.35, w: 4.9, h: 1.7, fontSize: 36, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.2, w: 4.9, h: 0.9, align: "left", fontSize: 18, color: C.accent4, valign: "top", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 28, bold: true, color: C.text1, valign: "middle", margin: 0 }, text: "" } },
    ],
    slideNumber: { x: 9.1, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.text2, align: "right" },
  });

  const add = (master, section, title) => {
    const s = pres.addSlide({ masterName: master, sectionTitle: section });
    s.addText(title, { placeholder: "title" });
    return s;
  };
  const card = (s, x, y, w, h, opts = {}) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x, y, w, h, rectRadius: 0.12,
      fill: { color: opts.fill || C.background1 },
      line: { color: opts.line || C.accent6, width: opts.lw || 1.25 },
      shadow: opts.shadow === false ? undefined : { type: "outer", color: "000000", opacity: 0.08, blur: 6, offset: 2, angle: 90 },
      objectName: opts.name,
    });
  const T = (s, text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 18, color: C.text1, valign: "top" }, o));
  const pic = (s, file, x, y, h, name) => {
    // keep aspect ratio from file
    const meta = imgSize[file];
    const w = h * meta.w / meta.h;
    s.addImage({ path: IMG + file + ".png", x: x - w / 2, y, w, h, altText: name, objectName: name });
  };
  const imgSize = {};
  for (const f of ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "stop"]) {
    const m = await sharp(IMG + f + ".png").metadata();
    imgSize[f] = { w: m.width, h: m.height };
  }

  // 1. 표지
  pres.addSection({ title: "시작" });
  let s = add("DARK", "시작", "말 한마디로\n콘텐츠가 완성돼요");
  s.addText("AI 비서와 콘텐츠 자동화, 한눈에 보기", { placeholder: "body" });
  s.addShape(pres.shapes.OVAL, { x: 6.05, y: 0.95, w: 3.5, h: 3.5, fill: { color: C.background1 }, line: { color: C.background1, width: 0 }, objectName: "표지 원" });
  pic(s, "s1", 7.0, 1.55, 2.2, "사장님 그림");
  pic(s, "s8", 8.55, 1.55, 2.2, "업로드 비서 그림");
  pic(s, "s3", 7.8, 2.85, 1.5, "제작 AI 그림");
  s.addNotes("오늘은 AI 비서한테 말 한마디만 하면 글과 영상이 만들어지고, 올리기 직전까지 정리되는 흐름을 보여드릴게요. 어려운 설정 이야기는 빼고, 그림 한 장 보듯 따라오시면 돼요.");

  // 2. 목차
  pres.addSection({ title: "목차" });
  s = add("CONTENT", "목차", "오늘은 네 가지만 볼게요");
  const toc = [
    ["01", "누가 일하나요", "세 명의 역할"],
    ["02", "한 편이 만들어지는 길", "8단계"],
    ["03", "이렇게 말하면 돼요", "다섯 마디"],
    ["04", "도구와 원칙", "도구·규칙·안전"],
  ];
  toc.forEach((t, i) => {
    const x = 0.5 + i * 2.3;
    card(s, x, 1.45, 2.1, 3.2, { name: "목차 카드 " + t[0] });
    T(s, t[0], { x: x + 0.25, y: 1.7, w: 1.6, h: 0.7, fontSize: 36, bold: true, color: i === 3 ? C.accent2 : C.accent1, objectName: "목차 번호 " + t[0] });
    T(s, t[1], { x: x + 0.25, y: 2.6, w: 1.65, h: 1.2, fontSize: 20, bold: true, objectName: "목차 제목 " + t[0] });
    T(s, t[2], { x: x + 0.25, y: 3.9, w: 1.65, h: 0.5, fontSize: 16, color: C.text2, objectName: "목차 설명 " + t[0] });
  });
  s.addNotes("순서는 네 가지예요. 누가 일하는지, 한 편이 어떤 길을 거쳐 만들어지는지, 어떻게 말하면 되는지, 마지막으로 어떤 도구를 쓰고 무엇을 꼭 지키는지 볼게요.");

  // 3. 등장인물
  pres.addSection({ title: "누가 일하나요" });
  s = add("CONTENT", "누가 일하나요", "일은 세 명이 나눠서 해요");
  const cast = [
    ["s1", "나 (사장님)", "무엇을 만들지 고르고\n결과를 승인해요", C.text1],
    ["s3", "제작 AI", "수집부터 검사까지\n끝까지 맡아요", C.accent1],
    ["s8", "업로드 비서", "넘겨받은 묶음을\n정해진 시간에 올려요", C.accent2],
  ];
  cast.forEach((c, i) => {
    const x = 0.5 + i * 3.08;
    card(s, x, 1.35, 2.84, 3.75, { line: c[3], lw: 2, name: "인물 카드 " + c[1] });
    pic(s, c[0], x + 1.42, 1.55, 1.55, c[1] + " 그림");
    T(s, c[1], { x: x + 0.25, y: 3.25, w: 2.34, h: 0.5, fontSize: 22, bold: true, align: "center", objectName: "인물 이름 " + c[1] });
    T(s, c[2], { x: x + 0.2, y: 3.85, w: 2.44, h: 1.0, fontSize: 16, color: C.text2, align: "center", objectName: "인물 설명 " + c[1] });
  });
  s.addNotes("등장인물은 세 명이에요. 나는 무엇을 만들지 고르고 결과를 승인만 해요. 제작 AI가 자료 모으기부터 검사까지 맡고, 업로드 비서가 넘겨받은 묶음을 정해진 시간에 올려요.");

  // 4. 8단계 한눈에
  pres.addSection({ title: "8단계" });
  s = add("CONTENT", "8단계", "한 편은 8단계를 거쳐 완성돼요");
  const steps = [
    ["s1", "주문"], ["s2", "레시피 확인"], ["s3", "자료 모으기"], ["s4", "제작"],
    ["s5", "검사"], ["s6", "보관·기록"], ["s7", "인수인계"], ["s8", "업로드"],
  ];
  steps.forEach((st, i) => {
    const col = i % 4, row = Math.floor(i / 4);
    const x = 0.5 + col * 2.3, y = 1.3 + row * 2.0;
    const color = i === 6 ? C.accent2 : i === 7 ? C.accent3 : C.accent1;
    card(s, x, y, 2.1, 1.8, { line: i >= 6 ? color : C.accent6, lw: i >= 6 ? 2 : 1.25, name: "단계 카드 " + (i + 1) });
    pic(s, st[0], x + 1.05, y + 0.15, 1.05, st[1] + " 그림");
    s.addShape(pres.shapes.OVAL, { x: x + 0.12, y: y + 0.12, w: 0.42, h: 0.42, fill: { color }, line: { color, width: 0 }, objectName: "단계 번호 원 " + (i + 1) });
    T(s, String(i + 1), { x: x + 0.12, y: y + 0.12, w: 0.42, h: 0.42, fontSize: 16, bold: true, color: C.background1, align: "center", valign: "middle", objectName: "단계 번호 " + (i + 1) });
    T(s, st[1], { x: x + 0.1, y: y + 1.27, w: 1.9, h: 0.4, fontSize: 18, bold: true, align: "center", objectName: "단계 이름 " + (i + 1) });
  });
  s.addNotes("한 편이 만들어지는 길은 여덟 단계예요. 주문부터 보관·기록까지 여섯 단계는 제작 AI가 하고, 일곱 번째 인수인계에서 업로드 비서에게 넘어가요. 마지막 업로드는 사람이 정한 대로 해요.");

  // 5~8. 단계 두 개씩
  const pairs = [
    ["주문 한 줄이면 AI가 매뉴얼부터 펼쳐요", [
      [1, "s1", "주문", ["\"블로그 2편, 영상 1편 만들어줘\"", "대시보드에서 골라 보내도 돼요"]],
      [2, "s2", "레시피 확인", ["작업별 매뉴얼(스킬)을 먼저 읽어요", "주제 목록에서 하나씩 꺼내요"]],
    ], "시작은 주문 한 줄이에요. 블로그 두 편, 영상 한 편 만들어 줘, 이렇게만 말하면 돼요. 그러면 AI가 작업별 매뉴얼을 먼저 읽고, 미리 쌓아 둔 주제 목록에서 주제를 꺼내요."],
    ["내 자료가 먼저, 큰 작업은 시안이 먼저예요", [
      [3, "s3", "자료 모으기", ["내 자료 → 무료 사진 → AI 순서", "부족하면 AI가 직접 찾아요"]],
      [4, "s4", "제작", ["그림·영상·목소리·편집까지", "큰 작업은 저화질 시안부터 보여 줘요"]],
    ], "자료는 내 사진과 내 글이 먼저예요. 그다음이 무료 사진, 마지막이 AI가 만든 그림이에요. 영상처럼 큰 작업은 저화질 시안부터 보여 주니까, 방향이 틀리면 거기서 바로 고치면 돼요."],
    ["검사와 기록은 AI가 알아서 챙겨요", [
      [5, "s5", "검사", ["금지어·글자 수·사진 반복", "한 번에 자동으로 확인해요"]],
      [6, "s6", "보관·기록", ["원본은 클라우드에 보관해요", "진행 상황은 대시보드에 남겨요"]],
    ], "다 만들면 AI가 스스로 검사해요. 금지어, 글자 수, 같은 사진 반복을 한 번에 확인해요. 원본은 클라우드에 두고, 진행 상황은 대시보드에 남기니까 나는 화면 하나만 보면 돼요."],
    ["올리는 순간만은 사람이 정해요", [
      [7, "s7", "인수인계", ["썸네일·캡션·태그·올릴 시간·AI 표기", "한 묶음으로 넘겨요"]],
      [8, "s8", "업로드", ["업로드 비서가 정해진 시간에 올려요", "AI는 \"올려\" 할 때만 직접 올려요"]],
    ], "올리기 직전에는 썸네일, 캡션, 태그, 올릴 시간, AI 표기를 한 묶음으로 만들어 업로드 비서에게 넘겨요. AI는 내가 올려라고 말할 때만 직접 올려요. 마지막 버튼은 늘 사람 손에 있어요."],
  ];
  pairs.forEach((p) => {
    s = add("CONTENT", "8단계", p[0]);
    p[1].forEach((st, j) => {
      const x = 0.5 + j * 4.6;
      const n = st[0];
      const color = n === 7 ? C.accent2 : n === 8 ? C.accent3 : C.accent1;
      card(s, x, 1.3, 4.4, 3.85, { line: n >= 7 ? color : C.accent6, lw: n >= 7 ? 2 : 1.25, name: "단계 상세 카드 " + n });
      pic(s, st[1], x + 1.1, 1.55, 1.6, st[2] + " 그림");
      s.addShape(pres.shapes.OVAL, { x: x + 2.2, y: 1.75, w: 0.55, h: 0.55, fill: { color }, line: { color, width: 0 }, objectName: "단계 번호 원 " + n });
      T(s, String(n), { x: x + 2.2, y: 1.75, w: 0.55, h: 0.55, fontSize: 20, bold: true, color: C.background1, align: "center", valign: "middle", objectName: "단계 번호 " + n });
      T(s, st[2], { x: x + 2.2, y: 2.45, w: 2.0, h: 0.55, fontSize: 24, bold: true, objectName: "단계 이름 " + n });
      T(s, st[3].map((b, k) => ({ text: b, options: { bullet: true, breakLine: k < st[3].length - 1, paraSpaceAfter: 8 } })),
        { x: x + 0.35, y: 3.45, w: 3.8, h: 1.5, fontSize: 18, objectName: "단계 설명 " + n });
    });
    s.addNotes(p[2]);
  });

  // 9. 다섯 마디
  pres.addSection({ title: "이렇게 말하면 돼요" });
  s = add("CONTENT", "이렇게 말하면 돼요", "이 다섯 마디면 충분해요");
  const words = [
    ["만들어줘", "주제 목록에서 골라 제작을 시작해요"],
    ["시안 보여줘", "저화질 미리보기로 방향부터 확인해요"],
    ["주제 채워줘", "다음 주제를 미리 쌓아 둬요"],
    ["인수인계해", "업로드 비서용 묶음을 만들어요"],
    ["올려", "이 말이 있을 때만 직접 게시해요"],
  ];
  words.forEach((w, i) => {
    const y = 1.3 + i * 0.78;
    const color = i === 4 ? C.accent3 : i === 3 ? C.accent2 : C.accent1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y, w: 2.3, h: 0.62, rectRadius: 0.31, fill: { color }, line: { color, width: 0 }, objectName: "말 버튼 " + (i + 1) });
    T(s, "\"" + w[0] + "\"", { x: 0.5, y, w: 2.3, h: 0.62, fontSize: 20, bold: true, color: C.background1, align: "center", valign: "middle", objectName: "말 " + (i + 1) });
    T(s, w[1], { x: 3.05, y, w: 4.4, h: 0.62, fontSize: 18, valign: "middle", objectName: "말 뜻 " + (i + 1) });
  });
  pic(s, "s1", 8.45, 1.7, 2.9, "말하는 사장님 그림");
  s.addNotes("명령어를 외울 필요 없어요. 만들어줘, 시안 보여줘, 주제 채워줘, 인수인계해, 올려. 이 다섯 마디면 돼요. 특히 올려는 실제로 게시하는 말이라, 이 말이 없으면 AI는 절대 올리지 않아요.");

  // 10. 도구
  pres.addSection({ title: "도구와 지킬 것" });
  s = add("CONTENT", "도구와 지킬 것", "도구는 역할마다 하나씩만 정하면 돼요");
  const tools = [
    [fa.FaPalette, "이미지·영상 AI", "그림·영상·시안"],
    [fa.FaMicrophone, "음성 AI", "내레이션·음악"],
    [fa.FaScissors, "편집 도구", "자르기·자막·엔딩"],
    [fa.FaChartLine, "분석 도구", "올릴 시간 정하기"],
    [fa.FaCloud, "클라우드 저장소", "원본·캡션 보관"],
    [fa.FaTableColumns, "대시보드", "주문판·진행 현황"],
    [fa.FaBook, "스킬 저장소", "작업별 매뉴얼"],
    [fa.FaBrain, "메모리", "내 지시와 규칙 기억"],
  ];
  for (let i = 0; i < tools.length; i++) {
    const t = tools[i];
    const col = i % 4, row = Math.floor(i / 4);
    const x = 0.5 + col * 2.3, y = 1.3 + row * 1.95;
    card(s, x, y, 2.1, 1.8, { name: "도구 카드 " + t[1] });
    s.addShape(pres.shapes.OVAL, { x: x + 0.2, y: y + 0.15, w: 0.6, h: 0.6, fill: { color: C.background2 }, line: { color: C.background2, width: 0 }, objectName: "도구 아이콘 원 " + t[1] });
    s.addImage({ data: await icon(t[0], HEX.orange), x: x + 0.33, y: y + 0.28, w: 0.34, h: 0.34, altText: t[1] + " 아이콘", objectName: "도구 아이콘 " + t[1] });
    T(s, t[1], { x: x + 0.2, y: y + 0.85, w: 1.8, h: 0.38, fontSize: 18, bold: true, objectName: "도구 이름 " + t[1] });
    T(s, t[2], { x: x + 0.2, y: y + 1.22, w: 1.8, h: 0.52, fontSize: 16, color: C.text2, objectName: "도구 설명 " + t[1] });
  }
  s.addNotes("도구는 많을 필요 없어요. 그림과 영상, 목소리, 편집, 분석, 보관, 대시보드, 매뉴얼, 기억. 이렇게 역할마다 하나씩만 정하면 돼요. 예를 들면 그림은 힉스필드, 목소리는 일레븐랩스, 보관은 구글 드라이브처럼요.");

  // 11. 스킬
  s = add("CONTENT", "도구와 지킬 것", "처음엔 누구나 쓰기 좋은 스킬부터 써요");
  const skills = [
    [fa.FaFileLines, "문서 만들기", "PDF·워드·엑셀·PPT"],
    [fa.FaPenRuler, "디자인", "썸네일·인스타 게시물"],
    [fa.FaFilm, "영상", "모션 영상·유튜브 자막 뽑기"],
    [fa.FaMagnifyingGlass, "조사", "깊게 조사·웹 페이지 읽기"],
    [fa.FaBullhorn, "마케팅·SNS", "첫 문장·캡션·콘텐츠 달력"],
    [fa.FaToolbox, "일 잘하는 법", "아이디어 정리·내 스킬 만들기"],
  ];
  for (let i = 0; i < skills.length; i++) {
    const t = skills[i];
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.5 + col * 3.08, y = 1.3 + row * 1.95;
    card(s, x, y, 2.84, 1.8, { name: "스킬 카드 " + t[1] });
    s.addShape(pres.shapes.OVAL, { x: x + 0.22, y: y + 0.25, w: 0.6, h: 0.6, fill: { color: C.accent5 }, line: { color: C.accent5, width: 0 }, objectName: "스킬 아이콘 원 " + t[1] });
    s.addImage({ data: await icon(t[0], HEX.purple), x: x + 0.35, y: y + 0.38, w: 0.34, h: 0.34, altText: t[1] + " 아이콘", objectName: "스킬 아이콘 " + t[1] });
    T(s, t[1], { x: x + 0.98, y: y + 0.3, w: 1.75, h: 0.5, fontSize: 20, bold: true, valign: "middle", objectName: "스킬 이름 " + t[1] });
    T(s, t[2], { x: x + 0.22, y: y + 1.05, w: 2.45, h: 0.55, fontSize: 16, color: C.text2, objectName: "스킬 설명 " + t[1] });
  }
  s.addNotes("스킬은 AI에게 주는 작업 매뉴얼이에요. 처음부터 만들 필요 없이, 누구나 쓰기 좋은 스킬부터 깔면 돼요. 문서, 디자인, 영상, 조사, 마케팅, 그리고 일 잘하는 법까지 여섯 가지면 시작하기 충분해요.");

  // 12. 규칙 계단
  s = add("CONTENT", "도구와 지킬 것", "규칙이 부딪히면 높은 계단을 따라요");
  const stairs = ["지금\n내 말", "주문할 때\n추가사항", "작업별\n메모", "공통\n규칙", "최근\n지시", "매뉴얼"];
  const fills = [C.accent3, "F2683A", C.accent1, "F5A85A", "F8C48E", "FBDDBE"];
  stairs.forEach((t, i) => {
    const h = 3.0 - i * 0.42, x = 0.5 + i * 1.5, y = 4.45 - h;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 1.38, h, rectRadius: 0.1, fill: { color: fills[i] }, line: { color: fills[i], width: 0 }, objectName: "계단 " + (i + 1) });
    T(s, (i + 1) + "\n" + t, { x, y: y + 0.15, w: 1.38, h: 1.2, fontSize: 16, bold: true, align: "center", color: i < 4 ? C.background1 : C.text1, objectName: "계단 글자 " + (i + 1) });
  });
  T(s, "부딪혀도 멈추지 않고 높은 쪽을 따른 뒤, 보고에 한 줄로 알려요", { x: 0.5, y: 4.65, w: 9.0, h: 0.45, fontSize: 18, color: C.text2, objectName: "계단 설명" });
  s.addNotes("지시가 서로 부딪힐 때가 있어요. 그럴 땐 계단 높은 쪽을 따라요. 지금 내가 한 말이 제일 높고, 매뉴얼이 제일 낮아요. AI는 멈추고 묻는 대신 높은 쪽대로 처리하고, 보고에 한 줄로 알려 줘요.");

  // 13. 안전 원칙
  s = add("CONTENT", "도구와 지킬 것", "다섯 가지 안전 원칙은 꼭 지켜요");
  const safe = [
    [fa.FaBan, "허락 없이 게시하지 않기"],
    [fa.FaTag, "AI로 만든 실사 콘텐츠는 AI 표기하기"],
    [fa.FaMagnifyingGlass, "확인 안 된 사실은 지어내지 않기"],
    [fa.FaFaceSmile, "사진 속 얼굴은 가리기"],
    [fa.FaCoins, "시안은 저화질로, 비용 아끼기"],
  ];
  card(s, 0.5, 1.3, 2.9, 3.85, { fill: C.background2, line: C.background2, name: "안전 그림 카드", shadow: false });
  pic(s, "stop", 1.95, 1.75, 2.9, "멈춤 표지판을 든 AI 그림");
  for (let i = 0; i < safe.length; i++) {
    const y = 1.35 + i * 0.77;
    s.addShape(pres.shapes.OVAL, { x: 3.75, y, w: 0.6, h: 0.6, fill: { color: i === 0 ? "FDE2E3" : C.background2 }, line: { color: C.background1, width: 0 }, objectName: "안전 아이콘 원 " + (i + 1) });
    s.addImage({ data: await icon(safe[i][0], i === 0 ? HEX.red : HEX.orange), x: 3.88, y: y + 0.13, w: 0.34, h: 0.34, altText: "안전 원칙 아이콘", objectName: "안전 아이콘 " + (i + 1) });
    T(s, safe[i][1], { x: 4.6, y, w: 4.9, h: 0.6, fontSize: 18, valign: "middle", bold: i === 0, objectName: "안전 원칙 " + (i + 1) });
  }
  s.addNotes("마지막으로 안전 원칙 다섯 가지예요. 허락 없이 게시하지 않기, AI로 만든 실사 콘텐츠는 AI 표기하기, 확인 안 된 사실은 지어내지 않기, 사진 속 얼굴은 가리기, 시안은 저화질로 비용 아끼기. 이것만 지키면 안심하고 맡길 수 있어요.");

  // 14. 마무리
  pres.addSection({ title: "마무리" });
  s = add("DARK", "마무리", "오늘은 주문 한 줄부터\n시작해요");
  s.addText("맡길 일은 AI에게, 승인은 나에게", { placeholder: "body" });
  const next = [["오늘", "쉬운 주문 하나 보내기"], ["이번 주", "반복 일을 매뉴얼로 남기기"], ["이번 달", "올리기 직전까지 맡기기"]];
  next.forEach((n, i) => {
    const y = 1.05 + i * 1.2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.8, y, w: 3.7, h: 1.0, rectRadius: 0.12, fill: { color: C.background1 }, line: { color: C.background1, width: 0 }, objectName: "다음 단계 카드 " + (i + 1) });
    T(s, n[0], { x: 6.0, y: y + 0.12, w: 3.3, h: 0.35, fontSize: 16, bold: true, color: i === 2 ? C.accent2 : C.accent1, objectName: "다음 단계 때 " + (i + 1) });
    T(s, n[1], { x: 6.0, y: y + 0.48, w: 3.4, h: 0.4, fontSize: 18, bold: true, objectName: "다음 단계 할 일 " + (i + 1) });
  });
  s.addNotes("오늘 집에 가서 하실 건 하나예요. 쉬운 주문 한 줄 보내 보기. 이번 주에는 자주 하는 일을 매뉴얼로 남기고, 이번 달에는 올리기 직전까지 통째로 맡겨 보세요. 고르고 승인하는 일만 내 손에 남기면 돼요.");

  await pres.writeFile({ fileName: __dirname + "/AI비서_콘텐츠자동화_한눈에.pptx" });
  await applyTheme(__dirname + "/AI비서_콘텐츠자동화_한눈에.pptx", THEME);
  console.log("written");
})();
