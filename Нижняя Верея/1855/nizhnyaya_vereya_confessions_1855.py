from verso.ru.dsl import (CONFESSION_LIST, CensusRole, Month, RecordDefaults, census_records,
                          household, member, page, person)
from verso.ru.dsl.marital_status import WIDOW, WIDOWER
from verso.ru.dsl.statuses import KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_MALE, SOLDIER_WIFE

# ai: Исповедная ведомость Успенской церкви с. ШИМОРСКОГО за 1855 г. — раздел «Казеннаго вѣдомства
# ai: деревни Нижней Верьи крестьяне», дворы 323–359. **ГАВО ф. 556 оп. 111 д. 681, лл. 262об–267**
# ai: (сканы ЭЧЗ 0514–0523; альбом «Шиморское 1855 ИР (ГАВО 556-111-681)»).
# ai:
# ai: Ведомость № 4 свящ. Стефана Яковлева Савицкаго, «Сентября 12-го дня 1855 года», титул л. 230
# ai: (скан 0449). Шиморское в деле — ДВЕ ведомости двух священников (реэстр: «Шиморская 2 част.»);
# ai: Верхняя Верея — во второй, лл. 223–227. Под ведомостью: дьячекъ Дмитрій Алексѣевъ Орловъ,
# ai: пономарь Павелъ Лавровъ.
# ai:
# ai: Прочитан весь раздел (37 дворов); индекс дворов — в `../ARCHIVES.md`. Взяты дворы прямых
# ai: линий — Гусевых (339, 340), Ладугиных (357) — и двор 348, который называет семью Варвары
# ai: Силантьевой, второй жены Савватея Никитина.
# ai:
# ai: ⚠ Возраст в ИР — свидетельство, а не арифметика; метрическую дату им не поправлять.
# ai:
# ai: reviewed=False: прочитано при 1.55×, четыре двора перечитаны при 2.2×, спорное — при 3–4.5×.

