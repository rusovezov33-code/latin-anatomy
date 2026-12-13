/* Латинское ударение + русская транскрипция для озвучки.
   Источник правил — пособие Провоторовой (тема 1: «Ударение», суффиксы с. 8–9, ТУИС «Ударение», «Суффиксы»);
   долгота гласных — словарь курса Stepik/Провоторова (знаки ā ă в tools/accent_marks.json). */
(function (root) {
  "use strict";
  var MARK_BASE = { "ā": "a", "ē": "e", "ī": "i", "ō": "o", "ū": "u", "ȳ": "y", "ă": "a", "ĕ": "e", "ĭ": "i", "ŏ": "o", "ŭ": "u" };
  var LONGM = "āēīōūȳ", SHORTM = "ăĕĭŏŭ";
  var ACUTE = { a: "á", e: "é", i: "í", o: "ó", u: "ú", y: "ý" };
  var STOPS = { b: 1, c: 1, d: 1, g: 1, p: 1, t: 1, ch: 1, ph: 1, th: 1 };
  var MARKS = {}; // base word -> [marked forms]; filled by setMarks()
  var OVERRIDE = {}; // base word -> { s: "penult"|"ante", why: "..." } — ручные решения (всегда ⚠)
  function setMarks(m) { MARKS = m || {}; }
  function setOverrides(o) { OVERRIDE = o || {}; }

  function clean(s) { return String(s).toLowerCase().normalize("NFC").replace(/æ/g, "ae").replace(/œ/g, "oe"); }
  function stripMarks(s) { return s.replace(/[āēīōūȳăĕĭŏŭ]/g, function (c) { return MARK_BASE[c]; }); }

  /* разбор слова на единицы: V (гласный/дифтонг) и C (согласный/диграф) */
  function parse(raw) {
    var w = stripMarks(clean(raw)).replace(/[^a-z]/g, "");
    var u = [], i = 0, n = w.length;
    function isV(c) { return "aeiouy".indexOf(c) >= 0; }
    while (i < n) {
      var c = w[i], d = w.substr(i, 2), nx = w[i + 1];
      if (c === "q" && nx === "u") { u.push({ k: "C", t: "qu", i: i, wt: 1 }); i += 2; continue; }
      if (c === "g" && nx === "u" && i > 0 && w[i - 1] === "n" && i + 2 < n && isV(w[i + 2])) { u.push({ k: "C", t: "gu", i: i, wt: 1 }); i += 2; continue; }
      if (d === "ch" || d === "ph" || d === "th" || d === "rh") { u.push({ k: "C", t: d, i: i, wt: 1 }); i += 2; continue; }
      if (c === "x" || c === "z") { u.push({ k: "C", t: c, i: i, wt: 2 }); i++; continue; }
      if (c === "h") { u.push({ k: "C", t: "h", i: i, wt: 0 }); i++; continue; }
      if (c === "j" || (c === "i" && i === 0 && nx && isV(nx))) { u.push({ k: "C", t: c, i: i, wt: 1 }); i++; continue; }
      if (isV(c)) {
        var diph = d === "ae" || d === "oe" || d === "au" || (d === "eu" && !/^eu(s|m)?$/.test(w.slice(i)));
        // «-eus/-eum» (-e-us, -e-um) — не дифтонг; «eu» в греческих корнях (pleura, neuro) — дифтонг
        if (d === "eu" && /^eu(s|m)$/.test(w.slice(i))) diph = false;
        if (diph) { u.push({ k: "V", t: d, i: i, diph: true }); i += 2; } else { u.push({ k: "V", t: c, i: i, diph: false }); i++; }
        continue;
      }
      u.push({ k: "C", t: c, i: i, wt: 1 }); i++;
    }
    return { w: w, u: u, nuc: u.map(function (x, j) { return x.k === "V" ? j : -1; }).filter(function (j) { return j >= 0; }) };
  }

  /* долгота гласной в позиции pi (индекс в слове) по знакам курса: 'L' | 'S' | null | 'X' (формы противоречат) */
  function courseQuant(base, charIdx) {
    var forms = MARKS[base]; if (!forms) return null;
    var got = {};
    forms.forEach(function (f) {
      f = f.normalize("NFC");
      if (stripMarks(f).length !== base.length) return;
      var ch = f[charIdx];
      if (LONGM.indexOf(ch) >= 0) got.L = 1; else if (SHORTM.indexOf(ch) >= 0) got.S = 1;
    });
    if (got.L && got.S) return "X";
    return got.L ? "L" : got.S ? "S" : null;
  }

  /* суффиксные правила пособия (с. 8–9; ТУИС «Суффиксы»): [regexp, 'L'|'S', описание, adjOnly] */
  var SUFFIX = [
    [/ur(a)$/, "L", "-ūr-(a) долгий"],
    [/(cul|ul|ol)(us|um|a|i)$/, "S", "-ul-/-cul-/-ol- краткие"],
    [/os(us|um|a)$/, "L", "-ōs- долгий"],
    [/in(us|um|a)$/, "L", "-īn- долгий", true],
    [/at(us|um|a)$/, "L", "-āt- долгий", true],
    [/al(is|e)$/, "L", "-āl- долгий"],
    [/ar(is|e)$/, "L", "-ār- долгий"],
    [/ic(us|um|a)$/, "S", "-ĭc- краткий"],
    [/itas$/, "S", "-ĭtas краткий (пособие: Tuberosĭtas)"]
  ];

  function stressInfo(raw, adj) {
    var P = parse(raw), r = stressRaw(P, adj);
    r.ci = r.idx >= 0 ? P.u[r.idx].i : -1; // idx — номер единицы-гласной, ci — позиция буквы в слове
    return r;
  }
  function stressRaw(P, adj) {
    var n = P.nuc.length, base = P.w;
    if (n === 0) return { idx: -1, basis: "none", why: "" };
    if (n === 1) return { idx: P.nuc[0], basis: "mono", why: "односложное" };
    if (n === 2) return { idx: P.nuc[0], basis: "di", why: "двусложное: на 1-й слог" };
    var pn = P.nuc[n - 2], ante = P.nuc[n - 3];
    var pu = P.u[pn];
    var between = P.u.slice(pn + 1, P.nuc[n - 1]);
    var o = OVERRIDE[base];
    if (o) return { idx: o.s === "penult" ? pn : ante, basis: "override", why: o.why, warn: true };
    if (pu.diph) return { idx: pn, basis: "rule", why: "дифтонг" };
    var w = between.reduce(function (a, x) { return a + x.wt; }, 0);
    var onlyCons = between.filter(function (x) { return x.wt > 0; });
    if (between.length === 0 || onlyCons.length === 0) {
      var qh = courseQuant(base, pu.i); // греческое -ē- (pharyngēus) долгое, латинское -ĕ- краткое: знак из словаря курса
      if (qh === "L") return { idx: pn, basis: "course", why: "долгая по словарю курса (знак ē), несмотря на гласную после" };
      if (qh === "S") return { idx: ante, basis: "course", why: "краткая по словарю курса (знак ĕ)" };
      return { idx: ante, basis: "rule", why: "гласная перед гласной краткая" };
    }
    if (onlyCons.length === 2 && STOPS[onlyCons[0].t] && /^[lr]$/.test(onlyCons[1].t) && onlyCons[0].wt === 1) return { idx: ante, basis: "rule", why: "muta cum liquida (пособие: «почти всегда» краткая)", mcl: true, warn: base !== "vertebra" };
    if (w >= 2) return { idx: pn, basis: "rule", why: "гласная перед двумя согласными/x/z долгая" };
    // одна согласная: долгота «проверяется по словарю» → знаки курса, затем суффиксы
    var q = courseQuant(base, pu.i);
    if (q === "L") return { idx: pn, basis: "course", why: "долгая по словарю курса (знак ā)" };
    if (q === "S") return { idx: ante, basis: "course", why: "краткая по словарю курса (знак ă)" };
    var conflict = q === "X";
    for (var k = 0; k < SUFFIX.length; k++) {
      var s = SUFFIX[k]; if (s[3] && !adj) continue;
      if (s[0].test(base)) return { idx: s[1] === "L" ? pn : ante, basis: "suffix", why: s[2] + (conflict ? "; ⚠ знаки в курсе противоречат (ĭ и ī)" : ""), warn: conflict };
    }
    return { idx: ante, basis: "unknown", why: "долгота предпоследнего слога не подтверждена", warn: true, q: q };
  }

  function accentWord(raw, adj) {
    var P = parse(raw), si = stressInfo(raw, adj);
    var out = "", k;
    var src = clean(raw);
    // строим строку с акутом на исходных буквах (знаки долготы убираем)
    var base = stripMarks(src).replace(/[^a-z]/g, "");
    var pos = si.ci;
    var s = "";
    for (k = 0; k < base.length; k++) {
      var ch = base[k];
      s += (k === pos && ACUTE[ch]) ? ACUTE[ch] : ch;
    }
    return s;
  }


  /* ---------- русская транскрипция ---------- */
  function ruWord(raw, adj) {
    var P = parse(raw), si = stressInfo(raw, adj), u = P.u, out = "", i, cur;
    var greek = /ph|th|ch|rh|y|sma$/.test(P.w);
    function isVU(x) { return x && x.k === "V"; }
    var AC = "\u0301";
    function vowelRu(x, j) {
      var t = x.t;
      if (t === "ae" || t === "oe") return "э";
      if (t === "au") return "ау";
      if (t === "eu") return "эу";
      if (t === "a") return "а"; if (t === "o") return "о"; if (t === "u") return "у";
      if (t === "i" || t === "y") return "и";
      if (t === "e") return j === 0 ? "э" : "е";
      return t;
    }
    for (i = 0; i < u.length; i++) {
      var x = u[i], nx = u[i + 1], pv = u[i - 1], r = "";
      if (x.k === "V") {
        r = vowelRu(x, i);
      } else {
        var t = x.t;
        switch (t) {
          case "qu": r = "кв"; break;
          case "gu": r = "гв"; break;
          case "ch": r = "х"; break; case "ph": r = "ф"; break; case "th": r = "т"; break; case "rh": r = "р"; break;
          case "x": r = "кс"; break; case "z": r = "з"; break; case "h": r = "х"; break;
          case "j": case "i": // согласное i/j
            if (i === 0 && nx && isVU(nx)) { // jugularis → югуля́рис
              var vt = nx.t;
              r = vt === "a" ? "я" : vt === "u" ? "ю" : vt === "e" ? "е" : vt === "o" ? "йо" : "й" + vowelRu(nx, i + 1);
              if (si.ci === nx.i) r = r[0] + AC + r.slice(1);
              out += r; i++; continue;
            }
            r = "й"; break;
          case "c": {
            var nn = nx && (nx.k === "V" ? nx.t : nx.t[0]);
            r = (nx && nx.k === "V" && /^(e|i|y|ae|oe)$/.test(nx.t)) ? "ц" : "к";
            break;
          }
          case "s": {
            var prevV = pv && isVU(pv), nextV = nx && isVU(nx);
            if (prevV && nextV) r = "з";
            else if (prevV && nx && (nx.t === "m" || nx.t === "n") && greek) r = "з";
            else r = "с";
            break;
          }
          case "t": {
            var nn2 = u[i + 2];
            if (nx && nx.k === "V" && nx.t === "i" && nn2 && isVU(nn2) && !(pv && (pv.t === "s" || pv.t === "x" || pv.t === "t"))) r = "ц"; else r = "т";
            break;
          }
          case "l": {
            if (nx && nx.k === "V") {
              if (nx.t === "u" && !(pv && pv.t === "l")) { // lu → лю (musculus → мускулюс)
                var rr = "лю";
                if (si.ci === nx.i) rr = "лю" + AC;
                out += rr; i++; continue;
              }
              if (nx.t === "a" && si.ci === nx.i && pv && pv.k === "V" && pv.t === "u") { // ударное la → ля (jugularis → югуля́рис)
                out += "ля" + AC; i++; continue;
              }
              r = "л";
            } else if (nx && nx.t === "l") r = "л";
            else r = "ль";
            break;
          }
          case "b": r = "б"; break; case "d": r = "д"; break; case "f": r = "ф"; break; case "g": r = "г"; break;
          case "k": r = "к"; break; case "m": r = "м"; break; case "n": r = "н"; break; case "p": r = "п"; break;
          case "r": r = "р"; break; case "v": r = "в"; break; case "w": r = "в"; break;
          default: r = t;
        }
      }
      if (x.k === "V" && si.ci === x.i) r = r[0] + AC + r.slice(1);
      out += r;
    }
    return out;
  }

  function mapWords(str, fn) { return String(str).split(/(\s+)/).map(function (p) { return /^\s*$/.test(p) ? p : fn(p); }).join(""); }
  function strip(p) { return p.replace(/[()]/g, ""); }
  /* adj: слово — прилагательное (суффиксы -īn-/-āt- только у прилагательных) */
  function accentLatin(str, adj) { return mapWords(strip(str), function (p) { return /[a-zæœ]/i.test(p) ? accentWord(p, adj) : p; }); }
  function transcribe(str, adj) { return mapWords(strip(str), function (p) { return /[a-zæœ]/i.test(p) ? ruWord(p, adj) : p; }); }
  function words(str) { return strip(str).split(/\s+/).filter(function (p) { return /[a-zæœ]/i.test(p); }); }
  function infoAll(str, adj) { return words(str).map(function (p) { var si = stressInfo(p, adj); return { w: p, basis: si.basis, why: si.why, warn: !!si.warn }; }); }
  function stripAccents(s) { return String(s).normalize("NFD").replace(/[\u0300-\u036f]/g, "").normalize("NFC"); }

  var API = { setMarks: setMarks, setOverrides: setOverrides, parse: parse, stressInfo: stressInfo, accentLatin: accentLatin, transcribe: transcribe, infoAll: infoAll, stripAccents: stripAccents, courseQuant: courseQuant };
  if (typeof module !== "undefined" && module.exports) module.exports = API; else root.LatAccent = API;
})(typeof window !== "undefined" ? window : globalThis);
