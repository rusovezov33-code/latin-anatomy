# -*- coding: utf-8 -*-
"""ДЗ Провоторовой (24.11 · 01.12 · 08.12): новые разделы 6–10 в DP_DATA/DP_POOL + кнопки на главной.
Идемпотентно: повторный запуск ничего не дублирует. Старые ключи прогресса не трогает."""
import json, re, html as H
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "index.html"
s = P.read_text(encoding="utf-8")
e = lambda x: H.escape(x, quote=False)

# ------------------------------------------------------------ данные
# (nom, gen_full, gen_short, g, rus) — ДЗ 01.12, III скл., м. р. (+ лексминимум)
M = [("apex","apicis","icis","m","верхушка"),("coccyx","coccygis","ygis","m","копчик"),("cortex","corticis","icis","m","кора"),
 ("dens","dentis","dentis","m","зуб"),("index","indicis","icis","m","указательный палец"),("larynx","laryngis","yngis","m","гортань"),
 ("lien","lienis","enis","m","селезёнка"),("margo","marginis","inis","m","край"),("paries","parietis","etis","m","стенка"),
 ("pes","pedis","pedis","m","стопа"),("pharynx","pharyngis","yngis","m","глотка"),("pollex","pollicis","icis","m","большой палец руки"),
 ("pulmo","pulmonis","onis","m","лёгкое"),("ren","renis","renis","m","почка"),("tendo","tendinis","inis","m","сухожилие"),
 ("thorax","thoracis","acis","m","грудная клетка"),("trochanter","trochanteris","eris","m","вертел"),("ureter","ureteris","eris","m","мочеточник"),
 ("venter","ventris","ntris","m","брюшко"),("vomer","vomeris","eris","m","сошник"),("atlas","atlantis","antis","m","1-й шейный позвонок"),
 ("axis","axis","is","m","ось; 2-й шейный позвонок"),("canalis","canalis","is","m","канал")]
MUS = [("abductor","мышца отводящая"),("adductor","мышца приводящая"),("buccinator","мышца щёчная"),("corrugator","мышца сморщивающая"),
 ("depressor","мышца опускающая"),("extensor","разгибатель"),("flexor","сгибатель"),("levator","мышца поднимающая"),
 ("masseter","мышца жевательная"),("rotator","вращатель"),("tensor","мышца напрягающая")]
# ДЗ 08.12 — женский род
F = [("articulatio","articulationis","onis","f","сустав"),("cartilago","cartilaginis","inis","f","хрящ"),("cavitas","cavitatis","atis","f","полость; впадина"),
 ("cervix","cervicis","icis","f","шея; шейка"),("extremitas","extremitatis","atis","f","конец"),("gaster","gastris","tris","f","желудок"),
 ("impressio","impressionis","onis","f","вдавление"),("meninx","meningis","ngis","f","мозговая оболочка"),("phalanx","phalangis","ngis","f","фаланга"),
 ("radix","radicis","icis","f","корень"),("regio","regionis","onis","f","область"),("tuberositas","tuberositatis","atis","f","бугристость"),
 ("auris","auris","is","f","ухо"),("basis","basis","is","f","основание"),("lens","lentis","lentis","f","хрусталик"),
 ("pars","partis","partis","f","часть"),("pelvis","pelvis","is","f","таз"),("pubes","pubis","is","f","лобок")]
# ДЗ 08.12 — средний род
N = [("abdomen","abdominis","inis","n","живот; брюхо"),("caput","capitis","itis","n","голова; головка"),("corpus","corporis","oris","n","тело"),
 ("crus","cruris","cruris","n","голень; ножка"),("diaphragma","diaphragmatis","atis","n","диафрагма"),("femur","femoris","oris","n","бедро"),
 ("foramen","foraminis","inis","n","отверстие"),("hepar","hepatis","atis","n","печень"),("os","oris","oris","n","рот"),
 ("pancreas","pancreatis","atis","n","поджелудочная железа"),("tuber","tuberis","eris","n","бугор"),("cor","cordis","cordis","n","сердце"),
 ("os","ossis","ossis","n","кость"),("vas","vasis","vasis","n","сосуд")]