census = census_records(
    "ГАВО", "556", "111", "681", "Нижняя Верея", 1855,
    *page("264об",
          # ai: Ефимовичи Гусевых. Все возрасты ложатся на РС-10 (янв. 1858) с разницей 1–3 года, кроме Елисаветы
          household("339",
                    member(1, person("Ипполитъ", "Ефимовъ"), CensusRole.HEAD, age=53, source_number=1558),
                    member(2, person("Ксенія", "Леонтьева"), CensusRole.WIFE, age=50, source_number=1798),
                    member(3, person("Григорій"), CensusRole.SON, age=31, source_number=1559),
                    member(4, person("Семенъ"), CensusRole.SON, age=24, source_number=1560),
                    member(5, person("Улита", "Дмитріева"), CensusRole.WIFE, ref_member=3, age=31, source_number=1799),
                    # ai: номер исправлен писарем: начато «17…», читается 1800 (вычитка 26.12.2026)
                    member(6, person("Прасковья"), CensusRole.DAUGHTER, ref_member=3, age=11, source_number=1800),
                    member(7, person("Анна"), CensusRole.DAUGHTER, ref_member=3, age=5, source_number=1801),
                    member(8, person("Марья"), CensusRole.DAUGHTER, ref_member=3, age=1, source_number=1802),
                    # ai: ⚠ «Прасковья Гера[си]мова» (4.5×), а РС-10 1857 г. зовёт её «Прасковья Ермоніева».
                    # ai: Возраст сходится (23 ⇒ 25 в РС-10), отчество — нет: обе сказки (1850, 1857) пишут «Ермоніева»,
                    # ai: МК 1859 (№ 18 ж) — «Герасимова»
                    member(9, person("Прасковья", "Герасимова"), CensusRole.WIFE, ref_member=4, age=23, source_number=1803),
                    # ai: род. 12.11.1853 по РС-10
                    member(10, person("Андрей"), CensusRole.SON, ref_member=4, age=2, source_number=1561),
                    # ai: ⚠ «1» — а РС-10 1857 г. даёт ей 5 лет; не сходится
                    member(11, person("Елисавета"), CensusRole.DAUGHTER, ref_member=4, age=1, source_number=1804),
                    ),
          # ai: Полуектовичи Гусевых
          household("340",
                    member(1, person("Иванъ", "Полуектовъ"), CensusRole.HEAD, age=68, source_number=1562),
                    member(2, person("Прасковья", "Панфилова"), CensusRole.WIFE, age=65, source_number=1805),
                    member(3, person("Ксенофонтъ"), CensusRole.SON, age=49, source_number=1563),
                    member(4, person("Соломія", "Максимова"), CensusRole.WIFE, ref_member=3, age=49, source_number=1806),
                    member(5, person("Григорій"), CensusRole.SON, ref_member=3, age=32, source_number=1564),
                    member(6, person("Антонъ"), CensusRole.SON, ref_member=3, age=24, source_number=1565),
                    member(7, person("Дмитрій"), CensusRole.SON, ref_member=3, age=20, source_number=1566),
                    # ai: 🏆 Та самая Елисавета, род. 30.08.1839 (МК Шиморского 1839, ч. 1 № 92 ж) — жива в 1855 г.;
                    # ai: РС-10 1857 г. её уже не знает (замужем?)
                    member(8, person("Елисавета"), CensusRole.DAUGHTER, ref_member=3, age=15, source_number=1807),
                    member(9, person("Варвара", "Ѳедорова"), CensusRole.WIFE, ref_member=5, age=31, source_number=1808),
                    member(10, person("Филиппъ"), CensusRole.SON, ref_member=5, age=11, source_number=1567),
                    member(11, person("Наталья"), CensusRole.DAUGHTER, ref_member=5, age=9, source_number=1809),
                    member(12, person("Ѳедоръ"), CensusRole.SON, ref_member=5, age=5, source_number=1568),
                    member(13, person("Авдотья", "Климова"), CensusRole.WIFE, ref_member=6, age=23, source_number=1810),
                    # ai: род. 18.06.1855 по РС-10
                    member(14, person("Иванъ"), CensusRole.SON, ref_member=6, age="2 мес", source_number=1569),
                    member(15, person("Февронья", "Аѳонасьева"), CensusRole.WIFE, ref_member=7, age=19, source_number=1811),
                    member(16, person("Марья", "Авдѣева"), CensusRole.DAUGHTER_IN_LAW, ref_member=1, age=43,
                           marital_status=WIDOW, comment="«Вдова Марья Авдѣева»", source_number=1812),
                    member(17, person("Иванъ", "Ѳедоровъ"), CensusRole.GRANDSON, ref_member=1, parent_member=21,
                           age=21, comment="«сынъ ея Иванъ Ѳедоровъ»", source_number=1570),
                    member(18, person("Мавра", "Дмитріева"), CensusRole.WIFE, ref_member=17, age=21, source_number=1813),
                    # ai: ⚠ «5м» — 5 мѣсяцевъ ⇒ род. ок. апреля 1855 г. РС-10 1857 г. этого сына у Ивана Ѳедорова
                    # ai: не знает (там Василій, род. 03.03.1857) — умер до 1858 г.?
                    member(19, person("Алексѣй"), CensusRole.SON, ref_member=17, age="5 мес", source_number=1571),
                    member(21, person("Ѳедоръ"), None, ref_member=16, parent_member=1, hidden=True,
                           spouse_member=16,
                           comment="В росписи его нет; восстановлен, как в ИР 1838, по отчеству Ивана Ѳедорова "
                                   "и вдовѣ Марьѣ Авдѣевой"),
                    ),
          ),
    *page("265об",
          # ai: 🔴🔴 **СЕМЬЯ СИЛАНА АВРАМОВА.** «Вдова Ѳекла Корнилова 53, дѣти ея: Іосифъ Силантьевъ 32,
          # ai: Аѳанасій 15» — на деле дочь Аѳанасія: МК 1839 (ч. 1 № 107 ж, 4.10.1839) и РС-9 1850 («дочь
          # ai: Афанасія», 12, по скану, в DSL её нет); писарь записал её мужским именем и № 1599 мужской графы, возраст — в женской
          # ai: (вычитка 26.12.2026). Мать в МК 1839 и МК 1837 (№ 142 м, сынъ Стефанъ) — та же Ѳекла
          # ai: Корнилова. Ѳекла в 1855 г. вдова ⇒ Силанъ умер до того.
          # ai: Варвара Силантьева (ок. 1815, РС-10) по отчеству — его дочь, но двор её не называет.
          # ai: Іосифъ Силантьевъ женат на **Матрёне Ксенофонтовой** — дочери Ксенофонта Иванова (двор 340;
          # ai: «Матрона 10» ИР 1838) ⇒ Силантьевы и Полуектовичи Гусевых в свойстве.
          # ai: Глава двора — вдова Ульяна Андреева с сыном Миной Абрамовымъ; как Ѳекла с ней связана, строка
          # ai: не говорит (Силанъ — Аврамовъ, Мина — Абрамовъ: вероятно, братья, но Ульяна 72 л. не может быть
          # ai: матерью Силана, если Варвара — его дочь), поэтому роль Ѳеклы нейтральная
          # ai: ⚠ 21.12.2026: **Варвара, скорее всего, НЕ дочь Силана Аврамова.** В ИР НВ 1838 г. (двор 338)
          # ai: «Сила» Абрамовъ — 37 лѣтъ (⇒ ок. 1801), старшая его дочь Анна 17 (⇒ ок. 1821); Варвара
          # ai: родилась ок. 1815, когда ему было бы ~14. Её венчание — 13.01.1835, Степаньково ч. 2 № 3:
          # ai: «Маркъ Саввинъ» × «Варвара Силина», **дѣвка деревни Высоково** (приход Степанькова); в ИР
          # ai: 1838 г. она — «Салдатка Варвара Силина 22» (мужа взяли в рекруты). Отецъ — Сила изъ Высокова,
          # ai: не найден: МК Степанькова 1814 (ноябрь–декабрь) и 1815 (декабрь) Варвары-Силиной не дают
          # ai: (25.11.1814 — Варвара «Ирина Тимоѳеева», не та); альбомы 1813 и 1816 — только в iCloud
          household("348",
                    member(1, person("Ульяна", "Андреева"), CensusRole.HEAD, age=72, marital_status=WIDOW, source_number=1855),
                    # ai: № 1856 стоит в женской графе, хотя Мина — мужчина (возраст в мужской): так в росписи, вычитка 26.12.2026
                    member(2, person("Мина", "Абрамовъ"), CensusRole.SON, ref_member=1, age=33, source_number=1856),
                    member(3, person("Наталья", "Абрамова"), CensusRole.DAUGHTER, ref_member=1, age=34,
                           comment="«дѣти ея: Мина Абрамовъ, Наталья» — отчество написано один раз на обоих", source_number=1857),
                    member(4, person("Лукерья", "Харитонова"), CensusRole.WIFE, ref_member=2, age=34, source_number=1858),
                    member(5, person("Наталья"), CensusRole.DAUGHTER, ref_member=2, age=14, source_number=1859),
                    member(6, person("Агафья"), CensusRole.DAUGHTER, ref_member=2, age=10, source_number=1860),
                    member(7, person("Николай"), CensusRole.SON, ref_member=2, age=9, source_number=1597),
                    member(8, person("Авдотья"), CensusRole.DAUGHTER, ref_member=2, age=5, source_number=1861),
                    member(9, person("Ѳекла", "Корнилова"), CensusRole.LODGER, ref_member=1, age=53,
                           marital_status=WIDOW, source_number=1862),
                    member(10, person("Іосифъ", "Силантьевъ"), CensusRole.SON, ref_member=9, age=32, source_number=1598),
                    member(11, person("Аѳанасія", "Силантьева"), CensusRole.DAUGHTER, ref_member=9, age=15,
                           comment="«дѣти ея: Іосифъ Силантьевъ, Аѳанасій» — отчество одно на обоих; номер в мужской графе, "
                                   "возраст в женской; дочь — по МК 1839 и РС 1850", source_number=1599),
                    member(12, person("Матрена", "Ксенофонтова"), CensusRole.WIFE, ref_member=10, age=27, source_number=1863),
                    member(13, person("Авдотья"), CensusRole.DAUGHTER, ref_member=10, age=7, source_number=1864),
                    member(14, person("Александра"), CensusRole.DAUGHTER, ref_member=10, age=5, source_number=1865),
                    ),
          ),
    *page("266об",
          # ai: Ладугины: Савватій и Алексѣй Никитины по-прежнему одним дворомъ, но Савватій теперь первым.
          # ai: Над строкой Савватія «2°» — второй бракъ (жена «Варвара Силина» = Силантьева РС-10)
          household("357",
                    member(1, person("Савватій", "Никитинъ"), CensusRole.HEAD, age=41, source_number=1642),
                    member(2, person("Варвара", "Силина"), CensusRole.WIFE, age=37, source_number=1905),
                    # ai: «дѣти ихъ», но по РС-10 1857 г. Василій — «отъ первой жены» (Татьяны Алексѣевой)
                    member(3, person("Василій"), CensusRole.SON, age=17, source_number=1643,
                           secondary_role=CensusRole.SON, secondary_ref_member=13),
                    # ai: Леонтій 10 ⇒ ок. 1845 (РС-10: 14 л. 4 мѣс. ⇒ 1843; погребеніе 1919: 80 л. ⇒ 1839)
                    member(4, person("Леонтій"), CensusRole.SON, age=10, source_number=1644),
                    member(5, person("Іосифъ"), CensusRole.SON, age=8, source_number=1645),
                    member(6, person("Марья"), CensusRole.DAUGHTER, age=4, source_number=1906),
                    # ai: Вдовъ. Его жены Екатерины Саввиной, старшего сына Іоны (13 в 1838 г.) и дочери Анны в дворе
                    # ai: уже нет
                    member(7, person("Алексѣй", "Никитинъ"), CensusRole.BROTHER, age=58, marital_status=WIDOWER, source_number=1646),
                    member(8, person("Кондратій"), CensusRole.SON, ref_member=7, age=21, source_number=1647),
                    member(9, person("Власъ"), CensusRole.SON, ref_member=7, age=18, source_number=1648),
                    member(10, person("Прасковья", "Николаева"), CensusRole.WIFE, ref_member=8, age=21, source_number=1907),
                    member(11, person("Ольга"), CensusRole.DAUGHTER, ref_member=8, age="3 мес", source_number=1908),
                    # ai: Чья она — строка не говорит. Іоны (ок. 1825) в дворе нет: она может быть его женой, если
                    # ai: он в рекрутахъ, — догадка, не вывод
                    member(12, person("Авдотья", "Иванова", status=SOLDIER_WIFE), CensusRole.LODGER, ref_member=1,
                           age=32, source_number=1909),
                    # ai: Первая жена Савватія. Въ росписи ея нѣтъ, дѣти названы общими; имя — по вѣнчанію 1830 г. (№ 3)
                    # ai: и ИР 1838 г. (дворъ 346). Возстановлена ради матери Василія: по РС-9 и РС-10 онъ «отъ первой жены».
                    member(13, person("Татьяна", "Алексѣева"), CensusRole.WIFE, ref_member=1, hidden=True,
                           comment="Отсутствует в ИР 1855; первая жена Савватея и мать Василия, имя — по венчанию 1830 года"),
                    ),
          ),
    record_day=12,
    record_month=Month.SEPTEMBER,
    defaults=RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                            status_female=KAZENNYJ_PEASANT_FEMALE),
    **CONFESSION_LIST,
    reviewed=False,
)
