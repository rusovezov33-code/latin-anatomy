# -*- coding: utf-8 -*-
"""ДЗ 01.12 (переводы) + ДЗ 15.12 + ссылки на тренировки. Идемпотентно."""
import json, re, html as H, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from ph_forms import parse_dict, noun_forms, adj_forms, third_gp_np
P = ROOT / "index.html"
s = P.read_text(encoding="utf-8")
e = lambda x: H.escape(x, quote=False)
if "const HW2_APPLIED" in s:
    raise SystemExit("already applied")
a = s.index("const DP_POOL = "); b = s.index("\n", a)
POOL = json.loads(s[a + len("const DP_POOL = "):b].rstrip(";"))
c = s.index("const DP_DATA = "); d = s.index("\n", c)
DATA = json.loads(s[c + len("const DP_DATA = "):d].rstrip(";"))

# ---------- словарь: токены прежних словосочетаний + минимум ----------
LEX = {}
for v in POOL.values():
    for t in v.get("tokens", []):
        LEX.setdefault(t["head"].lower(), {"dict": t["dict"], "rus": t["rus"], "forms": t.get("forms")})
EXTRA = {  # словарные формы — из лексического минимума / списков ТУИС / пособия
 "superficies": ("superficies, ei f", "поверхность"), "intervertebralis": ("intervertebralis, e", "межпозвоночный"),
 "interosseus": ("interosseus, a, um", "межкостный"), "intraglandularis": ("intraglandularis, e", "внутрижелезистый"),
 "submandibularis": ("submandibularis, e", "поднижнечелюстной"), "infraclavicularis": ("infraclavicularis, e", "подключичный"),
 "paranasalis": ("paranasalis, e", "околоносовой"), "medianus": ("medianus, a, um", "срединный"), "auricularis": ("auricularis, e", "ушной"),
 "biceps": ("biceps, cipitis", "двуглавый"), "cranialis": ("cranialis, e", "черепной"), "nucleus": ("nucleus, i m", "ядро"),
 "cervicalis": ("cervicalis, e", "шейный"), "medialis": ("medialis, e", "медиальный"), "musculus": ("musculus, i m", "мышца"),
 "vertebralis": ("vertebralis, e", "позвоночный"), "fossae": None,
}
for k, v in EXTRA.items():
    if v and k not in LEX: LEX[k] = {"dict": v[0], "rus": v[1], "forms": None}
def meta(h):
    L = LEX[h]; m = parse_dict(L["dict"])
    if m is None: raise SystemExit("meta " + h)
    return L, m
def forms4(h):
    L, m = meta(h)
    if m["kind"] == "noun":
        f = noun_forms(m); return [f["ns"], f["gs"], f["np"], f["gp"]], m
    return sorted(adj_forms(m)), m
def adj_kind(m):
    if m.get("cmp"): return "cmp"
    return "12" if m["grp"] == 12 else "3"
def adj_form(h, g, num, case):
    L, m = meta(h); k = adj_kind(m); nom = m["nom"]
    if k == "12":
        if nom.endswith("er") and nom in ("dexter", "sinister"): st = nom[:-2] + "r"
        elif nom in ("ruber", "sacer"): st = nom[:-2] + nom[-2]
        else: st = nom[:-2] if nom.endswith("us") else nom
        if num == "s":
            return {"m": {"n": st + "us", "g": st + "i"}, "f": {"n": st + "a", "g": st + "ae"}, "n": {"n": st + "um", "g": st + "i"}}[g][case]
        return {"m": {"n": st + "i", "g": st + "orum"}, "f": {"n": st + "ae", "g": st + "arum"}, "n": {"n": st + "a", "g": st + "orum"}}[g][case]
    if k == "cmp":
        st = nom  # anterior
        if num == "s":
            if case == "n": return st[:-3] + "ius" if g == "n" else st
            return st + "is"
        if case == "n": return st + ("a" if g == "n" else "es")
        return st + "um"
    # 3rd group 2 endings
    st = nom[:-2]
    if num == "s":
        if case == "n": return st + ("e" if g == "n" else "is")
        return st + "is"
    if case == "n": return st + ("ia" if g == "n" else "es")
    return st + "ium"
def noun_form(h, num, case):
    fs, m = forms4(h)
    return fs[{"s": {"n": 0, "g": 1}, "p": {"n": 2, "g": 3}}[num][case]], m
def end_of(form, base):
    return form