ABBR = [("a.","aa.","arteria","arteriae","артерия"),("b.","bb.","bursa","bursae","сумка"),("for.","forr.","foramen","foramina","отверстие"),
 ("gl.","gll.","glandula","glandulae","железа"),("lig.","ligg.","ligamentum","ligamenta","связка"),("m.","mm.","musculus","musculi","мышца"),
 ("n.","nn.","nervus","nervi","нерв"),("r.","rr.","ramus","rami","ветвь"),("reg.","regg.","regio","regiones","область"),
 ("seg.","","segmentum","","сегмент"),("vag.","vagg.","vagina","vaginae","влагалище"),("v.","vv.","vena","venae","вена")]
PREF = [(["inter"],"между"),(["intra","endo"],"внутри"),(["extra","exo"],"вне, снаружи"),(["infra","sub","hypo"],"под"),
 (["super","supra","epi"],"над"),(["peri"],"вокруг"),(["para"],"рядом, около")]
# ДЗ 08.12 — перевод в Nom. Sg. и Gen. Sg. (rus_nom, rus_gen, lat_nom[|alt], lat_gen[|alt], warn)
PH08 = [("кончик носа","кончика носа","apex nasi","apicis nasi",""),
 ("верхушка лёгкого","верхушки лёгкого","apex pulmonis","apicis pulmonis",""),
 ("головка поджелудочной железы","головки поджелудочной железы","caput pancreatis","capitis pancreatis",""),
 ("устье мочеточника","устья мочеточника","ostium ureteris","ostii ureteris",""),
 ("конец ключицы","конца ключицы","extremitas claviculae","extremitatis claviculae",""),
 ("область головы","области головы","regio capitis","regionis capitis",""),
 ("вертел плечевой кости","вертела плечевой кости","trochanter humeri|trochanter ossis humeri","trochanteris humeri|trochanteris ossis humeri","⚠ «плечевая кость» = humerus, i m (минимум); вариант с «os» тоже принят"),
 ("борозда сошника","борозды сошника","sulcus vomeris","sulci vomeris",""),
 ("бугор бедренной кости","бугра бедренной кости","tuber femoris|tuber ossis femoris","tuberis femoris|tuberis ossis femoris","⚠ «бедренная кость» = femur, oris n (минимум); вариант с «os» тоже принят"),
 ("внутренняя ось","внутренней оси","axis internus","axis interni","⚠ axis, is — МУЖСКОЙ род (минимум преподавателя), поэтому internus"),
 ("питательный канал","питательного канала","canalis nutricius","canalis nutricii",""),
 ("ядро хрусталика","ядра хрусталика","nucleus lentis","nuclei lentis",""),
 ("корень зуба","корня зуба","radix dentis","radicis dentis","")]
# ДЗ 24.11
EX1 = [("glandula labialis","glandulae labiales","губные железы"),("ligamentum distale","ligamenta distalia","дистальные связки"),
 ("musculus interspinalis","musculi interspinales","межостистые мышцы"),("nervus articularis","nervi articulares","суставные нервы"),
 ("membrum inferius","membra inferiora","нижние конечности"),("arteria superior","arteriae superiores","верхние артерии")]
EX2 = [("rami orbitales","ramus orbitalis","глазничная ветвь"),("fibrae longitudinales","fibra longitudinalis","продольное волокно"),
 ("segmenta lumbalia","segmentum lumbale","поясничный сегмент"),("nodi superiores","nodus superior","верхний узел"),
 ("ligamenta inferiora","ligamentum inferius","нижняя связка")]
EX3 = [("зубные ветви","rami dentales"),("щёчные железы","glandulae buccales"),("малоберцовые вены","venae fibulares|venae peroneae"),
 ("кишечные стволы","trunci intestinales"),("поясничные вены","venae lumbales"),("лицевые мышцы","musculi faciales"),
 ("короткие извилины","gyri breves"),("передняя доля мозжечка","lobus cerebelli anterior"),("уздечка верхней губы","frenulum labii superioris"),
 ("боковая спайка век","commissura lateralis palpebrarum"),("луковица яремной вены","bulbus venae jugularis")]
# ⚠ из списков ТУИС (не в «лексическом минимуме», в ДЗ не задавались)
X3 = [("appendix","appendicis","icis","f","аппендикс; придаток"),("hallux","hallucis","ucis","m","большой палец стопы"),("mater","matris","tris","f","мозговая оболочка; мать"),
 ("rete","retis","is","n","сеть"),("sanguis","sanguinis","inis","m","кровь"),("symphysis","symphysis","is","f","симфиз; сращение"),
 ("synchondrosis","synchondrosis","is","f","синхондроз"),("syndesmosis","syndesmosis","is","f","синдесмоз"),("systema","systematis","atis","n","система"),
 ("tempus","temporis","oris","n","висок; время"),("unguis","unguis","is","m","ноготь")]
