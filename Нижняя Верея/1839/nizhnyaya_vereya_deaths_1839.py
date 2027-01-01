from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import PLEURISY, SMALLPOX, SUFFOCATION
from verso.ru.dsl.statuses import KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_MALE, SOLDIER_WIFE

# ai: Метрическая книга Успенской церкви с. ШИМОРСКОГО за 1839 г., часть третья — погребения
# ai: «Казеннаго вѣдомства деревни Нижней Верьи». **ГАВО ф. 556 оп. 106 д. 635, лл. 502об–514об**
# ai: (альбом «Шиморское 1839 (ГАВО 556-106-635)»). Итог книги (л. 514об): умерло 90 м / 82 ж.
# ai:
# ai: Прочитана вся часть третья.
# ai:
# ai: Вычитано владельцем 31.12.2026, кроме № 73 ж, № 82 ж и № 88 м: их вынес ИИ позже, ждут вычитки.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE)

nizhnyaya_vereya_deaths_1839 = death_records(
    "ГАВО", "556", "106", "635", "Нижняя Верея", "Успенская",
    1839,
    *page("502об",
          *death_month(Month.JANUARY,
                       # ai: 🔴🔴 «Меленковской округи казеннаго вѣдомства деревни Нижней Верьи Солдатки **Варвары
                       # ai: Силантьевой** сынъ младенецъ Павелъ», 17 дней, отъ колотья. Варвара
                       # ai: Силантьева — вторая жена Савватея Никитина по РС-10 1857 г. (двор 35, 42 г. ⇒ ок.
                       # ai: 1815): в 1839 г. она **солдатка**, то есть замужем за рекрутом прежде Савватея.
                       # ai: Сила Абрамовъ (МК 1837 № 142 м, 1839 № 107 ж) по возрасту ей, скорее всего, не отец
                       death(1, Gender.MALE, 1, 3,
                             deceased=person("Павелъ"),
                             age="17 дней",
                             relatives=[relative(person("Варвара", "Силантьева", status=SOLDIER_WIFE), Relationship.MOTHER)],
                             cause_of_death=PLEURISY),
                       ),
          ),
    *page("505об",
          *death_month(Month.FEBRUARY,
                       # ai: В ИР 1838 (двор 335) у Герасима, сына Авдея Иванова, дочь Анна 3 мес
                       death(12, Gender.FEMALE, 22, 24,
                             deceased=person("Анна"),
                             age=1,
                             relatives=[relative(person("Герасимъ", "Авдевъ"), Relationship.FATHER)],
                             cause_of_death=PLEURISY),
                       ),
          ),
    *page("507об",
          *death_month(Month.APRIL,
                       death(26, Gender.MALE, 14, 16,
                             deceased=person("Семенъ", "Григорьевъ"),
                             age=67,
                             cause_of_death="желтуха"),
                       ),
          ),
    *page("511об",
          *death_month(Month.JULY,
                       death(67, Gender.MALE, 12, 14,
                             deceased=person("Трофимъ"),
                             age=2,
                             relatives=[relative(person("Ѳедотъ", "Ѳедоровъ"), Relationship.FATHER)],
                             cause_of_death=SMALLPOX),
                       ),
          ),
    *page("512об",
          *death_month(Month.SEPTEMBER,
                       # ai: В ИР 1838 (двор 328) у Калинника, сына Пимена Степанова, дочь Васса 3 лет
                       death(72, Gender.FEMALE, 21, 23,
                             deceased=person("Васса"),
                             age=4,
                             relatives=[relative(person("Калина", "Пиминовъ"), Relationship.FATHER)],
                             cause_of_death=SMALLPOX),
                       # ai: «Онаго вѣдомства и деревни крестьянина Ипполита Ефимова дочь Ѳедосья»; «онаго» — казеннаго, деревня —
                       # ai: Нижняя Верея, как в № 72. Возраст в книге не проставлен. В ИР 1838 (двор 331) Ѳедосьи у Ипполита
                       # ai: Ефимова нет. Чтение ИИ 31.12.2026
                       death(73, Gender.FEMALE, 21, 23,
                             deceased=person("Ѳедосья"),
                             relatives=[relative(person("Ипполитъ", "Ефимовъ"), Relationship.FATHER)],
                             cause_of_death=PLEURISY,
                             reviewed=False),
                       ),
          ),
    *page("513об",
          *death_month(Month.OCTOBER,
                       death(84, Gender.MALE, 15, 17,
                             deceased=person("Иванъ"),
                             age="½",
                             relatives=[relative(person("Климъ", "Яковлевъ"), Relationship.FATHER)],
                             cause_of_death=PLEURISY),
                       # ai: «Казеннаго вѣдомства деревни Нижней Верьи крестьянина Емельяна Анисимова жена Авдотья Ильина». В ИР
                       # ai: 1838 — двор 322, жена Емельяна Анисимова. Чтение ИИ 31.12.2026
                       death(82, Gender.FEMALE, 26, 28,
                             deceased=person("Авдотья", "Ильина"),
                             age=40,
                             relatives=[relative(person("Емельянъ", "Анисимовъ"), Relationship.HUSBAND)],
                             cause_of_death=PLEURISY,
                             reviewed=False),
                       ),
          *death_month(Month.NOVEMBER,
                       # ai: «Казеннаго вѣдомства деревни Нижней Верьи крестьянинъ Максимъ Григорьевъ холостъ». В ИР 1838
                       # ai: (двор 334) он брат Симеона Григорьева, 66 лет, тоже «холостъ». Чтение ИИ 31.12.2026
                       death(88, Gender.MALE, 23, 25,
                             deceased=person("Максимъ", "Григорьевъ"),
                             age=67,
                             cause_of_death=SUFFOCATION,
                             comment="«Холостъ»",
                             reviewed=False),
                       ),
          ),
    defaults=DEFAULTS,
)
