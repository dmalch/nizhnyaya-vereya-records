from verso.ru.dsl import (Gender, Month, RecordDefaults, birth, birth_month, birth_records, page,
                          person)
from verso.ru.dsl.statuses import (KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_GIRL,
                                   KAZENNYJ_PEASANT_LEGAL_WIFE, KAZENNYJ_PEASANT_MALE,
                                   KAZENNYJ_PEASANT_WIDOW, KAZENNYJ_PEASANT_ZHONKA, PEASANT_MALE,
                                   SOLDIER_WIFE)

# ai: Метрическая книга Успенской церкви с. ШИМОРСКОГО за 1839 г., часть первая — записи
# ai: «Казеннаго вѣдомства деревни Нижней Верьи». **ГАВО ф. 556 оп. 106 д. 635, лл. 460об–489об**
# ai: (альбом «Шиморское 1839 (ГАВО 556-106-635)»). Итог книги: родилось 147 м / 140 ж.
# ai:
# ai: ⚠ Часть первая ПОДШИТА НЕ ПО ПОРЯДКУ: лл. 460об–468об — январь–апрель, лл. 478об–489об —
# ai: май–октябрь, лл. 469об–477об — октябрь–декабрь. Номер записи и месяц — по счёту книги.
# ai:
# ai: Прочитана вся часть первая, взяты шестнадцать записей НВ.
# ai: Чего в году НЕТ: рождений Леонтія Савватеева (по погребению 1919 г. ок. 1839), Власа
# ai: Алексѣева, Іоны и сыновей Савватея Никитина вообще.
# ai:
# ai: Вычитано владельцем 31.12.2026, кроме № 85 м и № 86 м: их вынес ИИ позже, ждут вычитки.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE, status_mother=KAZENNYJ_PEASANT_LEGAL_WIFE)