X2 = [("acetabulum","acetabuli","i","n","вертлужная впадина"),("cilium","cilii","i","n","ресница"),("cingulum","cinguli","i","n","пояс"),
 ("folium","folii","i","n","лист"),("lumbi","lumborum","orum","m","поясница (только мн. ч.)"),("meniscus","menisci","i","m","мениск"),
 ("mentum","menti","i","n","подбородок"),("mesenterium","mesenterii","i","n","брыжейка"),("olecranon","olecrani","i","n","локтевой отросток"),
 ("thalamus","thalami","i","m","таламус; зрительный бугор")]
XMUS = [("constrictor","констриктор; сжиматель"),("pronator","пронатор; вращающая внутрь"),("sphincter","сфинктер"),("supinator","супинатор")]

# ------------------------------------------------------------ построители
pool, sections = {}, {}
def add_pool(pid, lat, rus, warn=""):
    pool[pid] = {"id": pid, "lat": lat, "rus": rus, "warn": warn, "tokens": []}
    return pid
def dictforms(w, plural_lex=False):
    nom, gf, gs, g, _ = w
    if g in "mfn" and gs not in ("i", "orum"):
        a = [f"{nom}, {gf} {g}", f"{nom}, {gs} {g}", f"{nom}, {gf}", f"{nom}, {gs}"]
    else:
        a = [f"{nom}, {gf} {g}", f"{nom}, {gs} {g}"]
    out = []
    for x in a:
        if x not in out: out.append(x)
    return out
def prompt(txt, hint):
    return f'<div class="prompt"><b style="font-size:1.35rem">{e(txt)}</b></div><div class="hint" style="text-align:center">{e(hint)}</div>'
def table_words(ws):
    rows = "".join(f'<tr><td class="lat" style="text-align:left">{e(w[0])}, {e(w[2])} {w[3]}</td><td>{e(w[1])}</td><td style="text-align:left">{e(w[4])}</td></tr>' for w in ws)
    return f'<table class="kl-t" style="width:100%"><tr><th>Словарная форма</th><th>Gen. Sg.</th><th>Перевод</th></tr>{rows}</table>'
def word_item(sid, w):
    alts = dictforms(w)
    return {"id": f"{sid}-{w[0]}-{w[1]}", "ans": f'{e(w[4])} — <span class="lat">{e(alts[0])}</span>',
            "parse": f'<div>Словарная форма = Nom. Sg. + окончание Gen. Sg. + род. Основа — из Gen. Sg.: <b class="lat">{e(w[1])}</b>.</div>',
            "st": [{"k": "ty", "q": prompt(w[4].split(";")[0], "Словарная форма: Nom., Gen., род (через запятую)"), "a": alts[0], "alts": alts, "lat": True, "h": ""}]}
def intro(title, body):
    return {"th": True, "intro": f'<span class="badge">{e(title)}</span><div class="kl-th">{body}</div>', "st": []}
def word_lesson(lid, title, ws, head, note=""):
    it = intro(head, f'<p>{note}Выучите список (слово · Gen. Sg. · перевод), затем вспомните словарную форму по-русски.</p>' + table_words(ws))
    it["id"] = lid + "-th"
    return {"id": lid, "title": title, "items": [it] + [word_item(lid, w) for w in ws]}
def word_rows(sid, ws):
    ids = []
    for w in ws:
        alts = dictforms(w)
        rus = w[4].replace(";", ",")
        ru = [w[4], rus] + [x.strip() for x in w[4].split(";")]
        ids.append(add_pool(f"{sid}-{w[0]}-{w[1]}", "|".join(alts), "|".join(dict.fromkeys(ru))))
    return ids