def phrase(pid, spec, rus, warn="", case="n", num="s"):
    """spec: list of (head, slot) slot N|A|G. Возвращает запись пула с tokens."""
    toks = []; lat = []; head_g = None
    # сначала главное слово
    for h, slot in spec:
        if slot == "N":
            f, m = noun_form(h, num, case); head_g = m["g"]; head_num = num
    for h, slot in spec:
        L = LEX[h]
        if slot == "N":
            f, m = noun_form(h, num, case); fn = {"n": "Nom.", "g": "Gen."}[case] + (" Sg." if num == "s" else " Pl.")
            toks.append({"form": f, "dict": L["dict"], "rus": L["rus"], "d": m["d"], "g": m["g"], "slot": "N", "fn": fn, "end": "", "head": h, "distr": [], "forms": forms4(h)[0]})
        elif slot == "G":
            f, m = noun_form(h, "s" if num == "s" or True else "p", "g")
            toks.append({"form": f, "dict": L["dict"], "rus": L["rus"], "d": m["d"], "g": m["g"], "slot": "G", "fn": "Gen. Sg.", "end": "-is" if m["d"] == 3 else "", "head": h, "distr": [], "forms": forms4(h)[0]})
        else:
            f = adj_form(h, head_g, num, case)
            toks.append({"form": f, "dict": L["dict"], "rus": L["rus"], "d": "прил.", "g": head_g, "slot": "A", "fn": "согласованное определение", "end": "", "head": h, "distr": [], "forms": []})
        lat.append(f)
    POOL[pid] = {"id": pid, "lat": " ".join(lat), "rus": rus, "warn": warn, "tokens": toks}
    return " ".join(lat)

def simple_pool(pid, lat, rus, warn=""):
    POOL[pid] = {"id": pid, "lat": lat, "rus": rus, "warn": warn, "tokens": []}

def intro(iid, title, body):
    return {"id": iid, "th": True, "intro": f'<span class="badge">{e(title)}</span><div class="kl-th">{body}</div>', "st": []}
def prompt(txt, hint, lat=False):
    inner = f'<span class="lat big">{e(txt)}</span>' if lat else f'<b style="font-size:1.35rem">{e(txt)}</b>'
    return f'<div class="prompt">{inner}</div><div class="hint" style="text-align:center">{e(hint)}</div>'
def ty(q, ans, alts=None, lat=True, h=""):
    alts = alts or [ans]
    return {"k": "ty", "q": q, "a": alts[0], "alts": alts, "lat": lat, "h": h}

# ============================================================ 01.12 переводы
DZ01 = [  # (вопрос, ответ[|альт], направление)
 ("борозда спинномозгового нерва", "sulcus nervi spinalis", "rl"),
 ("двуглавая мышца плеча", "musculus biceps brachii", "rl"),
 ("медиальное шейное ядро", "nucleus cervicalis medialis", "rl"),
 ("средняя лобная извилина", "gyrus frontalis medius", "rl"),
 ("продольная складка двенадцатиперстной кишки", "plica longitudinalis duodeni", "rl"),
 ("крестцовый изгиб прямой кишки", "flexura sacralis recti", "rl"),
 ("срединная крестцовая артерия", "arteria sacralis mediana", "rl"),
 ("общая подвздошная артерия", "arteria iliaca communis", "rl"),
 ("средняя носовая раковина", "concha nasalis media", "rl"),
 ("nervi auriculares", "ушные нервы", "lr"),
 ("ligamenta longitudinalia", "продольные связки", "lr"),
 ("rami nervorum cranialium", "ветви черепных нервов", "lr"),
 ("arteria palatina major", "большая нёбная артерия", "lr"),
]
th6 = intro("d6-l4-th", "ДЗ 01.12 · перевод словосочетаний", '<p>«Попробуйте самостоятельно перевести (на старый материал)». Правила: существительное — первым; несколько прилагательных — в обратном порядке; «чего?» — в Gen. Сначала переведите сами, потом сверьте.</p><table class="kl-t" style="width:100%"><tr><th>Задание</th><th>Ответ</th></tr>' +
  "".join(f'<tr><td style="text-align:left">{e(q) if dr=="rl" else "<span class=lat>"+e(q)+"</span>"}</td><td style="text-align:left"><span class="lat">{e(ans)}</span></td></tr>' if dr == "rl" else f'<tr><td style="text-align:left"><span class="lat">{e(q)}</span></td><td style="text-align:left">{e(ans)}</td></tr>' for q, ans, dr in DZ01) + '</table>')
