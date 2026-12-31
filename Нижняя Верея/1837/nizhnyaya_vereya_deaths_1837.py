from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import MEASLES, PLEURISY, THROAT
from verso.ru.dsl.statuses import (KAZENNYJ_PEASANT_DAUGHTER, KAZENNYJ_PEASANT_FEMALE,
                                   KAZENNYJ_PEASANT_GIRL, KAZENNYJ_PEASANT_MALE, SOLDIER_WIFE)

# ai: Метрическая книга Успенской церкви с. ШИМОРСКОГО за 1837 г., часть третья — погребения
# ai: «Казеннаго вѣдомства деревни Нижней Верьи». **ГАВО ф. 556 оп. 106 д. 611, лл. 169об–172**
# ai: (альбом «Шиморское 1837 (ГАВО 556-106-611)»). Прочитана вся часть третья; в графе одна
# ai: дата — дня смерти, погребенія книга не пишет.
# ai:
# ai: Все пять записей вычитаны владельцем 30.12.2026.

DEFAULTS = RecordDefaults(residence="Нижняя Верея", status_male=KAZENNYJ_PEASANT_MALE,
                          status_female=KAZENNYJ_PEASANT_FEMALE)

nizhnyaya_vereya_deaths_1837 = death_records(
    "ГАВО", "556", "106", "611", "Нижняя Верея", "Успенская",
    1837,
    *page("169об",
          *death_month(Month.FEBRUARY,
                       # ai: Та же солдатка Пелагея Ананьина родила Марью 25 генваря (ч. 1 № 15, л. 143об — там
                       # ai: она записана «деревни Верхней Верьи»); здесь — «Нижней Верьи». Одна из двух записей
                       # ai: ошибается деревней
                       death(8, Gender.FEMALE, 6,
                             deceased=person("Марья"),
                             age="3 недели",
                             relatives=[relative(person("Пелагея", "Ананьина", status=SOLDIER_WIFE), Relationship.MOTHER)],
                             cause_of_death=PLEURISY),
                       ),
          ),
    *page("170об",
          *death_month(Month.MAY,
                       # ai: «у дѣвки Марфы Семеновой сынъ младенецъ Максимъ» — сын дѣвки, отца книга не называет
                       death(21, Gender.MALE, 8,
                             deceased=person("Максимъ"),
                             age="2 недели",
                             relatives=[relative(person("Марфа", "Семенова", status=KAZENNYJ_PEASANT_GIRL), Relationship.MOTHER)],
                             cause_of_death=PLEURISY),
                       death(20, Gender.FEMALE, 21,
                             deceased=person("Гликерія"),
                             age=1,
                             relatives=[relative(person("Макарий", "Кириловъ"), Relationship.FATHER)],
                             cause_of_death=PLEURISY),
                       ),
          ),
    *page("171",
          *death_month(Month.JUNE,
                       # ai: «у крестьянина Ульяна Иванова пріемышъ Ольга» — пріемная дочь
                       death(28, Gender.FEMALE, 10,
                             deceased=person("Ольга", status=KAZENNYJ_PEASANT_DAUGHTER),
                             age=2,
                             relatives=[relative(person("Ульянъ", "Ивановъ"), Relationship.FOSTER_FATHER)],
                             cause_of_death=MEASLES),
                       ),
          ),
    *page("172",
          *death_month(Month.AUGUST,
                       death(34, Gender.MALE, 19,
                             deceased=person("Георгій"),
                             age="1½",
                             relatives=[relative(person("Макаръ", "Савельевъ"), Relationship.FATHER)],
                             cause_of_death=THROAT),
                       ),
          ),
    defaults=DEFAULTS,
)