# --- 6: ДЗ 01.12
S6 = "hw0112"
l1 = word_lesson("d6-l1", "Слова 1–12", M[:12], "ДЗ 01.12 · III скл., м. р.", "")
l2 = word_lesson("d6-l2", "Слова 13–23", M[12:], "ДЗ 01.12 · III скл., м. р.", "")
mus_th = intro("ДЗ 01.12 · мышцы", '<p>Название мышцы по функции = <b>musculus</b> + существительное III скл. м. р. (обычно на <b>-or</b>, Gen. <b>-oris</b>; <b>masseter</b> — Gen. <b>-eris</b>). Род, число и падеж у них совпадают. Орган после них — в Gen.</p>'
  '<table class="kl-t" style="width:100%"><tr><th>Nom.</th><th>Gen. Sg.</th><th>Перевод</th></tr>' + "".join(
  f'<tr><td class="lat" style="text-align:left">musculus {m}</td><td class="lat">musculi {m}{"is" if m=="masseter" else "is"}</td><td style="text-align:left">{e(r)}</td></tr>' for m, r in MUS).replace("masseteris","masseteris") + '</table>')
mus_th["id"] = "d6-l3-th"
def mus_gen(m): return f"musculi {m}is" if m == "masseter" else f"musculi {m}is"
# masseter: Gen. masseteris, other -oris
def mus_gen(m): return "musculi masseteris" if m == "masseter" else f"musculi {m[:-2]}oris" if m.endswith("or") else f"musculi {m}is"
mus_th["intro"] = mus_th["intro"]  # таблица пересобирается ниже
mus_th["intro"] = ('<span class="badge">ДЗ 01.12 · мышцы</span><div class="kl-th"><p>Название мышцы по функции = <b>musculus</b> + существительное III скл. м. р. (обычно на <b>-or</b>, Gen. <b>-oris</b>; <b>masseter</b> — Gen. <b>-eris</b>). Род, число и падеж у них совпадают. Орган после них — в Gen.</p>'
  '<table class="kl-t" style="width:100%"><tr><th>Nom.</th><th>Gen. Sg.</th><th>Перевод</th></tr>' + "".join(
  f'<tr><td class="lat" style="text-align:left">musculus {m}</td><td class="lat">{mus_gen(m)}</td><td style="text-align:left">{e(r)}</td></tr>' for m, r in MUS) + '</table></div>')
mus_items = [mus_th]
for m, r in MUS:
    mus_items.append({"id": f"d6-mus-{m}", "ans": f'{e(r)} — <span class="lat">musculus {m}</span>', "parse": "",
      "st": [{"k": "ty", "q": prompt(r, "Nom. Sg.: musculus + название функции"), "a": f"musculus {m}", "alts": [f"musculus {m}", f"m. {m}"], "lat": True, "h": ""},
             {"k": "ty", "q": prompt(f"{r} — Gen. Sg.", "Gen. Sg. обоих слов"), "a": mus_gen(m), "alts": [mus_gen(m)], "lat": True, "h": ""}]})
rows6 = word_rows(S6, M)
for m, r in MUS:
    rows6.append(add_pool(f"{S6}-mus-{m}", f"musculus {m}|m. {m}", r + ("|" + r.replace("мышца ", "") if r.startswith("мышца") else "")))
sections["6"] = {"id": "d6", "title": "ДЗ 01.12 · III склонение, м. р. и мышцы", "hint": "Список слов и мышц из ДЗ на 01.12 (слова — по минимуму преподавателя). ⚠ Исходный файл «ДЗ на 01.12» заново не открывался: список взят из конспекта по ДЗ.", "pids": rows6,
  "lessons": [l1, l2, {"id": "d6-l3", "title": "Мышцы", "items": mus_items}], "warnN": 0, "words": True}

# --- 7: ДЗ 08.12 слова
S7 = "hw0812w"
sections["7"] = {"id": "d7", "title": "ДЗ 08.12 · III склонение, ж. и ср. р.", "hint": "«Выучить слова женского и среднего рода, опять будет опрос» (д.з. на 8 декабря). Слова — в словарной форме: Nom. + Gen. + род.",
  "pids": word_rows(S7, F) + word_rows(S7, N),
  "lessons": [word_lesson("d7-l1", "Ж. р.: 1–9", F[:9], "ДЗ 08.12 · ж. р."), word_lesson("d7-l2", "Ж. р.: 10–18", F[9:], "ДЗ 08.12 · ж. р."),
              word_lesson("d7-l3", "Ср. р.: 1–14", N, "ДЗ 08.12 · ср. р.", "<b>os, oris</b> — рот, <b>os, ossis</b> — кость: два разных слова. ")], "warnN": 0, "words": True}

