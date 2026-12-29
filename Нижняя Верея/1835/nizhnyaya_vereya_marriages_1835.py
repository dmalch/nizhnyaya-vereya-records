from verso.ru.dsl import Month, RecordDefaults, marriage, marriage_month, marriage_records, page, person
from verso.ru.dsl.statuses import (KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_GIRL, KAZENNYJ_PEASANT_MALE,
                                   KAZENNYJ_PEASANT_WIDOW)

# ai: Метрическая книга Николаевской церкви с. Степанькова за 1835 г., часть вторая. **ГАВО ф. 556 оп. 111 д. 348,
# ai: лл. 247–249** (альбом «Степаньково 1835 (ГАВО 556-111-348)»). Прочитана вся часть (22 брака) 07.11.2026; НВ —
# ai: два брака. Поручители записаны общимъ спискомъ, безъ стороны. Вѣнчалъ свящ. Василій Алексѣевъ Канторскій.
# ai: Вычитано владельцемъ 28.12.2026.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE)

nizhnyaya_vereya_marriages_1835 = marriage_records(
    "ГАВО", "556", "111", "348", "Нижняя Верея", "Николаевская",
    1835,
    *page("247",
          *marriage_month(Month.JANUARY,
                          # ai: Невѣста — вѣроятно, Варвара Силантьева, вторая жена Савватѣя Никитина (РС-10, дворъ 35): въ ИР
                          # ai: 1838 г. «Салдатка Варвара Силина» 22 лѣтъ, въ ИР 1855 г. жена Савватѣя — «Варвара Силина» 37.
                          # ai: Эти росписи не вычитаны, второй бракъ Варвары не найденъ, поэтому своды раздѣльны.
                          marriage(3, 13,
                                   groom=person("Маркъ", "Саввинъ"),
                                   groom_marriage_num=1,
                                   bride=person("Варвара", "Силина", status=KAZENNYJ_PEASANT_GIRL, residence="Высоково"),
                                   witness1=person("Трофимъ", "Флоровъ"),
                                   witness2=person("Евстигней", "Павловъ")),
                          ),
          ),
    *page("248",
          *marriage_month(Month.JULY,
                          # ai: Женихъ овдовѣлъ 20 марта (погреб. № 8 ж: «Петра Ефремова жена Анна Исаева», 29; отчество прежде
                          # ai: читалось «Ильева», вычитка 28.12.2026)
                          marriage(14, 1,
                                   groom=person("Петръ", "Ефремовъ"),
                                   groom_marriage_num=2,
                                   bride=person("Маланья", "Григорьева", status=KAZENNYJ_PEASANT_WIDOW, residence="Степаньково"),
                                   bride_marriage_num=2,
                                   witness1=person("Николай", "Яковлевъ"),
                                   witness2=person("Климъ", "Яковлевъ")),
                          ),
          ),
    defaults=DEFAULTS,
)
