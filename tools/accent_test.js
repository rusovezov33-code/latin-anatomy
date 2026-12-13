// Юнит-тесты: образцы, ударение у каждого слова, акценты не ломают сравнение
const A = require("./accent.js"), fs = require("fs"), path = require("path");
A.setMarks(JSON.parse(fs.readFileSync(path.join(__dirname, "accent_marks.json"), "utf8")));
A.setOverrides(JSON.parse(fs.readFileSync(path.join(__dirname, "accent_overrides.json"), "utf8")));
const { rows } = require("./accent_report.js");
let bad = 0;
function eq(a, b, m) { if (a !== b) { bad++; console.log("FAIL", m, JSON.stringify(a), "!=", JSON.stringify(b)); } }
const AC = "\u0301";
const S = [["musculus", "му" + "́" + "скулюс"], ["mandibula", "манди" + AC + "була"], ["vertebra", "ве" + AC + "ртебра"], ["processus", "проце" + AC + "ссус"], ["cervicalis", "цервика" + AC + "лис"], ["glandula", "гла" + AC + "ндула"], ["jugularis", "югуля" + AC + "рис"]];
S[0][1] = "му" + AC + "скулюс";
S.forEach(([w, e]) => eq(A.transcribe(w, true), e, "sample " + w));
// у каждого слова/слова фразы ровно одно ударение (в латинице и в чтении)
rows.forEach(r => {
  const nw = r.str.replace(/[()]/g, "").split(/\s+/).length;
  const na = (r.acc.match(/[áéíóúý]/g) || []).length, nr = (r.ru.match(/\u0301/g) || []).length;
  eq(na, nw, "accent count lat " + r.lat); eq(nr, nw, "accent count ru " + r.lat);
  eq(A.stripAccents(r.acc), r.str.replace(/[()]/g, ""), "strip " + r.lat);
});
console.log(bad ? bad + " FAILED" : "accent tests OK: " + rows.length + " слов, у всех есть ударение, образцы совпали");
process.exit(bad ? 1 : 0);
