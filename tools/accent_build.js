// Вставляет движок ударений (tools/accent.js) и данные (accent_marks.json, accent_overrides.json) в index.html
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..");
const P = path.join(root, "index.html");
let s = fs.readFileSync(P, "utf8");
const eng = fs.readFileSync(path.join(__dirname, "accent.js"), "utf8");
const marks = JSON.parse(fs.readFileSync(path.join(__dirname, "accent_marks.json"), "utf8"));
const ov = JSON.parse(fs.readFileSync(path.join(__dirname, "accent_overrides.json"), "utf8"));
const block = "/* ACCENT-BEGIN */\n" + eng + "\nLatAccent.setMarks(" + JSON.stringify(marks) + ");\nLatAccent.setOverrides(" + JSON.stringify(ov) + ");\n/* ACCENT-END */";
const a = s.indexOf("/* ACCENT-BEGIN */"), b = s.indexOf("/* ACCENT-END */");
if (a < 0 || b < 0) throw new Error("markers not found");
s = s.slice(0, a) + block + s.slice(b + "/* ACCENT-END */".length);
fs.writeFileSync(P, s);
console.log("accent block injected:", block.length, "bytes");
