# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import implied, mention, person

# ai: Отец братьев Ивана и Петра Антоновых Гусевых, которого перепись 1897 года (семья 3) не называет.
# ai: Это Антон Ксенофонтович сказки 1857 года (семья 18, № 11): его сын Иван, р. 18.06.1855, — глава
# ai: семьи в 1897-м.
person("anton_gusev_rs3_1897",
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member11", "anton_ksenofontovich_gusov"),
       implied("r1:Нижняя Верея/433-1-129/1897/household/3", "head", "ivan_antonovich_gusev"))

# ai: Сын Полуекта Абрамова, р. около 1782–1785: 11 лет в 1795 году (сказка 1811 года, Степаньково, семья
# ai: 17), 23 года в росписи 1805-го, 31 год в сказке 1816-го (семья 18), 72 года в сказке 1857-го (семья
# ai: 18). Жена Прасковья Панфилова названа с ним в 1805, 1806, 1812, 1816 и 1857 годах, сын Ксенофонт — в
# ai: 1806, 1816 и 1857-м. Поручитель венчания 1819 года — он же: жених, Ипполит Ефимов, его двоюродный
# ai: брат.
person("ivan_polievktovich_gusev",
       mention("r1:Степаньково/556-111-214/1805/household/6/member3", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/556-106-208/1806/birth/m4/father", "ivan_polievktovich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member3", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/556-106-298/1812/birth/m10/father", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member2", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/556-106-390/1819/marriage/5/witness1", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member1", "ivan_polievktovich_gusov"))

# ai: Жена Ивана Полуектова: 22 года в росписи 1805 года, 31 — в сказке 1816-го, 73 — в сказке 1857-го.
# ai: Мать Ксенофонта (1806) и Алексея (1812).
person("praskovja_pamfilovna_guseva",
       mention("r1:Степаньково/556-111-214/1805/household/6/member4", "praskovja_pamfilovna"),
       mention("r1:Нижняя Верея/556-106-208/1806/birth/m4/mother", "praskovja_pamfilovna"),
       mention("r1:Нижняя Верея/556-106-298/1812/birth/m10/mother", "praskovja_pamfilovna"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member8", "praskovja"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member2", "praskovja_pamfilovna_gusova"))

# ai: Сын Ивана Полуектова и Прасковьи Панфиловой, крещён 26 января 1806 года. В сказке 1816 года ему 8
# ai: лет, в сказке 1857-го — 49, то есть по сказкам он р. около 1808. Другого Ксенофонта у этих родителей
# ai: в прочитанных книгах нет; метрики 1807–1809 годов не прочитаны.
person("ksenofont_ivanovich_gusev",
       mention("r1:Нижняя Верея/556-106-208/1806/birth/m4/child", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member3", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member3", "ksenofont_ivanovich_gusov"))

# ai: Сын Ивана Полуектова: год в сказке 1816 года (семья 18). Сказка 1857 года (семья 18) самого Фёдора
# ai: уже не называет, при Иване Полуектове живут его внук Иван Фёдоров, 23 лет, и мать внука Марья
# ai: Авдеева. Другого сына Фёдора у Ивана Полуектова в прочитанных книгах нет.
person("fedor_ivanovich_gusev_1815",
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member6", "fedor_ivanovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member21", "fedor"))

# ai: Сын Ефима Абрамова: 12 лет в сказке 1816 года (семья 16), 53 — в сказке 1857-го (семья 17), то есть
# ai: р. около 1804. Венчан в феврале 1819 года с Аксиньей Леонтьевой, она же его жена в 1857-м. По
# ai: сказкам жениху выходит 14–15 лет, но имя, отчество и жена сходятся, а другого Ипполита Ефимова в
# ai: прочитанных книгах деревни нет.
person("ippolit_efimovich_gusev",
       mention("r1:Нижняя Верея/301-5-371/1816/household/16/member2", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/556-106-390/1819/marriage/5/groom", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member1", "ippolit_efimovich_gusov"))

# ai: Жена Ипполита Ефимова: невеста 1819 года, девица из Коннова; в сказке 1857 года ей 52 года.
person("ksenija_leontievna_guseva",
       mention("r1:Нижняя Верея/556-106-390/1819/marriage/5/bride", "ksenija_leontievna"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member2", "ksenija_leontievna_gusova"))
