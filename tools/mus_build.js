  // 4в. Мышцы по функции (отдельная кнопка на главной)
  {
    const L = x => '<span class="lat">' + esc(x) + '</span>', B = (t, p) => '<span class="badge">' + t + (p ? " · с. " + p : "") + "</span>";
    const T = (id, badge, ru, body, st) => ({ id, th: 1, intro: badge + '<div class="ru">' + ru + '</div><div class="kl-th">' + body + "</div>", ans: esc(ru), st });
    const t1 = T("mus:t1", B("Теория", "44–45"), "Схема названия мышцы по функции",
      "<p>Название — словосочетание из <b>2 существительных</b>: на <b>первом месте</b> " + L("musculus") + " (мышца), на втором — <b>название функции</b>. Это существительное <b>мужского рода 3 склонения</b> на " + L("-or") + " (Gen. " + L("-oris") + "). Род, число и падеж у обоих слов <b>совпадают</b> (приложение): " + L("musculus rotator") + ", Gen. — " + L("musculi rotatoris") + ".</p>" +
      '<div class="kl-parse"><div><b>①</b> ' + L("musculus") + ' — Nom.</div><div><b>②</b> функция на ' + L("-or") + ' — Nom., как у musculus</div><div><b>③</b> чего? — <b>Gen.</b> (несогласованное определение)</div><div><b>④</b> прилагательное — <b>в конце</b>, согласуется со своим словом</div><div>Пример: ' + L("musculus levator palpebrae superioris") + '</div></div>' +
      "<p>Орган или часть тела, от которых зависит мышца, — <b>несогласованное определение</b>: существительное в <b>Gen.</b> Прилагательное-определение стоит на <b>последнем месте</b> (с. 45): " + L("musculi levatores costarum breves") + ".</p>",
      [klCh("Что стоит на первом месте в названии мышцы по функции?", "musculus", ["функция (-or)", "название органа", "прилагательное"], "Сначала musculus, потом функция (с. 44)", true),
       klCh("Слово-функция (flexor, levator…) — это…", "сущ. m, 3 скл., Gen. -oris", ["сущ. f, 1 скл.", "прилагательное", "сущ. n, 2 скл."], "С. 44–45: сущ. мужского рода 3 склонения"),
       klCh("Орган или часть тела в названии мышцы стоит в…", "Gen. (несогласованное определение)", ["Nom., как musculus", "согласуется с musculus в падеже", "любой форме"], "С. 45: несущ. определение — в Gen."),
       klCh("Где в названии стоит прилагательное-определение?", "на последнем месте", ["сразу после musculus", "перед функцией", "перед musculus"], "С. 45"),
       klCh("Gen. Sg. от <span class='lat'>musculus rotator</span>", "musculi rotatoris", ["musculus rotatoris", "musculi rotator", "musculorum rotatoris"], "Оба слова меняются: musculus → musculi, rotator → rotatoris", true)]);
    const t2 = T("mus:t2", B("Теория", "45; ТУИС"), "С чем согласуется прилагательное и как переводить",
      "<p>Прилагательное согласуется (род, число, падеж) со <b>своим</b> словом: если оно в <b>Nom.</b> — с " + L("musculus") + " и функцией (" + L("musculus sphincter ani externus") + "); если в <b>Gen.</b> — со вторым существительным, стоящим в Gen. (" + L("levator palpebrae superioris") + ": " + L("superioris") + " ↔ " + L("palpebrae") + "). Правило из ТУИС «Структура словосочетаний»: прилагательное в Gen. относится ко второму существительному.</p>" +
      "<p><b>Перевод (с. 45):</b> функция переводится существительным, реже прилагательным или причастием (" + L("abductor pollicis") + " — «мышца, отводящая большой палец»); некоторые названия не переводятся (пронатор, супинатор). Затем — слово в Gen. Если прилагательных несколько — они переводятся <b>в обратном порядке</b> (ТУИС, с. 22).</p>" +
      "<p><b>Обратный перевод (рус. → лат.):</b> сначала " + L("musculus") + ", потом функция, потом Gen., в конце прилагательное. «мышца, поднимающая верхнее веко» → " + L("musculus levator palpebrae superioris") + ".</p>",
      [klCh("С чем согласуется <span class='lat'>superioris</span> в <span class='lat'>musculus levator palpebrae superioris</span>?", "с palpebrae (Gen. Sg. f)", ["с musculus", "с levator", "ни с чем"], "Прилагательное в Gen. — ко второму существительному", false),
       klCh("С чем согласуется <span class='lat'>externus</span> в <span class='lat'>musculus sphincter ani externus</span>?", "с musculus sphincter (Nom. Sg. m)", ["с ani (Gen.)", "с anus", "ни с чем"], "Прилагательное в Nom. — к musculus и функции", false),
       klCh("Перевод: <span class='lat'>musculus abductor pollicis</span>", "мышца, отводящая большой палец кисти", ["большой палец отводящей мышцы", "мышца, приводящая большой палец", "мышца большого пальца"], "С. 45", false),
       klCh("«мышца, поднимающая верхнее веко» — как это по-латыни?", "musculus levator palpebrae superioris", ["musculus palpebrae levator superioris", "levator musculus palpebrae superioris", "musculus levator superioris palpebrae"], "musculus → функция → Gen. → прилагательное", true)]);
    const t3 = T("mus:t3", B("Теория", "58, 62"), "Как образуется слово-функция",
      "<p>От основы глагола образуются существительные (с. 58): <b>действующее лицо или инструмент</b> — " + L("-or") + " (Gen. " + L("-oris") + " m); <b>действие</b> — " + L("-io") + " (Gen. " + L("-onis") + " f); <b>результат действия</b> — " + L("-ura") + " (Gen. " + L("-ae") + " f).</p>" +
      "<p>" + L("flecto, flexi, flexum, flectere") + " (гнуть, сгибать) → " + L("flexor") + " (сгибатель, flexor, ōris m) · " + L("flexio") + " (сгибание) · " + L("flexura") + " (изгиб).</p>" +
      "<p>С приставками (с. 62): " + L("ad-") + " «приближение» + " + L("duco") + " «вести» → " + L("adductor") + " (приводящая мышца); " + L("ab-") + " «удаление» + " + L("duco") + " → " + L("abductor") + " (отводящая мышца).</p>" +
      "<p><b>⚠ Нет в твоих материалах:</b> от каких глаголов образованы pronator, supinator, levator, rotator и остальные слова с. 50, в пособии не сказано — схема та же (глагол + -or), но конкретные глаголы я не привожу. Вставка -t- в adductor/abductor (основа duct-) в пособии тоже не объяснена. ⚠ Слова masseter и sphincter — на -er (Gen. -eris, с. 50).</p>",
      [klCh("Суффикс существительных со значением «действующее лицо, инструмент»", "-or (Gen. -oris m)", ["-io (Gen. -ionis f)", "-ura (Gen. -ae f)", "-men (Gen. -inis n)"], "С. 58: flecto → flexor", true),
       klCh("flecto → «сгибатель»", "flexor", ["flexio", "flexura"], "-or — действующее лицо, инструмент (с. 58)", true),
       klCh("flecto → «сгибание» (действие)", "flexio", ["flexor", "flexura"], "-io — действие (с. 58)", true),
       klCh("flecto → «изгиб» (результат)", "flexura", ["flexor", "flexio"], "-ura — результат действия (с. 58)", true),
       klCh("Приставка <span class='lat'>ad-</span> в <span class='lat'>adductor</span> означает…", "приближение к чему-либо", ["удаление от чего-либо", "вокруг", "между"], "С. 62: ad- — приближение, ab- — удаление", false)]);
    const fx = KL_MUS_FN.map((r, i) => {
      const [w, g, m] = r;
      return { id: "mus:f" + i, p: 50, intro: B("Функция мышцы", "50") + "<div>" + L("musculus " + w) + '</div><div class="ru">' + esc(m) + '</div><div class="gram">Gen. Sg.: ' + L("musculi " + g) + " · " + L(w + ", " + g + " m") + " (3 скл.)</div>",
        ans: L("musculus " + w) + " — " + esc(m),
        st: [klCh('<div class="prompt"><span class="lat big">musculus ' + esc(w) + "</span></div>Значение?", m, klOthers(KL_MUS_FN, r, y => y[2], 3), "С. 50: функции мышц"),
          klCh('<div class="prompt"><span class="big ru">' + esc(m) + "</span></div>Какое название?", "musculus " + w, klOthers(KL_MUS_FN, r, y => "musculus " + y[0], 3), "musculus + функция", true),
          klTy('<div class="prompt"><span class="lat big">musculus ' + esc(w) + '</span></div><div class="hint">Gen. Sg.: musculi …</div>', g, "lat", "Gen. Sg. функции — по таблице с. 50")] };
    });
    const exI = (r, trap) => {
      const [id, lat, rus, p, info, note] = r, lat1 = lat.split("|")[0];
      return { id: "mus:e-" + id, p, intro: B("Разбор", p) + "<div>" + L(lat1) + '</div><div class="ru">' + esc(rus) + '</div><div class="kl-parse">' + info.map(s => "<div>" + s + "</div>").join("") + '</div><div class="nt">' + note + "</div>",
        ans: L(lat1) + " — " + esc(rus),
        st: [klCh('<div class="prompt"><span class="lat big">' + esc(lat1) + "</span></div>Перевод?", rus, klOthers(KL_MUS_EX, r, y => y[2], 3), "Функция → Gen.-слово; прилагательное — по согласованию", false),
          klCh('<div class="prompt"><span class="big ru">' + esc(rus) + "</span></div>Как это по-латыни?", lat1, klOthers(KL_MUS_EX, r, y => y[1].split("|")[0], 3), "musculus → функция → Gen. → прилагательное в конце", true),
          klTy('<div class="prompt"><span class="big ru">' + esc(rus) + '</span></div><div class="hint">Напишите по схеме: musculus + функция + чего? + прилагательное</div>', lat, "lat", "Окончания проверяются строго")] };
    };
    const ex = KL_MUS_EX.map(r => exI(r));
    const tr = { id: "mus:e-trap", p: 49, intro: B("Ловушка · упр. 8, «Исправьте ошибки»", 49) + "<div>" + L("musculus depressor supercilium") + ' ✗</div><div class="ru">мышца, опускающая бровь</div><div class="kl-parse"><div>В пособии дано с ошибкой: ' + L("supercilium") + " — это Nom. Sg.</div><div>supercilium, i n (2 скл.) → Gen. Sg. " + L("supercilii") + " — зависимое слово ставится в Gen.</div></div><div class='nt'>Правильно: " + L("musculus depressor supercilii") + "</div>",
      ans: L("musculus depressor supercilii") + " — мышца, опускающая бровь",
      st: [klCh("В упр. 8 дано: <span class='lat'>musculus depressor supercilium</span>. Как правильно?", "musculus depressor supercilii", ["musculus depressor supercilium", "musculus depressoris supercilii", "musculi depressor supercilii"], "supercilium, i n → Gen. Sg. supercilii", true),
        klCh('<div class="prompt"><span class="big ru">мышца, опускающая бровь</span></div>Как это по-латыни?', "musculus depressor supercilii", ["musculus depressor supercilium", "musculus supercilii depressor", "musculus depressor superciliorum"], "С. 49", true),
        klTy('<div class="prompt"><span class="big ru">мышца, опускающая бровь</span></div><div class="hint">Напишите по схеме</div>', "musculus depressor supercilii", "lat", "supercilium, i n → supercilii")] };
    const t4 = T("mus:t4", "<span class='badge'>⚠ Нет в твоих материалах</span>", "Соберите по схеме (не из пособия)",
      "<p>Эти термины стандартные, но <b>готовых названий в пособии нет</b> — используйте их только как упражнение на схему, не как материал КР. Каждое слово в них взято из пособия:</p>" +
      '<div class="kl-parse"><div>' + L("musculus pronator teres") + " — musculus + pronator (с. 50) + teres (прилагательное в Nom., к musculus). ⚠ teres в пособии встречается только в musculus teres minor (с. 37) и ligamentum teres hepatis (с. 48), без перевода.</div>" +
      "<div>" + L("musculus flexor digitorum superficialis") + " — musculus + flexor (с. 50) + digitorum (Gen. Pl. от digitus, i m; ср. extensoris digitorum, с. 49) + superficialis, e (с. 62; Nom., согласуется с musculus).</div>" +
      "<div>" + L("musculus levator labii superioris") + " — musculus + levator (с. 50) + labii (Gen. Sg. от labium, i n, с. 49) + superioris (Gen., согласуется с labii).</div></div>" +
      "<p><b>⚠ Расхождения в материалах:</b> rotator — «мышца вращающая» (с. 50), «вращатель шеи» (с. 45), «вращатель» (словарь Stepik); pollex — m (с. 46, 49), но f в приложении (с. 84, 89); в словаре Stepik нет pronator, supinator, sphincter, constrictor, dilatator.</p>",
      [klCh("Соберите: «мышца, сгибающая пальцы» → <span class='lat'>musculus … digitorum</span>", "flexor", ["flexio", "extensor", "levator"], "С. 50: flexor — сгибающая", true),
       klCh("В <span class='lat'>musculus levator labii superioris</span> слово <span class='lat'>labii</span> стоит в…", "Gen. Sg.", ["Nom. Sg.", "Gen. Pl.", "Nom. Pl."], "Зависимое слово — в Gen.", false),
       klCh("⚠ Род слова pollex в лексическом минимуме (с. 49)", "m", ["f", "n"], "С. 46, 49: m; в приложении (с. 84, 89) напечатано f — берём с. 49", false)]);
    const gx = [...ex, tr];
    D.mus = { lessons: [{ title: "Схема названия", items: [t1, t2] }, { title: "Образование", items: [t3] }, ...chunk(fx, 4, "Функции"), ...chunk(gx.slice(0, 10), 4, "Разбор"), { title: "Ловушка и ⚠", items: [tr, t4] }], all: [...fx, ...gx] };
  }
