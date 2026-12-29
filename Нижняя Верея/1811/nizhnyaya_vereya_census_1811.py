from verso.ru.dsl import (CensusRole, Month, RecordDefaults, census_records, household, member,
                          page, person)
from verso.ru.dsl.statuses import ECON_PEASANT_FEMALE, ECON_PEASANT_MALE

# ai: 6-я ревизия 1811 г., сказка № 87 «Экономическаго села Степанькова», поданная 12 сентября
# ai: 1811 г. **ГАВО ф. 301 оп. 3 д. 161, лл. 279–288об** (сканы ЭЧЗ 0546–0565; скачано по
# ai: абонементу 06.10.2026), двор 17 — л. 282.
# ai:
# ai: ⚠ Отдельной сказки д. Нижней Вереи 1811 г. в оцифрованных делах нет (оп. 3 дд. 128, 158 А,
# ai: 161 просмотрены), а в 1795 г. деревни ещё не было: её **выселили изъ Степанькова в 1801 г.**
# ai: Степаньковская сказка 1811 г. перечисляет выселенцев с пометой «вышли оного жъ вѣдомства въ
# ai: деревню Нижнюю Верь 1801 года» — возраст у них только по 5-й ревизии 1795 г.
# ai: Взяты ВСЕ дворы выселенцев 1801 г. — 1, 4, 5, 12, 17, 22, 25 (ветвь Якова), 27 (Анисимъ), 40 — и двор 18
# ai: (Максимъ Абрамовъ, третий сынъ Абрама, ушёл въ купечество 1804). Сказка прочитана целиком 12.10.2026
# ai: (50 дворов, итог 227 / 122); индекс прочих дворов — в `../ARCHIVES.md`.
# ai:
# ai: Двор 17 найден агентом и перечитан по скану; прочие прочитаны 12.10.2026 при ~1×, спорные цифры
# ai: при 1.6×; вычитано владельцем 27.12.2026. После вычитки добавлены скрытые отцы в дворах 1, 4 и 12 и место
# ai: выбытия «Нижняя Верея» в дворах 1, 4, 5, 12, 17 и 22.