it6 = [th6]
rows6 = []
for i, (q, ans, dr) in enumerate(DZ01):
    pid = f"hw0112-tr-{i+1}"
    if dr == "rl":
        simple_pool(pid, ans, q)
        it6.append({"id": pid + "-it", "ans": f'{e(q)} — <span class="lat">{e(ans)}</span>', "parse": "", "st": [ty(prompt(q, "Переведите на латынь"), ans)]})
    else:
        simple_pool(pid, q, ans)
        it6.append({"id": pid + "-it", "ans": f'<span class="lat">{e(q)}</span> — {e(ans)}', "parse": "", "st": [ty(prompt(q, "Переведите на русский", lat=True), ans, lat=False)]})
    rows6.append(pid)
S6 = DATA["6"]
S6["lessons"].append({"id": "d6-l4", "title": "Перевод словосочетаний", "items": it6})
S6["pids"] = S6["pids"] + rows6
S6["hint"] = "Список слов и мышц из ДЗ на 01.12 (слова — по минимуму преподавателя) + перевод 13 словосочетаний из того же ДЗ (9 рус→лат, 4 лат→рус). Сверено с исходным файлом «д.з. на 1 декабря (мс123)»."

# ============================================================ 11: ДЗ 15.12 — 4–5 склонение
W45 = [("arcus","us","m","дуга"),("ductus","us","m","проток"),("hiatus","us","m","щель; расщелина"),("meatus","us","m","проход; ход"),
 ("plexus","us","m","сплетение"),("processus","us","m","отросток"),("recessus","us","m","углубление; карман"),("sinus","us","m","пазуха; синус"),
 ("manus","us","f","кисть; рука"),("cornu","us","n","рог"),("genu","us","n","колено"),("facies","ei","f","лицо; поверхность")]
def w45row(w):
    nom, gs, g, rus = w
    d = 5 if gs == "ei" else 4
    m = parse_dict(f"{nom}, {gs} {g}"); f = noun_forms(m)
    return nom, gs, g, rus, d, f
rows45 = []
for w in W45:
    nom, gs, g, rus, dd, f = w45row(w)
    pid = f"hw1512-w-{nom}"
    alts = [f"{nom}, {gs} {g}", f"{nom}, {gs}"]
    POOL[pid] = {"id": pid, "lat": "|".join(alts), "rus": "|".join(dict.fromkeys([rus, rus.replace(";", ",")] + [x.strip() for x in rus.split(";")])), "warn": "", "tokens": []}
    rows45.append(pid)
tbl45 = '<table class="kl-t" style="width:100%"><tr><th>Словарная форма</th><th>Gen. Sg.</th><th>Перевод</th></tr>' + "".join(
    f'<tr><td class="lat" style="text-align:left">{w[0]}, {w[1]} {w[2]}</td><td class="lat">{w45row(w)[5]["gs"]}</td><td style="text-align:left">{e(w[3])}</td></tr>' for w in W45) + '</table>'
ends = ('<p><b>4 склонение</b> (Gen. Sg. <b>-us</b>): м. р. Nom. Sg. -us, Nom. Pl. -us; ср. р. Nom. Sg. <b>-u</b>, Nom. Pl. <b>-ua</b>; Gen. Pl. <b>-uum</b>.</p>'
 '<p><b>5 склонение</b> (Gen. Sg. <b>-ei</b>), ж. р.: Nom. Sg. -es, Gen. Sg. <b>-ei</b>, Nom. Pl. -es, Gen. Pl. <b>-erum</b>.</p>'
 '<table class="kl-t" style="width:100%"><tr><th></th><th>Nom. Sg.</th><th>Gen. Sg.</th><th>Nom. Pl.</th><th>Gen. Pl.</th></tr>'
 '<tr><th>4, m</th><td class="lat">arcus</td><td class="lat">arcus</td><td class="lat">arcus</td><td class="lat">arcuum</td></tr>'
 '<tr><th>4, n</th><td class="lat">cornu</td><td class="lat">cornus</td><td class="lat">cornua</td><td class="lat">cornuum</td></tr>'
 '<tr><th>5, f</th><td class="lat">facies</td><td class="lat">faciei</td><td class="lat">facies</td><td class="lat">facierum</td></tr></table>'
 '<p>⚠ В ДЗ написано: «слова 4–5 склонения, которые записали на занятии». Списка в файле нет, поэтому здесь слова 4–5 склонения из минимума преподавателя.</p>')
