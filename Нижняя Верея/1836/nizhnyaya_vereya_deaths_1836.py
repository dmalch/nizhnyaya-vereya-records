from verso.ru.dsl import (Gender, Month, RecordDefaults, death, death_month, death_records, page,
                          person)
from verso.ru.dsl.causes_of_death import FEVER, SUFFOCATION
from verso.ru.dsl.statuses import KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_MALE

# ai: Метрическая книга Николаевской церкви с. Степанькова за 1836 г., часть третья. **ГАВО ф. 556 оп. 106 д. 600,
# ai: лл. 28–31** (альбом «Степаньково 1836 (ГАВО 556-106-600)»). Прочитана вся часть 28.12.2026: 41 м и 46 ж, сходится съ
# ai: итогомъ книги; НВ — два погребенія, оба мужскія. Счетъ умершихъ — отдѣльно по полу; въ книгѣ одна дата
# ai: («Кто именно и когда померъ»). Погребенія НВ того же года есть и въ книгѣ Шиморскаго (д. 599, файлъ рядомъ).
# ai:
# ai: Обѣ записи вычитаны владѣльцемъ 29.12.2026.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE)

nizhnyaya_vereya_deaths_1836 = death_records(
    "ГАВО", "556", "106", "600", "Нижняя Верея", "Николаевская",
    1836,
    *page("28",
          *death_month(Month.JANUARY,
                       # ai: «Третьяго надесять числа Казенной деревни Нижней Вѣрьи крестьянинъ Иванъ Ѳедоровъ».
                       # ai: Не сынъ Ѳедора Иванова (Гусева): тотъ Иванъ родился въ концѣ 1833 г. и жилъ до 1912-го.
                       death(3, Gender.MALE, 13,
                             deceased=person("Иванъ", "Ѳедоровъ"),
                             age=27,
                             cause_of_death=FEVER),
                       ),
          ),
    *page("30",
          *death_month(Month.JUNE,
                       # ai: «Двадцать втораго числа Казенной деревни Нижней Вѣрьи крестьянинъ Пантелей Андрѣевъ».
                       # ai: Въ сказкѣ 1834 г. ему 68, сказка 1850 г. ставитъ смерть на 1837-й.
                       death(28, Gender.MALE, 22,
                             deceased=person("Пантелей", "Андрѣевъ"),
                             age=67,
                             cause_of_death=SUFFOCATION),
                       ),
          ),
    defaults=DEFAULTS,
)