# --- 8: сокращения и приставки
S8 = "hw0812a"
ab_th = intro("ДЗ 08.12 · сокращения", '<p>Сокращение пишут с точкой; мн. ч. — удвоением последней буквы: <b>a. — aa.</b>, <b>m. — mm.</b> Выпишите в тетрадь.</p><table class="kl-t" style="width:100%"><tr><th>Ед.</th><th>Мн.</th><th>Перевод</th></tr>' +
  "".join(f'<tr><td class="lat" style="text-align:left">{e(a)} — {e(la)}</td><td class="lat" style="text-align:left">{e(b)}{" — "+e(lb) if b else ""}</td><td style="text-align:left">{e(r)}</td></tr>' for a,b,la,lb,r in ABBR) + '</table>')
ab_th["id"] = "d8-l1-th"
ab_items = [ab_th]
for a, b, la, lb, r in ABBR:
    st = [{"k": "ty", "q": prompt(a, f"Как расшифровывается? ({r})"), "a": la, "alts": [la], "lat": True, "h": ""}]
    if b:
        opts = [lb, la, lb + "um" if not lb.endswith("a") else lb + "rum", "nervus" if la != "nervus" else "musculus"]
        opts = list(dict.fromkeys(opts))[:4]
        st.append({"k": "ch", "q": f'«{e(b)}» — мн. ч. Расшифровка?', "a": [lb], "o": opts, "h": f"{a} → {b}: удвоенная последняя буква", "lat": True})
    ab_items.append({"id": f"d8-ab-{la}", "ans": f'<span class="lat">{e(a)}</span> — {e(la)} ({e(r)})', "parse": "", "st": st})
pr_th = intro("ДЗ 08.12 · приставки", '<p>Запомните значение приставок:</p><table class="kl-t" style="width:100%"><tr><th>Приставка</th><th>Значение</th></tr>' +
  "".join(f'<tr><td class="lat" style="text-align:left">{e(", ".join(p))}</td><td style="text-align:left">{e(r)}</td></tr>' for p, r in PREF) +
  '</table><p>⚠ Примеры к <b>exo-</b> в материалах не найдены (в ДЗ приставка названа вместе с <b>extra-</b>).</p>')
pr_th["id"] = "d8-l2-th"
allp = [x for p, _ in PREF for x in p]
pr_items = [pr_th]
for p, r in PREF:
    others = [x for x in allp if x not in p]
    import random; random.Random(7).shuffle(others)
    pr_items.append({"id": f"d8-pf-{p[0]}", "ans": f'<span class="lat">{e(", ".join(p))}-</span> — {e(r)}', "parse": "",
      "st": [{"k": "ch", "q": f'Приставка «<span class="lat">{e(p[0])}-</span>» значит…', "a": [r], "o": [r] + [rr for pp, rr in PREF if pp != p][:3], "h": "", "lat": False},
             {"k": "ch", "q": f'Какая приставка значит «{e(r)}»?', "a": p, "o": (p + others)[:4], "h": "Подходят все приставки из строки списка" if len(p) > 1 else "", "lat": True}]})
rows8 = []
for a, b, la, lb, r in ABBR:
    rows8.append(add_pool(f"{S8}-ab-{la}", f"{a}|{la}", f"{la} ({r})|{la}"))
for p, r in PREF:
    rows8.append(add_pool(f"{S8}-pf-{p[0]}", "|".join(p), r))
sections["8"] = {"id": "d8", "title": "ДЗ 08.12 · сокращения и приставки", "hint": "Из д.з. на 8 декабря: «Выписать в тетрадь примеры сокращений…» и «Запомните значение следующих приставок».", "pids": rows8,
  "lessons": [{"id": "d8-l1", "title": "Сокращения", "items": ab_items}, {"id": "d8-l2", "title": "Приставки", "items": pr_items}], "warnN": 0, "words": True,
  "sheetNote": "В строках приставок достаточно любой из перечисленных приставок."}
# для листа лат→рус сокращений нужен «ключ» – в лат пишется сокращение, в рус – расшифровка (см. ru alt).

