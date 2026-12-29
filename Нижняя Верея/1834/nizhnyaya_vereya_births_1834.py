from verso.ru.dsl import (Gender, Month, RecordDefaults, birth, birth_month, birth_records, page,
                          person)
from verso.ru.dsl.statuses import (KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_GIRL,
                                   KAZENNYJ_PEASANT_LEGAL_WIFE, KAZENNYJ_PEASANT_MALE,
                                   KAZENNYJ_PEASANT_WIFE)

# ai: Метрическая книга Николаевской церкви с. Степанькова за 1834 г., часть первая.
# ai: **ГАВО ф. 556 оп. 106 д. 573, лл. 147об–148об** (альбом «Степаньково 1834 (ГАВО 556-106-573)»).
# ai: Часть первая — 109 записей (52 м / 57 ж), сходится с итогом книги (л. 162). НВ ещё в приходѣ
# ai: Степанькова. Взяты две записи рода Гусевых. ⛔ Семёна Ипполитова (ок. 1831) в году нет.
# ai:
# ai: Найдено агентом, записи перечитаны по скану; вычитано владельцем 28.12.2026.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE, status_mother=KAZENNYJ_PEASANT_WIFE)

nizhnyaya_vereya_births_1834 = birth_records(
    "ГАВО", "556", "106", "573", "Нижняя Верея", "Николаевская",
    1834,
    *page("147об",
          *birth_month(Month.FEBRUARY,
                          # ai: Дочь Ксенофонта Иванова (двор 18 РС-10). «…Казенной деревни Нижней Вѣри у крестьянина
                          # ai: Ксенофонта Иванова и законной его жены Соломіи Максимовой родилась дочь Авдотья»,
                          # ai: 12 февраля; воспріемники «показанной деревни крестьянинъ Ананій Семеновъ и дѣвка Анна
                          # ai: Иванова» (кумъ прежде читался «Анисимъ»; вычитка 28.12.2026). ⚠ По чтению агента погребена 7 мѣс. 10 октября 1834 г. (ч. 3 ж. № 17) — не
                          # ai: сверено, в DSL не вынесено
                       birth(14, Gender.FEMALE, 12, 12,
                             child=person("Авдотья"),
                             father=person("Ксенофонтъ", "Ивановъ"),
                             mother=person("Соломія", "Максимова", status=KAZENNYJ_PEASANT_LEGAL_WIFE),
                             god_parent1=person("Ананій", "Семеновъ"),
                             god_parent2=person("Анна", "Иванова", status=KAZENNYJ_PEASANT_GIRL)),
                       ),
          ),
    *page("148об",
          *birth_month(Month.APRIL,
                       # ai: Дочь Ипполита Ефимова и Аксиньи Леонтьевой (линия Гусевых). «Четвертаго надесять числа
                       # ai: Казенной деревни Нижней Вѣри у крестьянина Ипполита Ефимова и законной его жены Аксиньи
                       # ai: Леонтьевой родилась дочь Марья»; воспріемники «показанной деревни крестьянинъ Пантелей
                       # ai: Андреевъ и дѣвка Палагея Ананьева». Имя (прежде «Мавра») и воспріемники — по вычитке
                       # ai: 26 и 28.12.2026; Марья и в РС-8 1834, ИР 1838, РС-9 1850. В РС-10 1857 г. её в дворе 17
                       # ai: нет (замужем или умерла)
                       birth(23, Gender.FEMALE, 14, 14,
                             child=person("Марья"),
                             father=person("Ипполитъ", "Ефимовъ"),
                             mother=person("Аксинья", "Леонтьева", status=KAZENNYJ_PEASANT_LEGAL_WIFE),
                             god_parent1=person("Пантелей", "Андреевъ"),
                             god_parent2=person("Палагея", "Ананьева", status=KAZENNYJ_PEASANT_GIRL)),
                       ),
          ),
    defaults=DEFAULTS,
)
