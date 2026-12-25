# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import implied, mention, person

# ai: Отец братьев Ивана и Петра Антоновых Гусевых, которого перепись 1897 года (семья 3) не называет.
# ai: Это Антон Ксенофонтович сказки 1857 года (семья 18, № 11): его сын Иван, р. 18.06.1855, — глава
# ai: семьи в 1897-м.
person("anton_gusev_rs3_1897",
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member11", "anton_ksenofontovich_gusov"),
       implied("r1:Нижняя Верея/433-1-129/1897/household/3", "head", "ivan_antonovich_gusev"))
