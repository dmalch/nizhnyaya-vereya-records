# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Дочь Фёдора Григорьева, р. 1887; в 1912 году вышла за Воронцова. Восприемница у двоих детей брата
# ai: Ивана Фёдоровича (19 и 22 года) — ещё под девичьей фамилией.
person("elena_fedorovna_guseva",
       mention("r1:Нижняя Верея/433-1-129/1897/household/8/member8", "elena_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m7/godmother", "elena_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f7/godmother", "elena_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1912/marriage/3/bride", "elena_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f6/godmother", "elena_fedorovna_vorontsova"),
       name=Name(surname="Воронцова", maiden="Гусева"))