nizhnyaya_vereya_births_1839 = birth_records(
    "ГАВО", "556", "106", "635", "Нижняя Верея", "Успенская",
    1839,
    *page("461об",
          *birth_month(Month.JANUARY,
                       # ai: Кумъ — «Онагожъ вѣдомства деревни Высокова крестьянинъ Константинъ Дементьевъ» (по
                       # ai: отчеству — родня матери); кума «Нижней Верьи Салдатка Надежда Абрамова»
                       birth(6, Gender.MALE, 6, 11,
                             child=person("Ермилъ"),
                             father=person("Харлампій", "Степановъ"),
                             mother=person("Авдотья", "Дементьева"),
                             god_parent1=person("Константинъ", "Дементьевъ", residence="Высоково"),
                             god_parent2=person("Надежда", "Абрамова", status=SOLDIER_WIFE)),
                       ),
          ),
    *page("462об",
          *birth_month(Month.JANUARY,
                       birth(11, Gender.MALE, 14, 15,
                             child=person("Ефимъ"),
                             father=person("Евсигней", "Павловъ"),
                             mother=person("Анна", "Емельянова"),
                             god_parent1=person("Алексей", "Емельяновъ"),
                             god_parent2=person("Агафья", "Евсигнева", status=KAZENNYJ_PEASANT_GIRL)),
                       ),
          ),
    *page("465об",
          *birth_month(Month.FEBRUARY,
                       # ai: Перед именем кумы в книге — «и жинка», как в № 39 м, там та же Марфа Ананьина
                       birth(24, Gender.MALE, 19, 21,
                             child=person("Василій"),
                             father=person("Ананій", "Семеновъ"),
                             mother=person("Матрона", "Андреанова"),
                             god_parent1=person("Артемъ", "Іовлевъ"),
                             god_parent2=person("Марфа", "Ананьина", status=KAZENNYJ_PEASANT_ZHONKA)),
                       ),
          ),
    *page("466об",
          *birth_month(Month.FEBRUARY,
                       # ai: Отец — «Ѳедотъ Ѳедоровъ» (первым чтением было «Никита»; исправлено 12.10.2026 по ИР 1855,
                       # ai: двор 355: «Ѳедотъ Ѳедоровъ 43, жена его 2-го брака Наталья Иванова», сынъ Кононъ 15) ⇒
                       # ai: Авдотья Кирилова — его первая жена. Имя кума — «Енисифъ» (Онисифоръ?)
                       birth(32, Gender.MALE, 28, 28,
                             child=person("Кононъ"),
                             father=person("Ѳедотъ", "Ѳедоровъ"),
                             mother=person("Авдотья", "Кирилова"),
                             god_parent1=person("Енисифъ", "Семеновъ"),
                             god_parent2=person("Прасковья", "Ѳедорова", status=KAZENNYJ_PEASANT_WIDOW)),
                       ),
          ),
    *page("467об",
          *birth_month(Month.MARCH,
                       # ai: ⚠ Имя отца — «Авивъ» по чтению при 4×; так и в ИР 1838 (двор 339, сын Гурія). «Гуревъ» — отчество (ср. «Иванъ
                       # ai: Гуревъ» МК 1837, № 14 м). Кума «деревни Верьи дѣвица» — какой Верьи, не сказано
                       birth(35, Gender.FEMALE, 9, 15,
                             child=person("Дарья"),
                             father=person("Авивъ", "Гуревъ"),
                             mother=person("Анна", "Семенова"),
                             god_parent1=person("Михайло", "Макаровъ", status=PEASANT_MALE, residence="Шиморское"),
                             god_parent2=person("Дарья", "Иванова", status=KAZENNYJ_PEASANT_GIRL)),
                       # ai: Кума «женка Марѳа Ананьина», как в № 24 м
                       birth(39, Gender.MALE, 23, 30,
                             child=person("Иванъ"),
                             father=person("Емельянъ", "Яковлевъ"),
                             mother=person("Ѳекла", "Ананьина"),
                             god_parent1=person("Ананій", "Семеновъ"),
                             god_parent2=person("Марфа", "Ананьина", status=KAZENNYJ_PEASANT_ZHONKA)),
                       ),
          ),
    *page("481об",
          *birth_month(Month.JUNE,
                       # ai: Имя матери на скане похоже и на «Наталья»; «Настасья Ильина» подтверждает ИР 1838 (двор 329, жена
                       # ai: Никиты). Перед именем кумы в книге — «и дѣвка»
                       birth(73, Gender.FEMALE, 28, 30,
                             child=person("Марфа"),
                             father=person("Никита", "Ивановъ"),
                             mother=person("Настасья", "Ильина"),
                             god_parent1=person("Саватій", "Никитинъ"),
                             god_parent2=person("Евфимія", "Никитина", status=KAZENNYJ_PEASANT_GIRL)),
                       ),
          ),
    *page("483об",
          *birth_month(Month.JULY,
                       # ai: Кумъ — Харлампій Степановъ, отец Ермила (№ 6 м); та же пара родителей крестит дочь
                       # ai: Анну в 1837 г. (№ 14 ж)
                       birth(83, Gender.FEMALE, 29, 30,
                             child=person("Марья"),
                             father=person("Марко", "Ивановъ"),
                             mother=person("Ксенія", "Степанова"),
                             god_parent1=person("Харлампій", "Степановъ"),
                             god_parent2=person("Дарья", "Иванова", status=KAZENNYJ_PEASANT_GIRL)),
                       ),
          ),
    *page("485об",
          *birth_month(Month.AUGUST,
                       # ai: В графе имени «(Анна)» в скобках, под ним «Елисавета». Мать — «Надежда Яковлева», как в 1837 г. (№ 100 ж)
                       birth(89, Gender.FEMALE, 25, 25,
                             child=person("Елисавета"),
                             father=person("Василій", "Григорьевъ"),
                             mother=person("Надежда", "Яковлева"),
                             god_parent1=person("Мина", "Абрамовъ"),
                             god_parent2=person("Анна", "Силина", status=KAZENNYJ_PEASANT_GIRL)),
                       # ai: Деревня названа словами «онаго жъ вѣдомства и деревни» — после № 89 ж это Нижняя Верея. В ИР 1838
                       # ai: Денисъ — двор 326, Прасковья и Артемій — двор 333, дети Іова Алексѣева. Чтение ИИ 31.12.2026
                       birth(85, Gender.MALE, 25, 25,
                             child=person("Иванъ"),
                             father=person("Денисъ", "Григорьевъ"),
                             mother=person("Прасковья", "Іовлева"),
                             god_parent1=person("Артемій", "Іовлевъ"),
                             reviewed=False),
                       # ai: «Онаго жъ вѣдомства и деревни», как в № 85 м. В ИР 1838 Иванъ — двор 339, жена «Авдотья Савина».
                       # ai: Чтение ИИ 31.12.2026
                       birth(86, Gender.MALE, 25, 25,
                             child=person("Александръ"),
                             father=person("Иванъ", "Гуревъ"),
                             mother=person("Авдотья", "Саввина"),
                             god_parent1=person("Корнило", "Семеновъ"),
                             reviewed=False),
                       # ai: 🏆 **ДОЧЬ КСЕНОФОНТА ИВАНОВА** (двор 18 РС-10, ветвь Полуектовичей Гусевых), которой РС-10
                       # ai: 1857 г. не знает. Кумъ — **Григорій Ипполитовъ** (двор 17, Ефимовичи): ещё одно кумовство
                       # ai: двух линий Гусевых, как Ипполитъ Ефимовъ у Дмитрія Ксенофонтова в 1836 г. Кума —
                       # ai: «и женка **Акилина Ипполитова**». По отчеству — сестра
                       # ai: Григорія, дочь Ипполита Ефимова (РС-8 1834: Акулина 12); в ИР 1838 (двор 328) Акилина
                       # ai: Ипполитова 17 — жена Андрея Каллиникова. Жена Григорія по РС-10 — Улита Дмитріева
                       birth(92, Gender.FEMALE, 30, 31,
                             child=person("Елисавета"),
                             father=person("Ксенофонтъ", "Ивановъ"),
                             mother=person("Соломія", "Максимова"),
                             god_parent1=person("Григорій", "Ипполитовъ"),
                             god_parent2=person("Акилина", "Ипполитова", status=KAZENNYJ_PEASANT_ZHONKA)),
                       ),
          ),
    *page("489об",
          *birth_month(Month.OCTOBER,
                       # ai: 🔴 «Сила Абрамовъ» — тот же отец, что в 1837 г. (№ 142 м). Мать — Ѳекла Корнилова
                       # ai: (прежде читалась «Ирина»; вычитка 26.12.2026), как в ИР 1838 и 1855 и РС-10.
                       # ai: Варваре Силантьевой, второй жене Савватея Никитина (РС-10, двор 35), он, скорее всего, не отец:
                       # ai: по ИР 1838 ему 37 лет, а она родилась ок. 1815
                       birth(107, Gender.FEMALE, 4, 6,
                             child=person("Афанасія"),
                             father=person("Сила", "Абрамовъ"),
                             mother=person("Фекла", "Корнилова"),
                             god_parent1=person("Василій", "Григорьевъ"),
                             god_parent2=person("Дарья", "Абрамова", status=KAZENNYJ_PEASANT_GIRL)),
                       ),
          ),
    *page("469об",
          *birth_month(Month.OCTOBER,
                       # ai: Родители — двор 337 ИР 1838: Евлампій, сын Ивана Кондратьева, и жена его Матрона Осипова
                       birth(107, Gender.MALE, 8, 9,
                             child=person("Ефимъ"),
                             father=person("Евлампій", "Ивановъ"),
                             mother=person("Матрена", "Осипова"),
                             god_parent1=person("Макарій", "Кириловъ"),
                             god_parent2=person("Улита", "Иванова", status=KAZENNYJ_PEASANT_ZHONKA)),
                       ),
          ),
    *page("470об",
          *birth_month(Month.OCTOBER,
                       # ai: Одна кума: «Онагожъ вѣдомства и деревни дѣвица Мавра Емельянова»
                       birth(116, Gender.FEMALE, 17, 19,
                             child=person("Неонила"),
                             father=person("Алексей", "Емельяновъ"),
                             mother=person("Матрона", "Павлова"),
                             god_parent2=person("Мавра", "Емельянова", status=KAZENNYJ_PEASANT_GIRL)),
                       ),
          ),
    *page("472об",
          *birth_month(Month.OCTOBER,
                       # ai: Отец — «Иванъ Авдѣевъ» (первым чтением было «Андреевъ»; исправлено 12.10.2026 по ИР 1855,
                       # ai: двор 343: «Иванъ Авдѣевъ 44, жена его Наталья Яковлева 43»)
                       birth(120, Gender.MALE, 30, 31,
                             child=person("Павелъ"),
                             father=person("Иванъ", "Авдевъ"),
                             mother=person("Наталья", "Яковлева"),
                             god_parent1=person("Иванъ", "Савельевъ"),
                             god_parent2=person("Марья", "Авдева", status=KAZENNYJ_PEASANT_WIDOW)),
                       ),
          ),
    defaults=DEFAULTS,
)
