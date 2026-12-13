// Строит /workspace/latin/Латынь_ударения.md и печатает статистику
const fs = require("fs"), path = require("path");
const A = require("./accent.js");
A.setMarks(JSON.parse(fs.readFileSync(path.join(__dirname, "accent_marks.json"), "utf8")));
A.setOverrides(JSON.parse(fs.readFileSync(path.join(__dirname, "accent_overrides.json"), "utf8")));
const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8").split("\n");
const U = JSON.parse(html.find(l => l.startsWith("const UNITS = ")).replace(/^const UNITS = /, "").replace(/;\s*$/, ""));
const rows = [];
U.forEach(u => u.words.forEach(([lat, rus]) => {
  const parts = lat.split(","), head = parts[0].trim(), gram = parts.slice(1).join(",").trim();
  const kind = /\s[mfn]$/.test(gram) ? "noun" : gram ? "adj" : "phrase";
  const str = kind === "phrase" ? lat : head, adj = kind !== "noun";
  const info = A.infoAll(str, adj);
  rows.push({ unit: u.title, lat, rus, str, acc: A.accentLatin(str, adj), ru: A.transcribe(str, adj), info,
    warn: info.filter(x => x.warn), course: info.some(x => x.basis === "course") });
}));
const warn = rows.filter(r => r.warn.length), course = rows.filter(r => !r.warn.length && r.course), rule = rows.filter(r => !r.warn.length && !r.course);
let md = "# Латинские слова приложения: ударение и русское чтение\n\n";
md += "Всего слов и сочетаний: **" + rows.length + "**. По словарю курса Провоторовой (знаки долготы ā ă): **" + course.length + "**. По правилам пособия (слоги, суффиксы): **" + rule.length + "**. ⚠ без подтверждения: **" + warn.length + "**.\n\n";
md += "Ударение: акут над гласной. Чтение: ударная гласная с U+0301 после неё.\n\n";
md += "## ⚠ Список сомнительных\n\n";
warn.forEach(r => r.warn.forEach(x => { md += "- **" + x.w + "** → " + A.accentLatin(x.w, true) + " (" + A.transcribe(x.w, true) + ") — " + x.why + "\n"; }));
U.forEach(u => {
  md += "\n## " + u.title + "\n\n| Слово | Ударение | Чтение | Основание |\n|---|---|---|---|\n";
  rows.filter(r => r.unit === u.title).forEach(r => {
    const b = r.info.map(x => ({ course: "словарь курса", rule: "правило", suffix: "суффикс", di: "2 слога", mono: "1 слог", override: "⚠ вручную", unknown: "⚠ нет данных" }[x.basis] || x.basis)).join(" + ");
    md += "| " + r.lat + " (" + r.rus + ") | " + r.acc + " | " + r.ru + " | " + b + (r.warn.length ? " ⚠" : "") + " |\n";
  });
});
fs.mkdirSync("/workspace/latin", { recursive: true });
fs.writeFileSync("/workspace/latin/Латынь_ударения.md", md);
console.log(JSON.stringify({ total: rows.length, course: course.length, rule: rule.length, warn: warn.length }));
warn.forEach(r => r.warn.forEach(x => console.log("WARN", x.w, A.accentLatin(x.w, true), "|", x.why)));
const pick = rows.slice().sort(() => Math.random() - 0.5).slice(0, 15);
pick.forEach(r => console.log("EX", r.lat, "→", r.acc, "→", r.ru));
module.exports = { rows };