# --- 9: словосочетания
S9 = "hw-ph"
th9 = intro("ДЗ 08.12 · Nom. Sg. и Gen. Sg.", '<p>Перевод словосочетаний «что? + чего?» в двух падежах. Главное слово стоит первым; зависимое слово («чего?») в обоих случаях в <b>Gen.</b>, а у главного слова меняется падеж. Например: <b class="lat">apex nasi</b> (Nom.) → <b class="lat">apicis nasi</b> (Gen.). Слова — из минимума преподавателя; «внутренняя ось», «кость» — см. ⚠ в разборе.</p>')
th9["id"] = "d9-l1-th"
it9 = [th9]
for rn, rg, ln, lg, wrn in PH08:
    ln_a, lg_a = ln.split("|"), lg.split("|")
    it9.append({"id": f"d9-ph-{ln_a[0].replace(' ','_')}", "ans": f'{e(rn)} — <span class="lat">{e(ln_a[0])}</span>; {e(rg)} — <span class="lat">{e(lg_a[0])}</span>', "parse": (f"<div>{e(wrn)}</div>" if wrn else ""),
      "st": [{"k": "ty", "q": prompt(rn, "Nom. Sg."), "a": ln_a[0], "alts": ln_a, "lat": True, "h": wrn},
             {"k": "ty", "q": prompt(rg, "Gen. Sg."), "a": lg_a[0], "alts": lg_a, "lat": True, "h": wrn}]})
th9b = intro("ДЗ 24.11 · Nom. pl.", '<p>Существительное и согласованное прилагательное ставят в Nom. pl. того же рода. Прилагательные 3 скл. (2 группа): м./ж. р. <b>-es</b>, ср. р. <b>-ia</b>; сравнительная степень ср. р. <b>-a</b> (<b>inferiora</b>).</p>')
th9b["id"] = "d9-l2-th"
it9b = [th9b]
for sg, pl, r in EX1:
    it9b.append({"id": f"d9-pl-{pl.replace(' ','_')}", "ans": f'<span class="lat">{e(sg)}</span> → <span class="lat">{e(pl)}</span> — {e(r)}', "parse": "",
      "st": [{"k": "ty", "q": prompt(sg, "Переведите и образуйте Nom. pl."), "a": pl, "alts": [pl], "lat": True, "h": ""}]})
th9c = intro("ДЗ 24.11 · Nom. sg.", '<p>Дано мн. число — верните ед. число: <b>-es → -is</b> (м./ж. р.), <b>-ia → -e</b> (ср. р.), <b>-iora → -ius</b>.</p>')
th9c["id"] = "d9-l3-th"
it9c = [th9c]
for pl, sg, r in EX2:
    it9c.append({"id": f"d9-sg-{sg.replace(' ','_')}", "ans": f'<span class="lat">{e(pl)}</span> → <span class="lat">{e(sg)}</span> — {e(r)}', "parse": "",
      "st": [{"k": "ty", "q": prompt(pl, "Переведите и образуйте Nom. sg."), "a": sg, "alts": [sg], "lat": True, "h": ""}]})
th9d = intro("ДЗ 24.11 · перевод", '<p>Существительное — первым, прилагательное согласуйте в роде, числе и падеже; «чего?» — в Gen.</p>')
th9d["id"] = "d9-l4-th"
it9d = [th9d]
for r, l in EX3:
    la = l.split("|")
    it9d.append({"id": f"d9-tr-{la[0].replace(' ','_')}", "ans": f'{e(r)} — <span class="lat">{e(la[0])}</span>', "parse": "",
      "st": [{"k": "ty", "q": prompt(r, "Переведите на латынь"), "a": la[0], "alts": la, "lat": True, "h": ""}]})
rows9 = []
for rn, rg, ln, lg, wrn in PH08:
    rows9.append(add_pool(f"{S9}-n-{ln.split('|')[0].replace(' ','_')}", ln, rn, wrn))
    rows9.append(add_pool(f"{S9}-g-{lg.split('|')[0].replace(' ','_')}", lg, rg, wrn))
for sg, pl, r in EX1: rows9.append(add_pool(f"{S9}-pl-{pl.replace(' ','_')}", pl, r))
for pl, sg, r in EX2: rows9.append(add_pool(f"{S9}-sg-{sg.replace(' ','_')}", sg, r))
for r, l in EX3: rows9.append(add_pool(f"{S9}-tr-{l.split('|')[0].replace(' ','_')}", l, r))
sections["9"] = {"id": "d9", "title": "ДЗ 24.11 и 08.12 · словосочетания", "hint": "«На следующем занятии — самостоятельное задание на перевод словосочетаний, можно пользоваться тетрадями» (д.з. на 8 декабря) + упражнения из д.з. на 24.11.", "pids": rows9,
  "lessons": [{"id": "d9-l1", "title": "08.12: Nom. и Gen.", "items": it9}, {"id": "d9-l2", "title": "24.11: Nom. pl.", "items": it9b},
              {"id": "d9-l3", "title": "24.11: Nom. sg.", "items": it9c}, {"id": "d9-l4", "title": "24.11: перевод", "items": it9d}], "warnN": sum(1 for x in PH08 if x[4]), "words": False}