th11a = intro("d11-l1-th", "ДЗ 15.12 · слова 4–5 склонения", '<p>«Выучить слова 4–5 склонения… Учить падежные окончания». Сначала список, потом словарная форма по-русски.</p>' + tbl45)
it11a = [th11a]
for w in W45:
    nom, gs, g, rus, dd, f = w45row(w)
    it11a.append({"id": f"d11-w-{nom}", "ans": f'{e(rus)} — <span class="lat">{nom}, {gs} {g}</span>', "parse": "", "st": [ty(prompt(rus.split(";")[0], "Словарная форма: Nom., Gen., род"), f"{nom}, {gs} {g}", [f"{nom}, {gs} {g}", f"{nom}, {gs}"])]})
th11b = intro("d11-l2-th", "ДЗ 15.12 · окончания 4–5 склонения", ends)
it11b = [th11b]
FN = {"gs": "Gen. Sg.", "np": "Nom. Pl.", "gp": "Gen. Pl."}
for w in W45:
    nom, gs, g, rus, dd, f = w45row(w)
    for key, idx in (("gs", 1), ("np", 2), ("gp", 3)):
        ans = f[key]
        if ans == nom and key != "gs" or (key == "gs" and ans == nom):
            pass
        it11b.append({"id": f"d11-f-{nom}-{key}", "ans": f'<span class="lat">{nom}</span> ({e(rus.split(";")[0])}) — {FN[key]}: <span class="lat">{ans}</span>', "parse": "",
          "st": [ty(prompt(f"{nom} — {FN[key]}", f"{rus.split(';')[0]} · {dd} скл., {g}"), ans, lat=True)]})
# упр. 4 с. 54
EX4 = [("сустав колена","суставы коленей",[("articulatio","N"),("genu","G")],""),
 ("палец руки","пальцы рук",[("digitus","N"),("manus","G")],""),
 ("дуга позвонка","дуги позвонков",[("arcus","N"),("vertebra","G")],""),
 ("поверхность кости","поверхности костей",[("facies","N"),("os","G")],""),
 ("рог желудочка","рога желудочков",[("cornu","N"),("ventriculus","G")],""),
 ("устье протока","устья протоков",[("ostium","N"),("ductus","G")],""),
 ("борозда пазухи","борозды пазух",[("sulcus","N"),("sinus","G")],""),
 ("сухожилие руки","сухожилия рук",[("tendo","N"),("manus","G")],""),
 ("луковица рога","луковицы рогов",[("bulbus","N"),("cornu","G")],"")]
th11c = intro("d11-l3-th", "Упражнение 4, с. 54 · «Переведите словосочетания»", '<p>Каждое словосочетание переведите в ед. и во мн. числе (Nom. Sg. и Nom. Pl.). Главное слово меняет число, зависимое («чего?») стоит в Gen. и тоже меняет число.</p>')
it11c = [th11c]
rows11 = list(rows45)
for i, (rs, rp, spec, wrn) in enumerate(EX4):
    ls = phrase(f"hw1512-e4s-{i}", spec, rs, wrn, "n", "s")
    # множ. число: главное Nom. Pl., зависимое Gen. Pl.
    toks = []; lat = []
    hg = None
    for h, slot in spec:
        if slot == "N": hg = meta(h)[1]["g"]
    for h, slot in spec:
        L = LEX[h]
        if slot == "N":
            f, m = noun_form(h, "p", "n")
            toks.append({"form": f, "dict": L["dict"], "rus": L["rus"], "d": m["d"], "g": m["g"], "slot": "N", "fn": "Nom. Pl.", "end": "", "head": h, "distr": [], "forms": forms4(h)[0]})
        else:
            f, m = noun_form(h, "p", "g")
            toks.append({"form": f, "dict": L["dict"], "rus": L["rus"], "d": m["d"], "g": m["g"], "slot": "G", "fn": "Gen. Pl.", "end": "", "head": h, "distr": [], "forms": forms4(h)[0]})
        lat.append(f)
    lp = " ".join(lat)
    POOL[f"hw1512-e4p-{i}"] = {"id": f"hw1512-e4p-{i}", "lat": lp, "rus": rp, "warn": wrn, "tokens": toks}
    rows11 += [f"hw1512-e4s-{i}", f"hw1512-e4p-{i}"]
    it11c.append({"id": f"d11-e4-{i}", "ans": f'{e(rs)} — <span class="lat">{e(ls)}</span>; {e(rp)} — <span class="lat">{e(lp)}</span>', "parse": "",
      "st": [ty(prompt(rs, "Nom. Sg."), ls), ty(prompt(rp, "Nom. Pl."), lp)]})
