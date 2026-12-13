// Build the CFO steering committee kickoff deck.
// Usage: node scripts/build_deck.js   (from the repo root)
// Optional: set PPTX_SKILL to the pptx skill directory to apply theme colors.
const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");

const OUT = path.join(__dirname, "..", "01-strategy", "cfo-steering-committee-deck.pptx");

const THEME = {
  name: "Northwind Finance AI",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2A41", lt1: "FFFFFF", dk2: "3C4A5E", lt2: "EEF2F5",
    accent1: "0F8B7C", accent2: "1B2A41", accent3: "C8A24A", accent4: "7A8899",
    accent5: "B5473A", accent6: "5C9E6E", hlink: "0F8B7C", folHlink: "3C4A5E",
  },
};
const HEX = THEME.colors;

async function icon(Comp, color) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  const png = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
  return "image/png;base64," + png.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
  pres.title = "AI in Finance and Accounting: Steering Committee Kickoff";
  pres.author = "Director, Finance Transformation";
  pres.company = "Northwind Cloud, Inc. (fictional example)";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  const FOOT = "Northwind Cloud, Inc. (fictional example) | AI in Finance Steering Committee | February 2027";

  pres.defineSlideMaster({
    title: "DARK",
    background: { color: C.text1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.3, w: 11.7, h: 1.6, fontSize: 44, bold: true, color: C.background1, valign: "bottom", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 4.1, w: 11.7, h: 1.2, fontSize: 20, color: C.accent1, valign: "top", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: C.background1 },
    margin: [0.5, 0.6, 0.6, 0.6],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 12.1, h: 0.9, fontSize: 32, bold: true, color: C.text1, valign: "middle", margin: 0 }, text: "" } },
      { text: { text: FOOT, options: { x: 0.6, y: 7.0, w: 10, h: 0.3, fontSize: 10, color: C.accent4, margin: 0 } } },
    ],
    slideNumber: { x: 12.2, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: C.accent4, align: "right" },
  });

  const ic = {
    target: await icon(fa.FaBullseye, HEX.accent1),
    layers: await icon(fa.FaLayerGroup, HEX.accent1),
    flask: await icon(fa.FaFlask, HEX.accent1),
    user: await icon(fa.FaUserCheck, HEX.accent1),
    shield: await icon(fa.FaShieldAlt, HEX.lt1),
  };

  const body = (slide, text, opts) => slide.addText(text, { isTextBox: true, fontSize: 15, color: C.text2, margin: 0, valign: "top", ...opts });

  // 1. Title
  pres.addSection({ title: "Decision" });
  let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Decision" });
  s.addText("AI in Finance and Accounting", { placeholder: "title" });
  s.addText("Steering Committee kickoff  |  Northwind Cloud, Inc. (fictional example)  |  February 2027", { placeholder: "body" });
  s.addNotes("Purpose: approve the program charter, release tranche 1 funding, and name delegates. 30 minutes.");

  // 2. The decision we need today
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Decision" });
  s.addText("Three decisions today start a 12-month program", { placeholder: "title" });
  const asks = [
    ["1", "Approve the governance charter", "Decision rights, risk tiers, minimum control standards. Signed by CFO, CAO, CIO and CISO."],
    ["2", "Release tranche 1: $0.65M", "Months 1 to 3: diagnostic, core team, first pilots. Tranches 2 and 3 are released at Gates 1 and 2."],
    ["3", "Name Council delegates by Day 30", "Controller, Internal Audit adviser and IT architect join the AI Finance Council."],
  ];
  asks.forEach(([n, h, t], i) => {
    const x = 0.6 + i * 4.1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 3.8, h: 4.6, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.12, objectName: `ask-card-${n}` });
    s.addText(n, { isTextBox: true, x: x + 0.35, y: 1.85, w: 1.2, h: 1.1, fontSize: 60, bold: true, color: C.accent1, fontFace: THEME.headFontFace, margin: 0 });
    s.addText(h, { isTextBox: true, x: x + 0.35, y: 3.05, w: 3.1, h: 0.9, fontSize: 20, bold: true, color: C.text1, margin: 0, valign: "top" });
    body(s, t, { x: x + 0.35, y: 4.0, w: 3.1, h: 2.0 });
  });
  s.addNotes("Tranche 1 figure is illustrative, from the business case model: one quarter of Year 1 team, platform, services and training costs plus contingency.");

  // 3. Why now
  pres.addSection({ title: "Context" });
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Context" });
  s.addText("Most finance teams adopt AI; few get real value from it", { placeholder: "title" });
  const stats = [
    ["7%", "of finance organizations report high impact from AI, though 84% have it in place or planned", "Gartner, June 2026"],
    ["20%", "of finance AI investment leans to decision quality, the outcome boards value most; 45% leans to productivity", "Gartner, July 2026"],
    ["Dec 2026", "SEC Chief Accountant sets out expectations for AI in ICFR: a human must stand behind the numbers", "SEC OCA statement, Dec 3, 2026"],
  ];
  stats.forEach(([big, txt, src], i) => {
    const x = 0.6 + i * 4.1;
    s.addText(big, { isTextBox: true, x, y: 1.7, w: 3.8, h: 1.3, fontSize: 60, bold: true, color: C.accent1, fontFace: THEME.headFontFace, margin: 0 });
    body(s, txt, { x, y: 3.1, w: 3.6, h: 1.6, fontSize: 16, color: C.text1 });
    s.addText(src, { isTextBox: true, x, y: 4.8, w: 3.6, h: 0.4, fontSize: 11, italic: true, color: C.accent4, margin: 0 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 5.55, w: 12.1, h: 1.0, fill: { color: C.text1 }, line: { color: C.text1 }, rectRadius: 0.1, objectName: "so-what" });
  s.addText("Our program is built to be in the 7%: measured value, proven before reliance, and controls the auditor accepts.", { isTextBox: true, x: 0.9, y: 5.55, w: 11.5, h: 1.0, fontSize: 18, bold: true, color: C.background1, valign: "middle", margin: 0 });

  // 4. Approach
  pres.addSection({ title: "Approach" });
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Approach" });
  s.addText("Four principles shape every decision in the program", { placeholder: "title" });
  const pr = [
    [ic.target, "Start with the close", "High-volume, rules-based work where a reviewer already exists. FP&A follows once data and controls are proven."],
    [ic.layers, "Embed, extend, then build", "Switch on AI already licensed in NetSuite, BlackLine and Adaptive first; custom agents last."],
    [ic.flask, "Prove before relying", "Every use case runs alongside the manual process and must meet agreed thresholds first."],
    [ic.user, "A human in the lead", "A named reviewer approves every output. No agent posts, pays or approves in Year 1."],
  ];
  pr.forEach(([img, h, t], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.6 + col * 6.15, y = 1.6 + row * 2.6;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 5.95, h: 2.3, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.12, objectName: `principle-${i + 1}` });
    s.addShape(pres.shapes.OVAL, { x: x + 0.35, y: y + 0.4, w: 0.9, h: 0.9, fill: { color: C.background1 }, line: { color: C.background1 } });
    s.addImage({ data: img, x: x + 0.57, y: y + 0.62, w: 0.46, h: 0.46, altText: h });
    s.addText(h, { isTextBox: true, x: x + 1.5, y: y + 0.35, w: 4.2, h: 0.5, fontSize: 20, bold: true, color: C.text1, margin: 0 });
    body(s, t, { x: x + 1.5, y: y + 0.9, w: 4.2, h: 1.3 });
  });

  // 5. Wave 1 portfolio
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Approach" });
  s.addText("Wave 1 targets five controllership use cases", { placeholder: "title" });
  const hdr = (t) => ({ text: t, options: { bold: true, color: HEX.lt1, fill: { color: HEX.dk1 }, fontSize: 14 } });
  const rows = [
    [hdr("Use case"), hdr("Tier"), hdr("Why first"), hdr("Primary KPI")],
    ["Reconciliations and transaction matching", "1", "High volume; vendor AI mature; preparer still certifies", "Share auto-matched; hours per reconciliation"],
    ["Flux and variance commentary drafts", "2", "Pain in every team; owner reviews each draft", "Hours per flux cycle; edit rate"],
    ["Journal entry anomaly review", "1", "Adds coverage to 100% of entries; auditor-friendly", "Coverage; exceptions found"],
    ["AP invoice capture and coding", "1", "Fastest-payback category in Gartner data", "Touchless invoice rate"],
    ["Finance knowledge assistant", "3", "Outside ICFR; builds AI literacy fast", "Weekly active users"],
  ].map((r, i) => i === 0 ? r : r.map((c) => ({ text: c, options: { fontSize: 14, color: HEX.dk1, fill: { color: i % 2 === 0 ? HEX.lt2 : HEX.lt1 } } })));
  s.addTable(rows, { x: 0.6, y: 1.55, w: 12.1, colW: [3.4, 0.8, 4.4, 3.5], border: { type: "solid", pt: 0.5, color: "C9D1DA" }, valign: "middle", margin: 0.08, rowH: 0.7 });
  body(s, "Wave 2 (months 7 to 12): BvA commentary, shadow forecast, accrual estimates, 13-week cash forecast. Deferred beyond Year 1: autonomous posting, revenue recognition judgments, tax provision, external reporting.", { x: 0.6, y: 6.05, w: 12.1, h: 0.8, fontSize: 14 });

  // 6. Roadmap
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Approach" });
  s.addText("Value is proven on the close before planning scales", { placeholder: "title" });
  const phases = [
    ["Diagnose and prove", "Months 1 to 3", ["30-day diagnostic and baseline", "Charter and AI policy", "Recs and flux shadow runs", "JE anomaly review on"]],
    ["Wave 1 live", "Months 4 to 6", ["Recs, flux, JE in production", "AP capture pilot", "Vendor bake-offs", "Auditor walkthrough"]],
    ["Scale and extend", "Months 7 to 9", ["Roll out to all entities", "BvA commentary pilot", "Shadow forecast", "Audit committee briefing"]],
    ["Industrialize", "Months 10 to 12", ["Move to sampling where earned", "BvA pack live; cash pilot", "Drift monitoring", "Year 2 roadmap"]],
  ];
  const pw = 2.85, gap = 0.233;
  phases.forEach(([name, months, items], i) => {
    const x = 0.6 + i * (pw + gap);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.55, w: pw, h: 0.95, fill: { color: i === 0 ? C.accent1 : C.text1 }, line: { color: i === 0 ? C.accent1 : C.text1 }, rectRadius: 0.1, objectName: `phase-${i + 1}` });
    s.addText([{ text: name, options: { bold: true, fontSize: 17, breakLine: true } }, { text: months, options: { fontSize: 13 } }], { isTextBox: true, x: x + 0.2, y: 1.55, w: pw - 0.4, h: 0.95, color: C.background1, valign: "middle", margin: 0 });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 2.7, w: pw, h: 2.75, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.1, objectName: `phase-${i + 1}-work` });
    s.addText(items.map((t, k) => ({ text: t, options: { bullet: true, breakLine: k < items.length - 1 } })), { isTextBox: true, x: x + 0.15, y: 2.85, w: pw - 0.3, h: 2.5, fontSize: 14, color: C.text1, valign: "top", paraSpaceAfter: 6, margin: 0 });
  });
  const gates = [["Gate 1 · Day 90", "Shadow runs match; tranche 2"], ["Gate 2 · Month 6", "Wave 1 thresholds met; tranche 3"], ["Gate 3 · Month 9", "Wave 2 go/no-go"]];
  gates.forEach(([g, t], i) => {
    const cx = 0.6 + (i + 1) * (pw + gap) - gap / 2;
    s.addShape(pres.shapes.DIAMOND, { x: cx - 0.17, y: 5.65, w: 0.34, h: 0.34, fill: { color: C.accent3 }, line: { color: C.accent3 }, objectName: `gate-${i + 1}` });
    s.addText([{ text: g, options: { bold: true, breakLine: true } }, { text: t, options: {} }], { isTextBox: true, x: cx - 1.4, y: 6.05, w: 2.8, h: 0.8, fontSize: 12, color: C.text1, align: "center", margin: 0 });
  });

  // 7. Value case
  pres.addSection({ title: "Value" });
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Value" });
  s.addText("The program pays back in Year 2", { placeholder: "title" });
  s.addChart(pres.charts.BAR, [
    { name: "Value of capacity released", labels: ["Year 1", "Year 2", "Year 3"], values: [1.32, 3.95, 4.08] },
    { name: "Program cost", labels: ["Year 1", "Year 2", "Year 3"], values: [3.16, 1.76, 1.48] },
  ], {
    x: 0.6, y: 1.5, w: 7.6, h: 5.2, barDir: "col", barGrouping: "clustered",
    chartColors: [HEX.accent1, HEX.accent4], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: '"$"0.0"M"',
    dataLabelFontSize: 12, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: HEX.dk2, valAxisLabelColor: HEX.dk2, catAxisLabelFontSize: 13, valAxisLabelFontSize: 11,
    catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt",
    valAxisLabelFormatCode: '"$"0"M"', valGridLine: { color: "DDE3E8", size: 0.5 }, catGridLine: { style: "none" },
    showLegend: true, legendPos: "t", legendFontSize: 12, legendFontFace: "+mn-lt", legendColor: HEX.dk2,
    showTitle: true, title: "Value vs. cost ($M)", titleFontSize: 14, titleColor: HEX.dk1, titleFontFace: "+mn-lt",
  });
  const vstats = [["$2.9M", "three-year net value"], ["18%", "of finance capacity released at steady state (about 25 FTE)"], ["$0", "headcount reduction assumed: hours are redeployed"]];
  vstats.forEach(([b, t], i) => {
    const y = 1.6 + i * 1.7;
    s.addText(b, { isTextBox: true, x: 8.7, y, w: 4.0, h: 0.8, fontSize: 40, bold: true, color: C.accent1, fontFace: THEME.headFontFace, margin: 0 });
    body(s, t, { x: 8.7, y: y + 0.8, w: 4.0, h: 0.75, fontSize: 15 });
  });
  s.addText("Illustrative figures from the business case model (01-strategy/business-case-model.xlsx). Value is capacity at loaded cost, not cash.", { isTextBox: true, x: 8.7, y: 6.35, w: 4.0, h: 0.55, fontSize: 10, italic: true, color: C.accent4, margin: 0 });

  // 8. Governance
  pres.addSection({ title: "Governance" });
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Governance" });
  s.addText("Three bodies govern the program", { placeholder: "title" });
  const gov = [
    ["Steering Committee", "Monthly · Chair: CFO", "Strategy, funding tranches, gate go/no-go, Tier 1 approvals, risk acceptance", C.text1, C.background1],
    ["AI Finance Council", "Every two weeks · Chair: Director, Finance Transformation", "Tier 2 and 3 approvals, evaluation sign-off, AI inventory, standards", C.accent1, C.background1],
    ["Use-case pods", "Weekly · Lead: business owner", "Design, build and test within approved scope and budget", C.background2, C.text1],
  ];
  gov.forEach(([n, cad, dr, fill, txt], i) => {
    const y = 1.55 + i * 1.6, x = 0.6 + i * 0.6, w = 7.6 - i * 0.6;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 1.35, fill: { color: fill }, line: { color: fill }, rectRadius: 0.1, objectName: `gov-${i + 1}` });
    s.addText([{ text: n, options: { bold: true, fontSize: 19, breakLine: true } }, { text: cad, options: { fontSize: 13 } }], { isTextBox: true, x: x + 0.3, y: y + 0.15, w: w - 0.6, h: 1.05, color: txt, valign: "middle", margin: 0 });
    body(s, dr, { x: 8.6, y: y + 0.2, w: 4.1, h: 1.1, fontSize: 14, color: C.text1 });
  });
  s.addText("Quarterly: Audit Committee briefing on the AI inventory, reliance and test results. Internal Audit advises on control design and tests independently.", { isTextBox: true, x: 0.6, y: 6.35, w: 12.1, h: 0.5, fontSize: 14, color: C.text2, margin: 0 });

  // 9. Controls
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Governance" });
  s.addText("Controls are built in from day one, with Internal Audit", { placeholder: "title" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 1.55, w: 3.9, h: 5.15, fill: { color: C.text1 }, line: { color: C.text1 }, rectRadius: 0.12, objectName: "control-anchor" });
  s.addImage({ data: ic.shield, x: 0.95, y: 1.9, w: 0.7, h: 0.7, altText: "Shield" });
  s.addText("No autonomy in Year 1", { isTextBox: true, x: 0.95, y: 2.8, w: 3.3, h: 1.0, fontSize: 26, bold: true, color: C.background1, fontFace: THEME.headFontFace, margin: 0 });
  body(s, "No agent posts journal entries, releases payments, changes master data or approves anything. Agents run on read-only service accounts by default.", { x: 0.95, y: 3.95, w: 3.3, h: 2.4, color: C.background1, fontSize: 15 });
  const ctrls = [
    ["ICFR scope test", "Signed for every use case; CAO approves Tier 1. Human review alone does not take a tool out of scope."],
    ["Shadow run before reliance", "AI runs alongside the manual process; thresholds and kill criteria agreed up front."],
    ["Audit trail at run time", "Inputs, outputs, model version and reviewer sign-off kept for seven years."],
    ["Change control and monitoring", "Model and prompt changes follow ITGC change management with regression tests; drift monitored monthly."],
  ];
  ctrls.forEach(([h, t], i) => {
    const y = 1.55 + i * 1.32;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 4.8, y, w: 7.9, h: 1.15, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.08, objectName: `control-${i + 1}` });
    s.addText(h, { isTextBox: true, x: 5.1, y: y + 0.12, w: 7.3, h: 0.4, fontSize: 17, bold: true, color: C.text1, margin: 0 });
    body(s, t, { x: 5.1, y: y + 0.52, w: 7.3, h: 0.6, fontSize: 14 });
  });

  // 10. Scorecard
  pres.addSection({ title: "Measures" });
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Measures" });
  s.addText("One scorecard, reviewed every month", { placeholder: "title" });
  const sc = [
    [hdr("Measure"), hdr("Month 6"), hdr("Month 12")],
    ["Business days to close", "1 day faster", "2 to 3 days faster"],
    ["Hours per reconciliation (in scope)", "30% lower", "50% lower"],
    ["Touchless AP invoice rate", "40%", "60% or more"],
    ["Journal entries reviewed by anomaly detection", "100%", "100%"],
    ["Audit findings tied to AI use cases", "Zero", "Zero"],
    ["Weekly active users in Finance", "50%", "80%"],
    ["Capacity moved from preparation to analysis", "5 to 8%", "15 to 20%"],
  ].map((r, i) => i === 0 ? r : r.map((c) => ({ text: c, options: { fontSize: 15, color: HEX.dk1, fill: { color: i % 2 === 0 ? HEX.lt2 : HEX.lt1 } } })));
  s.addTable(sc, { x: 0.6, y: 1.55, w: 12.1, colW: [6.1, 3.0, 3.0], border: { type: "solid", pt: 0.5, color: "C9D1DA" }, valign: "middle", margin: 0.08, rowH: 0.6 });

  // 11. Risks
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Measures" });
  s.addText("The biggest risk is a reviewer who stops reviewing", { placeholder: "title" });
  const risks = [
    ["Automation bias", "Seeded test exceptions each quarter; reviewer certification; Internal Audit tests precision of review"],
    ["Wrong commentary reaches leadership", "Drivers linked to source data; owner sign-off; hard stop on misstated drivers"],
    ["ICFR scope misjudged", "Scope test signed by CAO and Internal Audit; auditor walkthrough before year-end"],
    ["Vendor features slip", "Select on generally available features only; bake-offs on our data; delivery-linked terms"],
  ];
  risks.forEach(([r, m], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.6 + col * 6.15, y = 1.6 + row * 2.6;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 5.95, h: 2.3, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.12, objectName: `risk-${i + 1}` });
    s.addText("RISK", { isTextBox: true, x: x + 0.35, y: y + 0.3, w: 2, h: 0.3, fontSize: 11, bold: true, color: C.accent5, charSpacing: 2, margin: 0 });
    s.addText(r, { isTextBox: true, x: x + 0.35, y: y + 0.6, w: 5.3, h: 0.5, fontSize: 19, bold: true, color: C.text1, margin: 0 });
    body(s, m, { x: x + 0.35, y: y + 1.15, w: 5.3, h: 1.05 });
  });

  // 12. Next 90 days (dark close)
  pres.addSection({ title: "Next steps" });
  s = pres.addSlide({ masterName: "DARK", sectionTitle: "Next steps" });
  s.addText("By Day 90: two use cases in shadow runs on a live close", { isTextBox: true, x: 0.8, y: 0.6, w: 11.7, h: 1.2, fontSize: 34, bold: true, color: C.background1, fontFace: THEME.headFontFace, margin: 0, valign: "top" });
  const steps = [
    ["Days 1 to 30", "Diagnose", "Leadership interviews, close time study, licensed-AI audit, champion pilot, baseline scorecard"],
    ["Days 31 to 60", "Mobilize", "Charters ratified, core team staffed, evaluation sets built, embedded AI on in sandbox"],
    ["Days 61 to 90", "Prove", "Shadow runs for recs and flux, JE anomaly review live, auditor walkthrough, Gate 1"],
  ];
  steps.forEach(([d, h, t], i) => {
    const x = 0.8 + i * 4.0;
    s.addText(d, { isTextBox: true, x, y: 2.4, w: 3.6, h: 0.4, fontSize: 14, bold: true, color: C.accent1, margin: 0 });
    s.addText(h, { isTextBox: true, x, y: 2.85, w: 3.6, h: 0.6, fontSize: 26, bold: true, color: C.background1, fontFace: THEME.headFontFace, margin: 0 });
    s.addText(t, { isTextBox: true, x, y: 3.55, w: 3.6, h: 1.8, fontSize: 15, color: "D5DCE4", margin: 0, valign: "top" });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.8, y: 5.6, w: 11.7, h: 1.0, fill: { color: C.accent1 }, line: { color: C.accent1 }, rectRadius: 0.1, objectName: "ask-recap" });
  s.addText("Today: approve the charter  ·  release $0.65M tranche 1  ·  name Council delegates by Day 30", { isTextBox: true, x: 1.1, y: 5.6, w: 11.1, h: 1.0, fontSize: 18, bold: true, color: C.background1, valign: "middle", margin: 0 });

  await pres.writeFile({ fileName: OUT });
  if (process.env.PPTX_SKILL) {
    const { applyTheme } = require(path.join(process.env.PPTX_SKILL, "scripts", "apply_theme.js"));
    await applyTheme(OUT, THEME);
  }
  console.log("built " + OUT);
})();
