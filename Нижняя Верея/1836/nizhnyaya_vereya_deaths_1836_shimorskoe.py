from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import DIARRHEA, PLEURISY
from verso.ru.dsl.statuses import (KAZENNYJ_PEASANT_BOY, KAZENNYJ_PEASANT_FEMALE,
                                   KAZENNYJ_PEASANT_MALE)

# ai: Метрическая книга Успенской церкви с. Шиморскаго за 1836 г., часть третья. **ГАВО ф. 556 оп. 106 д. 599,
# ai: лл. 388об–393об** (альбом «Шиморское 1836 (ГАВО 556-106-599)»). Прочитана вся часть 28.12.2026; НВ — два
# ai: погребенія, оба дѣтскія («казеннаго вѣдомства деревни Нижней верьи»). Счетъ умершихъ — отдѣльно по полу;
# ai: дата въ книгѣ одна. Погребенія НВ того же года есть и въ книгѣ Степанькова (д. 600, файлъ рядомъ).
# ai:
# ai: Обѣ записи вычитаны владѣльцемъ 29.12.2026.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE)

nizhnyaya_vereya_deaths_1836_shimorskoe = death_records(
    "ГАВО", "556", "106", "599", "Нижняя Верея", "Успенская",
    1836,
    *page("389об",
          *death_month(Month.MARCH,
                       # ai: «Тридцать перваго числа казеннаго вѣдомства деревни Нижней верьи у крестьянина Авива
                       # ai: Гурева дочь Дарья». Имя отца — по чтенію при 5×; Авивъ, сынъ Гурія Петрова, — въ ИР 1838 г.
                       # ai: (дворъ 339), Дарьи при немъ тамъ уже нѣтъ, а въ 1839 г. у него родилась другая Дарья.
                       death(27, Gender.FEMALE, 31,
                             deceased=person("Дарья"),
                             age=2,
                             relatives=[relative(person("Авивъ", "Гуревъ"), Relationship.FATHER)],
                             cause_of_death=PLEURISY),
                       ),
          ),
    *page("391об",
          *death_month(Month.AUGUST,
                       # ai: «Двадцать шестаго числа казеннаго вѣдомства деревни Нижней верьи у крестьянина Абрама Петрова
                       # ai: сынъ отрокъ Лука». Абрамъ Петровъ — въ ИР 1838 г. (дворъ 338), Луки при немъ уже нѣтъ.
                       death(41, Gender.MALE, 26,
                             deceased=person("Лука", status=KAZENNYJ_PEASANT_BOY),
                             age=7,
                             relatives=[relative(person("Абрамъ", "Петровъ"), Relationship.FATHER)],
                             cause_of_death=DIARRHEA),
                       ),
          ),
    defaults=DEFAULTS,
)