# --- 10: ⚠ ТУИС
S10 = "hw-tuis"
rows10 = word_rows(S10, X3) + word_rows(S10, X2)
for m, r in XMUS: rows10.append(add_pool(f"{S10}-mus-{m}", f"musculus {m}|m. {m}", r))
x_mus_items = []
for m, r in XMUS:
    x_mus_items.append({"id": f"d10-mus-{m}", "ans": f'{e(r)} — <span class="lat">musculus {m}</span>', "parse": "", "st": [{"k": "ty", "q": prompt(r, "Nom. Sg.: musculus + функция"), "a": f"musculus {m}", "alts": [f"musculus {m}", f"m. {m}"], "lat": True, "h": ""}]})
th10c = intro("⚠ Список ТУИС · мышцы", '<p>В списке «3 склонение – сущ.» (ТУИС) есть ещё: ' + ", ".join(f"<b>m. {m}</b> — {e(r)}" for m, r in XMUS) + '.</p>')
th10c["id"] = "d10-l3-th"
sections["10"] = {"id": "d10", "title": "⚠ Из списков ТУИС (не в минимуме)", "hint": "⚠ Слова из списков преподавателя в ТУИС («2 склонение – сущ.», «3 склонение – сущ.»), которых нет в «лексическом минимуме для медиков» и которые не задавались в ДЗ 24.11–08.12. Выучить — если спросит на КР; проверьте у преподавателя. В ТУИС написано «ungius» — это опечатка, верно <b>unguis, is m</b>.",
  "pids": rows10,
  "lessons": [word_lesson("d10-l1", "III скл.", X3, "⚠ ТУИС · III скл."), word_lesson("d10-l2", "II скл.", X2, "⚠ ТУИС · II скл.", "<b>lumbi, orum m</b> — только мн. ч. "),
              {"id": "d10-l3", "title": "Мышцы", "items": [th10c] + x_mus_items}], "warnN": 0, "words": True}

# ------------------------------------------------------------ вшиваем в index.html
if "const HW_IDS" in s:
    raise SystemExit("already applied")
# DP_POOL / DP_DATA
a = s.index("const DP_POOL = "); b = s.index("\n", a)
P0 = json.loads(s[a + len("const DP_POOL = "):b].rstrip(";"))
c = s.index("const DP_DATA = "); d = s.index("\n", c)
D0 = json.loads(s[c + len("const DP_DATA = "):d].rstrip(";"))
for k, v in pool.items():
    assert k not in P0, k
    P0[k] = v
for k, v in sections.items():
    D0[k] = v
# убираем устаревшее ⚠ про larynx (род исправлен в карточках на m)
old_warn = "⚠ В минимуме «larynx, yngis m»; в карточках игры это слово записано как ж. р. (f). Берём род из минимума (m)."
n_old = 0
for v in P0.values():
    if v.get("warn") == old_warn: v["warn"] = ""; n_old += 1
if "3" in D0 and D0["3"].get("warnN", 0) >= n_old: D0["3"]["warnN"] -= n_old
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
s = s[:a] + "const DP_POOL = " + dump(P0) + ";\nconst DP_DATA = " + dump(D0) + ";\n" + s[s.index("\n", d) + 1:]

def one(old, new, label, count=1):
    global s
    n = s.count(old)
    if n != count: raise SystemExit(f"{label}: expected {count}, got {n}")
    s = s.replace(old, new)