DATA["11"] = {"id": "d11", "title": "ДЗ 15.12 · 4–5 склонение", "hint": "«Выучить слова 4–5 склонения, которые записали на занятии. Учить падежные окончания. Для тренировки — упражнения, параграф 4, стр. 54» (д.з. на 15 декабря). ⚠ Списка слов с занятия в файле нет: взяты слова 4–5 скл. из минимума преподавателя.",
  "pids": rows11, "lessons": [{"id": "d11-l1", "title": "Слова 4–5 скл.", "items": it11a}, {"id": "d11-l2", "title": "Окончания", "items": it11b}, {"id": "d11-l3", "title": "Упр. 4, с. 54", "items": it11c}], "warnN": 0, "words": True}

# ============================================================ 12: приставки и сокращения 15.12
PREF = [("межпозвоночная поверхность", "facies intervertebralis", "inter- — между; поверхность = facies, ei f", ""),
 ("межкостный край", "margo interosseus", "inter- — между; край = margo, inis m", ""),
 ("внутрижелезистый узел", "nodus intraglandularis", "в ДЗ указано (i-) → intra-; узел = nodus, i m", "⚠ Форма intraglandularis в материалах Провоторовой не найдена, составлена по правилу intra- + glandula + -al- + -is"),
 ("поднижнечелюстная ямка", "fovea submandibularis", "в ДЗ указано (s-) → sub-; в пособии: fovea submandibularis", ""),
 ("подключичная ямка", "fossa infraclavicularis", "в ДЗ указано (i-) → infra-; в пособии infraclavicularis, e употребляется с fossa, pars, nodus", ""),
 ("околоносовая пазуха", "sinus paranasalis", "para- — около; пазуха = sinus, us m", "")]
AB = [("regg. abdominis", "regiones abdominis", "области живота", ""),
 ("nn. temporales profundi", "nervi temporales profundi", "глубокие височные нервы", ""),
 ("aa. nasales posteriores", "arteriae nasales posteriores", "задние носовые артерии", ""),
 ("mm. levatores costarum|mm. levatores costa", "musculi levatores costarum", "мышцы, поднимающие рёбра", "⚠ В ДЗ напечатано «mm. levatores costa»; по смыслу и по пособию («musculi levatores costarum breves») — costarum. Оба написания принимаются."),
 ("aa. breves", "arteriae breves", "короткие артерии", ""),
 ("vagg. fibrosae", "vaginae fibrosae", "фиброзные влагалища", ""),
 ("aa. nutriciae", "arteriae nutriciae", "питательные артерии", ""),
 ("regg. thoracicae", "regiones thoracicae", "грудные области", ""),
 ("rr. cruris mediales", "rami cruris mediales", "медиальные ветви голени", ""),
 ("forr. palatina", "foramina palatina", "нёбные отверстия", ""),
 ("mm. cervicis", "musculi cervicis", "мышцы шеи", ""),
 ("vv. linguae", "venae linguae", "вены языка", "")]
rows12 = []
th12a = intro("d12-l1-th", "ДЗ 15.12 · приставки", '<p>«Задание по приставкам — переведите». В скобках в ДЗ указана первая буква нужной приставки: (i-), (s-). Список приставок — из ДЗ 08.12.</p><table class="kl-t" style="width:100%"><tr><th>Русский</th><th>Латынь</th></tr>' +
  "".join(f'<tr><td style="text-align:left">{e(r)}</td><td class="lat" style="text-align:left">{e(l)}</td></tr>' for r, l, _, _ in PREF) + '</table>')
it12a = [th12a]
for i, (r, l, note, wrn) in enumerate(PREF):
    pid = f"hw1512-pf-{i}"; POOL[pid] = {"id": pid, "lat": l, "rus": r, "warn": wrn, "tokens": []}; rows12.append(pid)
    it12a.append({"id": pid + "-it", "ans": f'{e(r)} — <span class="lat">{e(l)}</span>', "parse": f"<div>{e(note)}</div>" + (f"<div>{e(wrn)}</div>" if wrn else ""), "st": [ty(prompt(r, "Переведите на латынь"), l, h=wrn)]})