census = census_records(
    "ГАВО", "301", "3", "161", "Степаньково", 1811,
    *page("279",
          # ai: [НВ] «Григорій Пантелеевъ 50; Григорьевы дѣти Алексѣй 26, Семіонъ 23, Максимъ 21; Григорьевъ же
          # ai: племянникъ Авдей Ивановъ 21». РС-3 1762: Пантелей Ивановъ 56, сыновья Иванъ 19, Григорей 18 —
          # ai: тот же двор. ⚑ Авдей Ивановъ (ок. 1774) — вероятный отец Ивана и Евсигнея Авдѣевыхъ ИР 1855 (дворъ 343)
          household("1",
                    member(1, person("Григорій", "Пантелеевъ"), CensusRole.HEAD, previous_age=50, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=7),
                    member(2, person("Алексѣй"), CensusRole.SON, ref_member=1, previous_age=26, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(3, person("Семіонъ"), CensusRole.SON, ref_member=1, previous_age=23, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(4, person("Максимъ"), CensusRole.SON, ref_member=1, previous_age=21, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(5, person("Авдей", "Ивановъ"), CensusRole.NEPHEW, ref_member=1, parent_member=6, previous_age=21, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(6, person("Иванъ", "Пантелеевъ"), CensusRole.BROTHER, parent_member=7, hidden=True,
                           comment="в сказке его нет; восстановлен по «Григорьевъ племянникъ Авдей Ивановъ»"),
                    member(7, person("Пантелей", "Ивановъ"), CensusRole.FATHER, hidden=True),
                    ),
          ),
    *page("279об",
          # ai: [НВ] «Ѳедора Никитина дѣти: Емельянъ 64…» — сам Ѳедоръ (РС-3 1762: 56 л.) умер до 1795 г.; Емельянъ
          # ai: и Еремей — его сыновья (1762: Емельянъ 32, Ерема 14). Павелъ 26 написан с меньшим отступом, чем
          # ai: Иванъ; по вычитке владельца 27.12.2026 он сынъ Емельяна. ⚑ Павелъ, сынъ Павла, 1 (ок. 1794) — вероятно «Павелъ Павловъ 61» ИР 1855 (дворъ 335)
          household("4",
                    member(1, person("Емельянъ", "Федоровъ"), CensusRole.HEAD, previous_age=64, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=12),
                    member(2, person("Иванъ"), CensusRole.SON, ref_member=1, previous_age=36, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(3, person("Петръ"), CensusRole.SON, ref_member=2, previous_age=10, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(4, person("Григорій"), CensusRole.SON, ref_member=2, previous_age=6, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(5, person("Павелъ"), CensusRole.SON, ref_member=1, previous_age=26, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(6, person("Павелъ"), CensusRole.SON, ref_member=5, previous_age=1, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(7, person("Еремей", "Федоровъ"), CensusRole.BROTHER, ref_member=1, previous_age=49, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=12),
                    member(8, person("Никита"), CensusRole.SON, ref_member=7, previous_age=29, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(9, person("Филипъ"), CensusRole.SON, ref_member=7, previous_age=25, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(10, person("Иванъ"), CensusRole.SON, ref_member=7, previous_age=19, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(11, person("Иванъ"), CensusRole.SON, ref_member=7, previous_age=15, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", comment="«Иванъ же»"),
                    member(12, person("Федоръ", "Никитинъ"), CensusRole.FATHER, hidden=True),
                    ),
          # ai: [НВ] «Степанъ Романовъ 55; Степана сынъ Пименъ 29». РС-3 1762: Романъ Никитинъ, сынъ Степанъ 23
          household("5",
                    member(1, person("Степанъ", "Романовъ"), CensusRole.HEAD, previous_age=55, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(2, person("Пименъ"), CensusRole.SON, ref_member=1, previous_age=29, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    ),
          ),
    *page("281",
          # ai: [НВ] «Маркелъ Григорьевъ 52; его племянникъ Николай Яковлевъ 26; Николаевъ сынъ Никита 3»
          household("12",
                    member(1, person("Маркелъ", "Григорьевъ"), CensusRole.HEAD, previous_age=52, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=5),
                    member(2, person("Николай", "Яковлевъ"), CensusRole.NEPHEW, ref_member=1, parent_member=4, previous_age=26, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(3, person("Никита"), CensusRole.SON, ref_member=2, previous_age=3, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(4, person("Яковъ", "Григорьевъ"), CensusRole.BROTHER, parent_member=5, hidden=True,
                           comment="в сказке его нет; восстановлен по «его племянникъ Николай Яковлевъ»"),
                    member(5, person("Григорій"), CensusRole.FATHER, hidden=True),
                    ),
          ),
    *page("282",
          # ai: 🏆 **ПОЛУЕКТЪ — ОТЕЦ ИВАНА ПОЛУЕКТОВА; ЕФИМЪ — ОТЕЦ ИППОЛИТА ЕФИМОВА.**
          # ai: «Абрамъ Дорофеевъ 65; Абрамовы дѣти: Полиевктъ 45, Полиевкта сынъ Иванъ 11; Ефимъ 34, Ефима
          # ai: сынъ Иванъ 2; Абрама внукъ Пантелей Андреевъ 30 — вышли оного жъ вѣдомства въ деревню Нижнюю
          # ai: Верь 1801 года». ⇒ Иванъ Полуектовъ (11 въ 1795 ⇒ ок. 1784; РС-10 1857 даёт ок. 1785 —
          # ai: сходится) — сынъ Полуекта Абрамова. Ипполитъ Ефимовъ род. ок. 1804, уже въ НВ; что его
          # ai: отецъ — этот Ефимъ Абрамовъ, доказывает РС-7 1816 (семья 16: «Ефимовъ сынъ Иполлитъ»).
          # ai: Полуектовичи и Ефимовичи — двоюродные (Гусевы обѣихъ линий — потомки Абрама Дорофеева).
          # ai: 🔗 «Пантелей Андреевъ» — кумъ у дѣтей Ипполита: Григорія въ 1824 г. и Марьи въ 1834 г.
          # ai: (МК Степаньково, м. № 2 и ж. № 23).
          household("17",
                    member(1, person("Абрамъ", "Дорофеевъ"), CensusRole.HEAD, previous_age=65,
                           destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(2, person("Полиевктъ"), CensusRole.SON, ref_member=1, previous_age=45,
                           destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(3, person("Иванъ"), CensusRole.SON, ref_member=2,
                           previous_age=11, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(4, person("Ефимъ"), CensusRole.SON, ref_member=1, previous_age=34,
                           destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(5, person("Иванъ"), CensusRole.SON, ref_member=4,
                           previous_age=2, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею",
                           comment="«Ефима сынъ Иванъ»"),
                    member(6, person("Пантелей", "Андреевъ"), CensusRole.GRANDSON, ref_member=1, parent_member=7,
                           previous_age=30, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею",
                           comment="«Абрама внукъ Пантелей Андреевъ»"),
                    member(7, person("Андрей"), CensusRole.SON, ref_member=1, hidden=True,
                           comment="Отсутствует в РС-6; восстановлен по отчеству внука Пантелея Андреева"),
                    ),
          ),
    *page("282–282об",
          # ai: 🆕 **ТРЕТИЙ СЫНЪ АБРАМА ДОРОФЕЕВА** (РС-3 1762: Максимъ 7 ⇒ ок. 1755; здесь 39 въ 1795 ⇒ ок. 1756).
          # ai: Свой двор рядом с отцовским (17), но не въ НВ: «вышли въ Меленковское купечество 1804 года»
          household("18",
                    member(1, person("Максимъ", "Абрамовъ"), CensusRole.HEAD, previous_age=39, departure_year=1804, departure_reason="вышел в меленковское купечество"),
                    member(2, person("Андреянъ"), CensusRole.SON, ref_member=1, previous_age=17, departure_year=1804, departure_reason="вышел в меленковское купечество"),
                    member(3, person("Василій"), CensusRole.SON, ref_member=1, previous_age=14, departure_year=1804, departure_reason="вышел в меленковское купечество"),
                    member(4, person("Антонъ"), CensusRole.SON, ref_member=1, previous_age=5, departure_year=1804, departure_reason="вышел в меленковское купечество"),
                    member(5, person("Лаврентей"), CensusRole.SON, ref_member=1, previous_age=2, departure_year=1804, departure_reason="вышел в меленковское купечество"),
                    page="282",
                    ),
          ),
    *page("283",
          # ai: [НВ] «Никона Иванова дѣти: Иванъ 42; Ивана сынъ Ефремъ 12; Сидоръ 28; Яковъ 22». РС-3 1762: Никонъ
          # ai: Ивановъ 27, сынъ Иванъ 10
          household("22",
                    member(1, person("Иванъ", "Никоновъ"), CensusRole.HEAD, previous_age=42, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=5, comment="«Никона Иванова дѣти»"),
                    member(2, person("Ефремъ"), CensusRole.SON, ref_member=1, previous_age=12, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(3, person("Сидоръ", "Никоновъ"), CensusRole.BROTHER, ref_member=1, previous_age=28, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=5),
                    member(4, person("Яковъ", "Никоновъ"), CensusRole.BROTHER, ref_member=1, previous_age=22, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=5),
                    member(5, person("Никонъ", "Ивановъ"), CensusRole.FATHER, hidden=True),
                    ),
          ),
    *page("283об",
          # ai: Выселена въ НВ только ветвь Якова Осипова (скобка «вышли … въ деревню Нижнюю Верь 1801» против
          # ai: Якова, Іона и Харитона); ветвь Семена осталась въ Степанковѣ
          household("25",
                    member(1, person("Семенъ", "Осиповъ"), CensusRole.HEAD, previous_age=53, departure_year=1809, departure_reason="умер", parent_member=12, comment="«Осипа Григорьева дѣти»"),
                    member(2, person("Спиридонъ"), CensusRole.SON, ref_member=1, previous_age=23, departure_year=1802, departure_reason="умер"),
                    member(3, person("Кузма"), CensusRole.SON, ref_member=1, age=35, previous_age=19),
                    member(4, person("Левъ"), CensusRole.SON, ref_member=3, age=2),
                    member(5, person("Дмитрій"), CensusRole.SON, ref_member=1, age=28, previous_age=12),
                    member(6, person("Яковъ", "Осиповъ"), CensusRole.BROTHER, ref_member=1, previous_age=51, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=12),
                    member(7, person("Іонъ"), CensusRole.SON, ref_member=6, previous_age=27, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(8, person("Харитонъ"), CensusRole.SON, ref_member=6, previous_age=13, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    # ai: «Осипа внукъ Максима Осипова дѣти» — самого Максима в сказке нет
                    member(9, person("Максимъ", "Осиповъ"), CensusRole.BROTHER, parent_member=12, hidden=True, comment="в сказке его нет; восстановлен по «Максима Осипова дѣти»"),
                    member(10, person("Григорій", "Максимовъ"), CensusRole.NEPHEW, ref_member=1, parent_member=9, previous_age=19, departure_year=1807, departure_reason="отдан в милицию"),
                    member(11, person("Осипъ", "Максимовъ"), CensusRole.NEPHEW, ref_member=1, parent_member=9, previous_age=17, departure_year=1807, departure_reason="умер"),
                    member(12, person("Осипъ", "Григорьевъ"), hidden=True),
                    ),
          ),
    *page("283об–284",
          # ai: Выселенъ въ НВ только Анисимъ (скобка против него). ⚑ Анисимъ Леонтьевъ (ок. 1769) — вероятный
          # ai: отецъ «Емельяна Анисимова 56» ИР 1855 (дворъ 329)
          household("27",
                    member(1, person("Леонтій", "Андреевъ"), CensusRole.HEAD, age=70, previous_age=54, parent_member=12, comment="«Андрея Леонтьева дѣти»"),
                    member(2, person("Наумъ"), CensusRole.SON, ref_member=1, age=45, previous_age=29),
                    member(3, person("Анисимъ"), CensusRole.SON, ref_member=1, previous_age=26, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(4, person("Терентій"), CensusRole.SON, ref_member=1, previous_age=21, departure_year=1807, departure_reason="отдан в милицию"),
                    member(5, person("Логинъ"), CensusRole.SON, ref_member=4, age=12),
                    member(6, person("Григорій"), CensusRole.SON, ref_member=4, age=10),
                    member(7, person("Никита"), CensusRole.SON, ref_member=1, previous_age=19, departure_year=1791, departure_reason="отдан в рекруты"),
                    member(8, person("Евстигней"), CensusRole.SON, ref_member=1, age=30, previous_age=14),
                    member(9, person("Титъ"), CensusRole.SON, ref_member=1, age=25, previous_age=9),
                    member(10, person("Архипъ", "Андреевъ"), CensusRole.BROTHER, ref_member=1, previous_age=52, departure_year=1806, departure_reason="умер", parent_member=12),
                    member(11, person("Петръ"), CensusRole.SON, ref_member=10, previous_age=17, departure_year=1808, departure_reason="умер"),
                    member(12, person("Андрей", "Леонтьевъ"), hidden=True),
                    page="283об",
                    ),
          ),
    *page("287",
          # ai: [НВ] «Ивана Васильева дѣти: Тихонъ 44, Елисей 39, Иванъ 31» — РС-3 1762: Василей Дмитріевъ 63, сынъ
          # ai: Иванъ 44, внуки Тихонъ 12, Миней 9, Елисей 7, Иванъ 3. ⚑ **Степанъ, сынъ Ивана, 5 (ок. 1790)** —
          # ai: вероятно «Степанъ Ивановъ вд. 65» ИР 1855 (дворъ 352), отецъ Харлампія Степанова; **Савелій, сынъ
          # ai: Тихона, 3 (ок. 1792)** — вероятный отецъ Тихона и Ивана Савельевыхъ (ИР 1855, дворъ 332); **Іонъ 12**
          # ai: — вероятный отецъ Петра и Василія Іоновыхъ (дворъ 327). Всё — по имени и возрасту, не доказано
          household("40",
                    member(1, person("Тихонъ", "Ивановъ"), CensusRole.HEAD, previous_age=44, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=11, comment="«Ивана Васильева дѣти»"),
                    member(2, person("Андрей"), CensusRole.SON, ref_member=1, previous_age=22, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(3, person("Ефремъ"), CensusRole.SON, ref_member=2, previous_age='году', destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(4, person("Іонъ"), CensusRole.SON, ref_member=1, previous_age=12, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(5, person("Фролъ"), CensusRole.SON, ref_member=1, previous_age=5, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(6, person("Савелій"), CensusRole.SON, ref_member=1, previous_age=3, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(7, person("Елисей", "Ивановъ"), CensusRole.BROTHER, ref_member=1, previous_age=39, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=11),
                    member(8, person("Иванъ"), CensusRole.SON, ref_member=7, previous_age=9, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(9, person("Иванъ", "Ивановъ"), CensusRole.BROTHER, ref_member=1, previous_age=31, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею", parent_member=11, comment="РС-3 1762 даёт ему 3 ⇒ ждали бы 36"),
                    member(10, person("Степанъ"), CensusRole.SON, ref_member=9, previous_age=5, destination="Нижняя Верея", departure_year=1801, departure_reason="переселен в д. Нижнюю Верею"),
                    member(11, person("Иванъ", "Васильевъ"), hidden=True),
                    ),
          ),
    record_month=Month.SEPTEMBER,
    prev_revision_year=1795,
    defaults=RecordDefaults(status_male=ECON_PEASANT_MALE, status_female=ECON_PEASANT_FEMALE),
)
