// 4в. Мышцы по функции (пособие Провоторовой, с. 44–45, 49–50, 55, 58, 62, 68–69). [Nom., Gen., значение — лексический минимум «Функции мышц», с. 50]
const KL_MUS_FN = [["abductor", "abductoris", "мышца отводящая"], ["adductor", "adductoris", "мышца приводящая"], ["buccinator", "buccinatoris", "мышца щёчная"],
  ["constrictor", "constrictoris", "мышца сжимающая, констриктор (сжиматель)"], ["corrugator", "corrugatoris", "мышца сморщивающая"], ["depressor", "depressoris", "мышца опускающая"],
  ["dilatator", "dilatatoris", "мышца расширяющая"], ["extensor", "extensoris", "мышца разгибающая, разгибатель"], ["flexor", "flexoris", "мышца сгибающая, сгибатель"],
  ["levator", "levatoris", "мышца поднимающая"], ["masseter", "masseteris", "мышца жевательная"], ["pronator", "pronatoris", "пронатор (вращающая внутрь)"],
  ["rotator", "rotatoris", "мышца вращающая"], ["sphincter", "sphincteris", "сфинктер"], ["supinator", "supinatoris", "супинатор (вращающая наружу)"], ["tensor", "tensoris", "мышца напрягающая"]];
// разборы: [id, латынь (| — допустимые варианты), перевод, страница, строки разбора, примечание]
const KL_MUS_EX = [
  ["rc", "musculus rotator cervicis", "вращатель шеи", 45, [
    "<span class='lat'>musculus</span> — musculus, i m, Nom. Sg. (мышца)", "<span class='lat'>rotator</span> — функция: rotator, oris m (3 скл.), Nom. Sg. — как у musculus",
    "<span class='lat'>cervicis</span> — cervix, icis f, <b>Gen. Sg.</b> («чего?» — несогласованное определение)"], "Пример из пособия, с. 45. Перевод: функция → Gen.-слово."],
  ["ap", "musculus abductor pollicis", "мышца, отводящая большой палец кисти", 45, [
    "<span class='lat'>musculus</span> — Nom. Sg.", "<span class='lat'>abductor</span> — ab- (удаление) + duco «вести»; abductor, oris m, Nom. Sg. — как у musculus (с. 50, 62)",
    "<span class='lat'>pollicis</span> — pollex, icis m, <b>Gen. Sg.</b>"], "Пример из пособия, с. 45. ⚠ род слова pollex: m (с. 46, 49), но в приложении (с. 84, 89) напечатано f."],
  ["lcb", "musculi levatores costarum breves", "короткие мышцы, поднимающие рёбра", 45, [
    "<span class='lat'>musculi</span> — Nom. <b>Pl.</b>", "<span class='lat'>levatores</span> — levator, oris m, Nom. <b>Pl.</b> (-es) — число и падеж как у musculi",
    "<span class='lat'>costarum</span> — costa, ae f, Gen. Pl.", "<span class='lat'>breves</span> — brevis, e, Nom. Pl. m: согласуется с levatores, стоит <b>последним</b>"],
    "Пример из пособия, с. 45; в сокращённом виде mm. levatores costarum breves — с. 69."],
  ["lps", "musculus levator palpebrae superioris", "мышца, поднимающая верхнее веко", 49, [
    "<span class='lat'>musculus levator</span> — Nom. Sg. (мышца поднимающая)", "<span class='lat'>palpebrae</span> — palpebra, ae f, <b>Gen. Sg.</b> («чего?»)",
    "<span class='lat'>superioris</span> — superior, ius, <b>Gen. Sg.</b> f: согласуется с palpebrae, а не с musculus"],
    "Упражнение на с. 49. Правило: прилагательное в Gen. относится ко второму существительному (ТУИС «Структура словосочетаний»). Перевод по правилу — в пособии он не дан."],
  ["sani", "musculus sphincter ani externus|m. sphincter ani externus", "наружный сфинктер заднего прохода", 68, [
    "<span class='lat'>musculus sphincter</span> — Nom. Sg. (sphincter, eris m; Gen. sphincteris, с. 50)", "<span class='lat'>ani</span> — anus, i m, <b>Gen. Sg.</b> («чего?»)",
    "<span class='lat'>externus</span> — externus, a, um, <b>Nom.</b> Sg. m: согласуется с musculus sphincter, стоит последним"],
    "Упр. 1, с. 68 (сокращения): m. sphincter ani externus. Перевод по правилу; слово anus, i m — словарь Stepik (урок 11.2)."],
  ["sdp", "musculus sphincter ductus pancreatici", "сфинктер панкреатического протока", 55, [
    "<span class='lat'>musculus sphincter</span> — Nom. Sg.", "<span class='lat'>ductus</span> — ductus, us m (4 скл.), <b>Gen. Sg.</b> (форма та же: ductus)",
    "<span class='lat'>pancreatici</span> — pancreaticus, a, um, <b>Gen. Sg.</b> m: согласуется с ductus"], "Упр. 8 (грамматический разбор), с. 55. Перевод по правилу."],
  ["lgt", "musculus levator glandulae thyroideae|m. levator gl. thyroideae|m. levator glandulae thyroideae|musculus levator gl. thyroideae", "мышца, поднимающая щитовидную железу", 68, [
    "<span class='lat'>musculus levator</span> — Nom. Sg.", "<span class='lat'>glandulae</span> — glandula, ae f, <b>Gen. Sg.</b> (gl. — сокращение, с. 68)",
    "<span class='lat'>thyroideae</span> — thyroideus, a, um, Gen. Sg. f: согласуется с glandulae"], "Упр. 1, с. 68 (сокращения): m. levator gl. thyroideae. Перевод по правилу."],
  ["eag", "musculi extensores articulationum genuum", "мышцы-разгибатели коленных суставов", 55, [
    "<span class='lat'>musculi extensores</span> — Nom. <b>Pl.</b> (extensor → extensores)", "<span class='lat'>articulationum</span> — articulatio, onis f, Gen. Pl.",
    "<span class='lat'>genuum</span> — genu, us n, Gen. Pl. (4 скл., -uum)"], "Упр. 8 (грамматический разбор), с. 55. Перевод по правилу."],
  ["cap", "caput musculi adductoris pollicis obliquum", "косая головка мышцы, приводящей большой палец", 49, [
    "<span class='lat'>caput</span> — caput, itis n, Nom. Sg. — <b>главное слово</b>", "<span class='lat'>musculi adductoris</span> — здесь и мышца, и функция в <b>Gen. Sg.</b>: musculi adductoris",
    "<span class='lat'>pollicis</span> — Gen. Sg.", "<span class='lat'>obliquum</span> — obliquus, a, um, Nom. Sg. n: согласуется с caput, а не с musculi"],
    "Упражнение на с. 49. Когда вся мышца — зависимое слово, и musculus, и функция ставятся в Gen. Перевод по правилу."],
  ["vtf", "vagina tendinis musculi flexoris", "влагалище сухожилия мышцы-сгибателя", 48, [
    "<span class='lat'>vagina</span> — vagina, ae f, Nom. Sg. — главное слово", "<span class='lat'>tendinis</span> — tendo, inis m, Gen. Sg.",
    "<span class='lat'>musculi flexoris</span> — Gen. Sg. оба слова (flexor → flexoris)"], "Упражнение на с. 48. Перевод по правилу."]];
const KL_MUS_TRAP = ["trap", "musculus depressor supercilii", "мышца, опускающая бровь", 49];
