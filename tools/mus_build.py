# -*- coding: utf-8 -*-
"""Раздел «Мышцы по функции» (отдельная кнопка на главной). Идемпотентно."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "index.html"
BT = chr(96); DL = chr(36) + "{"
s = P.read_text(encoding="utf-8")
if "const KL_MUS_FN" in s:
    raise SystemExit("already applied")
data_js = (ROOT / "tools" / "mus_data.js").read_text(encoding="utf-8")
build_js = (ROOT / "tools" / "mus_build.js").read_text(encoding="utf-8")
rows = [
 ["вращатель шеи", "musculus rotator cervicis", 45],
 ["мышца, отводящая большой палец кисти", "musculus abductor pollicis", 45],
 ["короткие мышцы, поднимающие рёбра", "musculi levatores costarum breves", 45],
 ["мышца, поднимающая верхнее веко", "musculus levator palpebrae superioris", 49],
 ["мышца, опускающая бровь", "musculus depressor supercilii", 49],
 ["косая головка мышцы, приводящей большой палец", "caput musculi adductoris pollicis obliquum", 49],
 ["влагалище сухожилия мышцы-сгибателя", "vagina tendinis musculi flexoris", 48],
 ["мышцы-разгибатели коленных суставов", "musculi extensores articulationum genuum", 55],
 ["сфинктер панкреатического протока", "musculus sphincter ductus pancreatici", 55],
 ["наружный сфинктер заднего прохода", "musculus sphincter ani externus|m. sphincter ani externus", 68],
 ["мышца, поднимающая щитовидную железу", "musculus levator glandulae thyroideae|m. levator gl. thyroideae", 68],
 ["мышца сгибающая (Nom. Sg.)", "musculus flexor", 50],
 ["мышца поднимающая (Nom. Sg.)", "musculus levator", 50],
 ["мышца вращающая (Nom. Sg.)", "musculus rotator", 50],
 ["супинатор (Nom. Sg.)", "musculus supinator", 50],
 ["пронатор (Nom. Sg.)", "musculus pronator", 50],
 ["Gen. Sg.: мышца приводящая → musculi …", "musculi adductoris", 50],
 ["Gen. Sg.: мышца опускающая → musculi …", "musculi depressoris", 50],
]
sheet = ',\n { id: "mus", title: "Мышцы по функции (схема названия)", hint: "Напишите латинское название: musculus + функция + чего? (Gen.) + прилагательное в конце. Окончания проверяются строго. Материал — пособие, с. 44–45, 48–50, 55, 68.", t: "lat", rows: ' + json.dumps(rows, ensure_ascii=False) + " }\n];"
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old[:60], s.count(old))
    s = s.replace(old, new)
rep('["sull. paracolici", "sulci paracolici", 69]] }\n];', '["sull. paracolici", "sulci paracolici", 69]] }' + sheet)
rep("const KL_GF = ", data_js + "const KL_GF = ")
rep('  D.abbr = { lessons: chunk(ab, 5, "Урок"), all: ab };\n  return D;', '  D.abbr = { lessons: chunk(ab, 5, "Урок"), all: ab };\n' + build_js + "  return D;")
rep('function startKr() { KT = { sh: null }; document.body.style.overflow = "hidden"; krMenu(); }',
    'let KR_ONLY = null; // null — «Подготовка к КР» (без листа мышц); "mus" — отдельный раздел «Мышцы по функции»\nfunction startKr() { KR_ONLY = null; KT = { sh: null }; document.body.style.overflow = "hidden"; krMenu(); }\nfunction startMus() { KR_ONLY = "mus"; KT = { sh: null }; document.body.style.overflow = "hidden"; krMenu(); }')
rep('const list = KR.map(s => {', 'const list = KR.filter(s => KR_ONLY ? s.id === KR_ONLY : s.id !== "mus").map(s => {')
rep('krFrame("Подготовка к КР", ' + BT + '<h2 class="ft-h">Подготовка к контрольной</h2>', 'krFrame(KR_ONLY ? "Мышцы по функции" : "Подготовка к КР", ' + BT + '<h2 class="ft-h">' + DL + 'KR_ONLY ? "Мышцы по функции" : "Подготовка к контрольной"}</h2>')
rep('        <button class="btn" id="goKr">🎯 Подготовка к КР</button>\n', '        <button class="btn" id="goKr">🎯 Подготовка к КР</button>\n        <button class="btn" id="goMus">💪 Мышцы по функции</button>\n')
rep('const gk = $("#goKr"); if (gk) gk.onclick = startKr;', 'const gk = $("#goKr"); if (gk) gk.onclick = startKr; const gm = $("#goMus"); if (gm) gm.onclick = startMus;')
P.write_text(s, encoding="utf-8")
sw = ROOT / "sw.js"; t = sw.read_text(encoding="utf-8")
t2 = re.sub(r'const VERSION = "[^"]+";', 'const VERSION = "v18-mus-2026-12-13";', t, count=1)
assert t2 != t
sw.write_text(t2, encoding="utf-8")
print("ok")