# UNITS: larynx → m (id прогресса сохраняем), + diaphragma
one('["larynx, ngis f", "гортань"]', '["larynx, ngis m", "гортань", "⚠ род по минимуму преподавателя: m (раньше в карточке было f)"]', "larynx")
one('["zygoma, atis n", "скула"]]', '["zygoma, atis n", "скула"], ["diaphragma, atis n", "диафрагма", "из д.з. на 8 декабря (в минимуме нет)"]]', "diaphragma")
one('const w = { id: u.id + ":" + lat.replace(/\\s+/g, " "), lat,', 'const w = { id: (HW_IDS[u.id + ":" + lat.replace(/\\s+/g, " ")] || (u.id + ":" + lat.replace(/\\s+/g, " "))), lat,', "w.id")
one('const WORDS = [];\n', 'const HW_IDS = { "u3:larynx, ngis m": "u3:larynx, ngis f" }; // прогресс слова не теряем после правки рода\nconst WORDS = [];\n', "HW_IDS")
# dpDiagnose для строк без разбора
one('  const alts = s.alts || [s.a];\n  if (dpTyOk(s, val)) return "";\n', '  const alts = s.alts || [s.a];\n  if (dpTyOk(s, val)) return "";\n  if (!(s.tokens || []).length) return `Нужно: <span class="lat">${esc(alts.join(" / "))}</span>`;\n', "diagnose")
# заголовки меню и подписи
one('<h2 class="ft-h">${esc(U.title)} · Словосочетания</h2>', '<h2 class="ft-h">${esc(U.title)}${U.words === undefined ? " · Словосочетания" : ""}</h2>', "menu-title")
# подпись строк в карточке «Лист» (только в dpMenu)
i0 = s.index("function dpMenu(d) {"); i1 = s.index("function dpMakeTrain", i0)
seg = s[i0:i1]
seg = seg.replace('${U.phrases.length} ${plural(U.phrases.length, "словосочетание", "словосочетания", "словосочетаний")}. Заполните', '${U.phrases.length} ${U.words ? plural(U.phrases.length, "строка", "строки", "строк") : plural(U.phrases.length, "словосочетание", "словосочетания", "словосочетаний")}. Заполните')
s = s[:i0] + seg + s[i1:]
# кнопки на главной
one('  let h = `<div class="home"><div class="side">\n    <h2 class="sec">Сегодня</h2>', '  let h = `<div class="home"><div class="side">\n    ${dpHwBox()}\n    <h2 class="sec">Сегодня</h2>', "home-box")
box_js = '''
/* ---------- ДЗ Провоторовой (24.11 · 01.12 · 08.12): разделы 6–10 на главной ---------- */
function dpHwBox() {
  const st = dpGet(), sc = x => x ? `${x.ok}/${x.n}` : "—";
  const rows = [6, 7, 8, 9, 10].map(d => {
    const U = dpUnit(d); if (!U) return "";
    const L = U.lessons, nd = L.filter(l => st.l[l.id]).length, tr = st.l[U.id + "-tr"], br = st.best[d + "-rl"], bl = st.best[d + "-lr"];
    return `<div class="ph-box" style="margin-top:8px"><div style="font-weight:650;font-size:.9rem">${esc(U.title)}</div>
      <div class="muted" style="font-size:.74rem;margin:2px 0 6px">${U.phrases.length} ${U.words ? "строк" : "словосочетаний"}${U.warnN ? ` · ⚠ ${U.warnN}` : ""}</div>
      <div class="kl-steps" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px">
        <button class="btn ghost sm" data-dp="${d},lesson">① Урок<br><small>${nd}/${L.length}${nd === L.length ? " ✓" : ""}</small></button>
        <button class="btn ghost sm" data-dp="${d},train">② Тренировка<br><small>${tr ? "×" + tr.n : "—"}</small></button>
        <button class="btn ghost sm" data-dp="${d},sheet">③ Лист<br><small>${sc(br)} · ${sc(bl)}</small></button></div></div>`;
  }).join("");
  return `<div class="card" id="hwBox"><h2 class="sec" style="margin-top:0">📝 ДЗ Провоторовой · к КР 22.12</h2><div class="muted" style="font-size:.78rem">Что задавали: 24.11, 01.12, 08.12. Сначала список для заучивания, потом тренировка и лист.</div>${rows}</div>`;
}
'''
one('/* ---------- dictionary tab ---------- */', box_js + '\n/* ---------- dictionary tab ---------- */', "box-js")
one('if (ph >= 1 && ph <= 5) startDp(ph, "lesson");', 'if (ph >= 1 && ph <= 10) startDp(ph, "lesson");', "deeplink")
s = s.replace("const HW_IDS", "const HW_IDS", 1)
P.write_text(s, encoding="utf-8")
sw = ROOT / "sw.js"; t = sw.read_text(encoding="utf-8")
t2 = re.sub(r'const VERSION = "[^"]+";', 'const VERSION = "v16-hw-provotorova-2026-12-11";', t, count=1); sw.write_text(t2, encoding="utf-8")
print("ok", len(pool), "pool rows;", {k: len(v["pids"]) for k, v in sections.items()}, "warns cleared", n_old)
