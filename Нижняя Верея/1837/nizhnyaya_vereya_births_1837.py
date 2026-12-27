from verso.ru.dsl import (Gender, Month, RecordDefaults, birth, birth_month, birth_records, page,
                          person)
from verso.ru.dsl.statuses import (KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_LEGAL_WIFE,
                                   KAZENNYJ_PEASANT_MAIDEN, KAZENNYJ_PEASANT_MALE,
                                   KAZENNYJ_PEASANT_WIDOW, KAZENNYJ_PEASANT_WIFE)

# ai: Метрическая книга Успенской церкви с. ШИМОРСКОГО за 1837 г., часть первая — записи
# ai: «Казеннаго вѣдомства деревни Нижней Верьи». **ГАВО ф. 556 оп. 106 д. 611, лл. 141–162об**
# ai: (альбом «Шиморское 1837 (ГАВО 556-106-611)»); книга «№ 32, Подана Генваря 10 дня 1838».
# ai:
# ai: ⚠ Форма ПОВЕСТВОВАТЕЛЬНАЯ: «У кого кто родился» одним абзацем, и каждая страница — и
# ai: оборот, и лицевая — самостоятельна, воспріемники в своей графе справа. Деревню писец
# ai: называет в каждой записи; Верхнюю и Нижнюю Верью на беглой руке легко спутать — ч. 1
# ai: № 6 м (л. 142, Спиридонъ Моисеевъ) читается как ВЕРХНЯЯ и не вынесен.
# ai:
# ai: ⇒ В 1837 г. НВ пишет уже Шиморское (в 1836 г. — оба прихода, см. `../ARCHIVES.md`).
# ai: Прочитана вся часть первая, взяты все семь записей НВ.
# ai:
# ai: reviewed=False: прочитано при 1.3–2.6×; спорное — в комментариях.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE, status_mother=KAZENNYJ_PEASANT_LEGAL_WIFE)

nizhnyaya_vereya_births_1837 = birth_records(
    "ГАВО", "556", "106", "611", "Нижняя Верея", "Успенская",
    1837,
    *page("141об",
          *birth_month(Month.JANUARY,
                       # ai: ⚠ Кумъ «Оной же деревни крестьянинъ Иванъ Е…евъ» — отчество не прочитано, и после
                       # ai: него слова «Об…дного Р…наго бора» (?); кума — «Ивана Яковлева жена Марѳа Андреева»
                       birth(3, Gender.FEMALE, 10, 11,
                             child=person("Татьяна"),
                             father=person("Емельянъ", "Ананьинъ"),
                             mother=person("Евдокія", "Ильина"),
                             god_parent2=person("Марѳа", "Андреева")),
                       ),
          ),
    *page("143",
          *birth_month(Month.JANUARY,
                       # ai: Кума — «дѣвица Ксенія Степанова», тёзка матери: в ноябре того же года «дѣвка Ксенія
                       # ai: Степанова» НВ выходит за Луку Ѳедорова изъ Верхней Верьи (ч. 2 № 50), и Марко Ивановъ
                       # ai: там её поручитель. ⚠ Кумъ «Василій Сав…овъ» — отчество перечитать
                       birth(14, Gender.FEMALE, 25, 26,
                             child=person("Анна"),
                             father=person("Марко", "Ивановъ"),
                             mother=person("Ксенія", "Степанова"),
                             god_parent2=person("Ксенія", "Степанова", status=KAZENNYJ_PEASANT_MAIDEN)),
                       ),
          ),
    *page("143об",
          *birth_month(Month.FEBRUARY,
                       # ai: «Иванъ Гуревъ» — сынъ Гурія Петрова (ИР 1838, двор 339); братъ его — «Авивъ Гуровъ» МК 1839
                       # ai: (№ 35 ж), кума Ульяна — дочь Авива. Отчество отца и воспріемники — по вычитке 26.12.2026.
                       # ai: Мать на листе ясно «Степанова», в ИР 1838 — Савина, в РС-10 1857 — Савельева
                       birth(14, Gender.MALE, 1, 2,
                             child=person("Ѳеодоръ"),
                             father=person("Иванъ", "Гуревъ"),
                             mother=person("Авдотья", "Степанова"),
                             god_parent1=person("Никита", "Ивановъ"),
                             god_parent2=person("Ульяна", "Авивова", status=KAZENNYJ_PEASANT_MAIDEN)),
                       ),
          ),
    *page("150",
          *birth_month(Month.JUNE,
                       birth(62, Gender.MALE, 16, 17,
                             child=person("Иванъ"),
                             father=person("Козма", "Ивановъ"),
                             mother=person("Евдокія", "Аѳанасьева"),
                             god_parent1=person("Иванъ", "Еремеевъ"),
                             god_parent2=person("Марѳа", "Ананьина", status=KAZENNYJ_PEASANT_MAIDEN)),
                       ),
          ),
    *page("156об",
          *birth_month(Month.SEPTEMBER,
                       # ai: Те же родители — дочь Анна в 1839 г. (№ 89 ж). ⚠ Первое слово графы воспріемников
                       # ai: (деревня кума?) не прочитано
                       birth(100, Gender.FEMALE, 29, 30,
                             child=person("Любовь"),
                             father=person("Василій", "Григорьевъ"),
                             mother=person("Надежда", "Яковлева"),
                             god_parent1=person("Андрей", "Прохоровъ"),
                             god_parent2=person("Акилина", "Яковлева", status=KAZENNYJ_PEASANT_WIDOW)),
                       ),
          ),
    *page("158об",
          *birth_month(Month.OCTOBER,
                       # ai: ⚠ Крещён «30» — вторая цифра под сгибом. Отец — «Алексѣй Павловъ» (первым чтением было
                       # ai: «Акимъ»; исправлено 12.10.2026 по ИР 1855, двор 353: «Алексѣй Павловъ 51, жена его Меланья
                       # ai: Андреева 51, сынъ ихъ Павелъ 16»)
                       birth(126, Gender.MALE, 30, 30,
                             child=person("Павелъ"),
                             father=person("Алексѣй", "Павловъ"),
                             mother=person("Меланія", "Андреева"),
                             god_parent1=person("Андрей", "Тихоновъ"),
                             god_parent2=person("Стефанида", "Иванова")),
                       ),
          ),
    *page("161об",
          *birth_month(Month.DECEMBER,
                       # ai: «Силантій Абрамовъ» — онъ же «Силанъ Аврамовъ» МК 1839 (№ 107 ж) и «Сила» ИР 1838 (двор 338);
                       # ai: жена всюду Ѳекла Корнилова. Имена — по вычитке 26.12.2026. Кума Гликерія Харитонова — жена
                       # ai: Мины, брата Силы; кумъ Денисъ — из двора 326. ⚠ Стефану в ИР 1838 «1 год 4 мес», а по этой
                       # ai: записи должно быть около полугода
                       birth(142, Gender.MALE, 12, 13,
                             child=person("Стефанъ"),
                             father=person("Силантій", "Абрамовъ"),
                             mother=person("Ѳекла", "Корнилова"),
                             god_parent1=person("Денисъ", "Григорьевъ"),
                             god_parent2=person("Гликерія", "Харитонова", status=KAZENNYJ_PEASANT_WIFE)),
                       ),
          ),
    defaults=DEFAULTS,
    reviewed=False,
)
