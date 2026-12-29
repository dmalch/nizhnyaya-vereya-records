from verso.ru.dsl import (Month, RecordDefaults, marriage, marriage_month, marriage_records, page,
                          person)
from verso.ru.dsl.statuses import (KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_GIRL,
                                   KAZENNYJ_PEASANT_MALE, KAZENNYJ_PEASANT_SON)

# ai: Метрическая книга Николаевской церкви с. Степанькова за 1830 г., часть вторая.
# ai: **ГАВО ф. 556 оп. 106 д. 524, л. 800** (альбом «Степаньково 1830 (ГАВО 556-106-524)»).
# ai: НВ ещё в приходѣ Степанькова (см. `../ARCHIVES.md`). Взята одна запись — рода Ладугиных.
# ai:
# ai: Найдено агентом, запись перечитана по скану; вычитано владельцем 28.12.2026.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE)

nizhnyaya_vereya_marriages_1830 = marriage_records(
    "ГАВО", "556", "106", "524", "Нижняя Верея", "Николаевская",
    1830,
    *page("800",
          *marriage_month(Month.JANUARY,
                          # ai: 🏆 **ПЕРВЫЙ БРАК САВВАТЕЯ НИКИТИНА** (линия Ладугиныхъ). «…Казенной деревни Нижней
                          # ai: Вѣри крестьянскій сынъ Саватей Никитинъ того жъ вѣдомства деревни Коннова съ
                          # ai: крестьянскою дѣвкою Татьяною Алексеевою по добровольному ихъ родителей ихъ согласію…
                          # ai: оба 1-мъ бракомъ», 13 генваря. Поручители «…крестьяне Иванъ Еремеевъ и
                          # ai: Алексей Никитинъ» (первый прежде читался «Іосифъ»; вычитка 28.12.2026) — второй,
                          # ai: по всей видимости, его брат (РС-10 1857, двор 35). Ивановъ Еремеевыхъ въ деревнѣ двое, братья
                          # ai: ок. 1776 и ок. 1780 г. р. (РС-6 1811, семья 4); который изъ нихъ поручитель, запись не говоритъ
                          # ai: ⇒ **Татьяна Алексеева — первая жена**, мать Василія («отъ первой жены», РС-10, ок.
                          # ai: 1838); вторая — Варвара Силантьева, мать Леонтія и Осипа. Невѣста — изъ Конново, как
                          # ai: и жены Ипполита Ефимова (1819) и Ксенофонта Иванова (1821)
                          marriage(3, 13,
                                   groom=person("Саватей", "Никитинъ", status=KAZENNYJ_PEASANT_SON),
                                   bride=person("Татьяна", "Алексеева", status=KAZENNYJ_PEASANT_GIRL, residence="Конново"),
                                   groom_marriage_num=1, bride_marriage_num=1,
                                   witness1=person("Иванъ", "Еремеевъ"),
                                   witness2=person("Алексей", "Никитинъ")),
                          ),
          ),
    defaults=DEFAULTS,
)