th12b = intro("d12-l2-th", "ДЗ 15.12 · сокращения", '<p>«Задание по сокращениям — напишите без сокращений и переведите». Сокращение раскрывается, затем переводится на русский.</p><table class="kl-t" style="width:100%"><tr><th>Сокращение</th><th>Полностью</th><th>Перевод</th></tr>' +
  "".join(f'<tr><td class="lat" style="text-align:left">{e(x[0].split("|")[0])}</td><td class="lat" style="text-align:left">{e(x[1])}</td><td style="text-align:left">{e(x[2])}</td></tr>' for x in AB) + '</table>')
it12b = [th12b]
for i, (ab, full, rus, wrn) in enumerate(AB):
    pid = f"hw1512-ab-{i}"; POOL[pid] = {"id": pid, "lat": full, "rus": rus, "warn": wrn, "tokens": []}; rows12.append(pid)
    it12b.append({"id": pid + "-it", "ans": f'<span class="lat">{e(ab.split("|")[0])}</span> — <span class="lat">{e(full)}</span> — {e(rus)}', "parse": (f"<div>{e(wrn)}</div>" if wrn else ""),
      "st": [ty(prompt(ab.split("|")[0], "Напишите без сокращений", lat=True), full, full.split("|")), ty(prompt(full, "Переведите на русский", lat=True), rus, lat=False)]})
DATA["12"] = {"id": "d12", "title": "ДЗ 15.12 · приставки и сокращения", "hint": "Из д.з. на 15 декабря: перевод 6 словосочетаний с приставками и 12 сокращений («напишите без сокращений и переведите»).",
  "pids": rows12, "lessons": [{"id": "d12-l1", "title": "Приставки", "items": it12a}, {"id": "d12-l2", "title": "Сокращения", "items": it12b}], "warnN": sum(1 for x in PREF + AB if x[3]), "words": False}

# ============================================================ запись
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
s = s[:a] + "const DP_POOL = " + dump(POOL) + ";\nconst DP_DATA = " + dump(DATA) + ";\n" + s[s.index("\n", d) + 1:]
def one(old, new, label):
    global s
    n = s.count(old)
    if n != 1: raise SystemExit(f"{label}: expected 1, got {n}")
    s = s.replace(old, new)
one("const rows = [6, 7, 8, 9, 10].map(d => {", "const rows = [6, 7, 8, 9, 11, 12, 10].map(d => {", "rows")
one("Что задавали: 24.11, 01.12, 08.12.", "Что задавали: 24.11, 01.12, 08.12, 15.12.", "subtitle")
links = ('<div class="ph-box" style="margin-top:8px"><div style="font-weight:650;font-size:.9rem">🔗 Тренировки Провоторовой (onlinetestpad)</div><div style="display:grid;gap:6px;margin-top:6px">'
 '<a class="btn ghost sm" href="https://onlinetestpad.com/xcsy52rhbijvs" target="_blank" rel="noopener">Тренировка перед зачётом · анат. с русского</a>'
 '<a class="btn ghost sm" href="https://onlinetestpad.com/xpfwle3yv3shu" target="_blank" rel="noopener">Тренировка перед зачётом · анат. с латыни</a>'
 '<a class="btn ghost sm" href="https://onlinetestpad.com/5woa2noebhkz2" target="_blank" rel="noopener">Определение подгруппы 3 склонения (к ДЗ 01.12)</a>'
 '<a class="btn ghost sm" href="https://onlinetestpad.com/bkoa7py7igdto" target="_blank" rel="noopener">Мн. число существительных 3 склонения (к ДЗ 01.12)</a></div></div>')
one('</div>`;\n}\n\n/* ---------- dictionary tab ---------- */', links + '</div>`;\n}\n\n/* ---------- dictionary tab ---------- */', "links")
one("if (ph >= 1 && ph <= 10) startDp(ph, \"lesson\");", "if (ph >= 1 && ph <= 12) startDp(ph, \"lesson\");", "deeplink")
s = s.replace("const HW_IDS", "const HW2_APPLIED = true;\nconst HW_IDS", 1)
P.write_text(s, encoding="utf-8")
sw = ROOT / "sw.js"; t = sw.read_text(encoding="utf-8")
sw.write_text(re.sub(r'const VERSION = "[^"]+";', 'const VERSION = "v17-hw15dec-2026-12-11";', t, count=1), encoding="utf-8")
print("ok", {k: len(DATA[k]["pids"]) for k in ("6", "11", "12")})
for k in ("11", "12", "6"):
    for pid in DATA[k]["pids"]:
        v = POOL[pid]
        if pid.startswith("hw1512-e4") or pid.startswith("hw0112-tr"): print(pid, v["lat"], "|", v["rus"])
