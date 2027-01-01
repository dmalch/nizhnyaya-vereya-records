# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, implied, mention, person

# ai: Отец братьев Ивана и Петра Антоновых Гусевых, которого перепись 1897 года (семья 3) не называет.
# ai: Это Антон Ксенофонтович сказки 1857 года (семья 18, № 11): его сын Иван, р. 18.06.1855, — глава
# ai: семьи в 1897-м. В сказке 1834 года (семья 18) ему 2 года.
person("anton_gusev_rs3_1897",
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member5", "anton_ksenofontovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member11", "anton_ksenofontovich_gusov"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member7", "anton_ksenofontovich"),
       implied("r1:Нижняя Верея/433-1-129/1897/household/3", "head", "ivan_antonovich_gusev"))

# ai: Сын Полуекта Абрамова, р. около 1782–1785: 11 лет в 1795 году (сказка 1811 года, Степаньково, семья
# ai: 17), 23 года в росписи 1805-го, 31 год в сказке 1816-го (семья 18), 49 лет — 1834-го, 72 года в сказке 1857-го (семья
# ai: 18). Жена Прасковья Панфилова названа с ним в 1805, 1806, 1812 и 1857 годах, в сказке 1816-го она
# ai: просто Прасковья; сын Ксенофонт — в 1806, 1816 и 1857-м. Отец Анны, умершей 13 лет в августе 1835 года.
# ai: Поручитель венчания 1819 года — он же: жених, Ипполит Ефимов, его двоюродный брат.
person("ivan_polievktovich_gusev",
       mention("r1:Степаньково/556-111-214/1805/household/6/member3", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/556-106-208/1806/birth/m4/father", "ivan_polievktovich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member3", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/556-106-298/1812/birth/m10/father", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member2", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member2", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/556-111-348/1835/death/f19/relative1", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/556-106-390/1819/marriage/5/witness1", "ivan_polievktovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member1", "ivan_polievktovich_gusov"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member1", "ivan_polievktovich"))

# ai: Жена Ивана Полуектова: 22 года в росписи 1805 года, 31 — в сказке 1816-го, 49 — 1834-го, 73 — 1857-го.
# ai: Мать Ксенофонта (1806) и Алексея (1812).
person("praskovja_pamfilovna_guseva",
       mention("r1:Степаньково/556-111-214/1805/household/6/member4", "praskovja_pamfilovna"),
       mention("r1:Нижняя Верея/556-106-208/1806/birth/m4/mother", "praskovja_pamfilovna"),
       mention("r1:Нижняя Верея/556-106-298/1812/birth/m10/mother", "praskovja_pamfilovna"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member8", "praskovja"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member9", "praskovja"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member2", "praskovja_pamfilovna_gusova"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member2", "praskovja_pamfilovna"))

# ai: Сын Ивана Полуектова и Прасковьи Панфиловой, крещён 26 января 1806 года. В сказке 1816 года ему 8
# ai: лет, 1834-го — 26, 1857-го — 49, то есть по сказкам он р. около 1808. Другого Ксенофонта у этих родителей
# ai: в прочитанных книгах нет; метрики 1807–1809 годов не прочитаны. Венчан в январе 1821 года с Соломеей
# ai: Максимовой, она же мать Авдотьи (1834) и Дмитрия (1836) и его жена в 1857-м. По крещению жениху 15 лет.
person("ksenofont_ivanovich_gusev",
       mention("r1:Нижняя Верея/556-106-208/1806/birth/m4/child", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member3", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member3", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/556-106-416/1821/marriage/2/groom", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f14/father", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m7/father", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member3", "ksenofont_ivanovich_gusov"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member3", "ksenofont_ivanovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f92/father", "ksenofont_ivanovich"))

# ai: Жена Ксенофонта Иванова: невеста 1821 года, девица из Коннова, мать Авдотьи (1834) и Дмитрия (1836); в сказке 1834 года
# ai: ей 28 лет, в сказке 1857-го — 51 год, то есть в год венчания около 15 лет.
person("salomeja_maksimovna_guseva",
       mention("r1:Нижняя Верея/556-106-416/1821/marriage/2/bride", "salomeja_maksimovna"),
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f14/mother", "salomeja_maksimovna"),
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m7/mother", "salomeja_maksimovna"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member11", "salomeja"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member4", "salomeja_maksimovna_gusova"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member4", "salomeja_maksimovna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f92/mother", "salomeja_maksimovna"))

# ai: Сын Ивана Полуектова: год в сказке 1816 года (семья 18), 19 лет — в сказке 1834-го, где при нём жена и
# ai: сын Иван 4 месяцев. Сказка 1857 года (семья 18) самого Фёдора
# ai: уже не называет, при Иване Полуектове живут его внук Иван Фёдоров, 23 лет, и мать внука Марья
# ai: Авдеева. Другого сына Фёдора у Ивана Полуектова в прочитанных книгах нет. Умер 23 сентября 1835 года: в
# ai: метрической книге Степанькова ему 22 года (по сказке 1834-го вышло бы 20–21), отец не назван. Сказка 1850
# ai: года (не вычитана) ставит его смерть на 1836-й, но среди умерших 1836 года в обоих приходах, Степаньковском и
# ai: Шиморском, Фёдора Иванова из деревни нет; Пантелея Андреева та же сказка тоже показывает умершим годом позже.
# ai: Иван Фёдоров, 27 лет, умерший 13 января 1836 года (Степаньково, № 3 м), — вероятно, другой человек: возраст не
# ai: подходит.
person("fedor_ivanovich_gusev_1815",
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member6", "fedor_ivanovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member7", "fedor_ivanovich"),
       mention("r1:Нижняя Верея/556-111-348/1835/death/m21/deceased", "fedor_ivanovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member21", "fedor"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member11", "fedor"))

# ai: Сын Ефима Абрамова: 12 лет в сказке 1816 года (семья 16), 30 — 1834-го, 53 — 1857-го (семья 17), то есть
# ai: р. около 1804. Венчан в феврале 1819 года с Аксиньей Леонтьевой, она же его жена в 1857-м. По
# ai: сказкам жениху выходит 14–15 лет, но имя, отчество и жена сходятся, а другого Ипполита Ефимова в
# ai: прочитанных книгах деревни нет. Отец Григория (1824) и Марьи (1834), мать та же Аксинья.
# ai: Крёстный Дмитрия (1836), сына своего двоюродного племянника Ксенофонта Иванова.
person("ippolit_efimovich_gusev",
       mention("r1:Нижняя Верея/301-5-371/1816/household/16/member2", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/556-106-390/1819/marriage/5/groom", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/556-106-453/1824/birth/m2/father", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f23/father", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m7/godfather", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member2", "ippolit_efimovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member1", "ippolit_efimovich_gusov"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/331/member1", "ippolit_efimovich"))

# ai: Жена Ипполита Ефимова: невеста 1819 года, девица из Коннова; мать Григория (1824) и Марьи (1834); в сказке 1834 года ей
# ai: 29 лет, в сказке 1857-го — 52.
person("ksenija_leontievna_guseva",
       mention("r1:Нижняя Верея/556-106-390/1819/marriage/5/bride", "ksenija_leontievna"),
       mention("r1:Нижняя Верея/556-106-453/1824/birth/m2/mother", "ksenija_leontievna"),
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f23/mother", "ksenija_leontievna"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member5", "ksenija"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member2", "ksenija_leontievna_gusova"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/331/member2", "ksenija_leontievna"))

# ai: Старший сын Ипполита Ефимова и Аксиньи: крещён 18 января 1824 года, 10 лет в сказке 1834 года (семья 16), 33 года 5 мес — в сказке
# ai: 1857-го (семья 17). Другого Григория Ипполитова в прочитанных книгах деревни нет.
person("grigorij_ippolitovich_gusev",
       mention("r1:Нижняя Верея/556-106-453/1824/birth/m2/child", "grigorij_ippolitovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member3", "grigorij_ippolitovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member3", "grigorij_ippolitovich_gusov"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/331/member3", "grigorij_ippolitovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f92/godfather", "grigorij_ippolitovich"))

# ai: Дочь Ипполита Ефимова и Аксиньи Леонтьевой: крещена 14 апреля 1834 года, в сказке, писанной тогда же, ей
# ai: 2 недели.
person("marija_ippolitovna_guseva",
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f23/child", "marija_ippolitovna"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member8", "marija_ippolitovna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/331/member6", "marija_ippolitovna"))

# ai: Сын Ксенофонта Иванова и Соломеи: 11 лет в сказке 1834 года (семья 18), 34 года 5 мес — в сказке
# ai: 1857-го (семья 18).
person("grigorij_ksenofontovich_gusev",
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member4", "grigorij_ksenofontovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member5", "grigorij_ksenofontovich_gusov"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member5", "grigorij_ksenofontovich"))

# ai: Дочь Ксенофонта Иванова и Соломеи Максимовой: крещена 12 февраля 1834 года. В сказке, писанной в апреле,
# ai: она единственная дочь, возраст — «мца», то есть один месяц.
person("evdokija_ksenofontovna_guseva",
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f14/child", "evdokija_ksenofontovna"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member12", "evdokija_ksenofontovna"))

# ai: Сын Ивана Полуектова: 7 лет в сказке 1816 года (семья 18); сказка 1834-го повторяет этот возраст и
# ai: говорит, что он умер в 1831 году.
person("efim_ivanovich_gusev_1809",
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member4", "efim_ivanovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member6", "efim_ivanovich"))

# ai: Жена Фёдора Ивановича и мать Ивана Фёдорова: 43 года в сказке 1857 года (семья 18). Сказка 1834-го зовёт
# ai: жену Фёдора Маврой, 22 лет, и это имя на скане ясное. Но возраст сходится, а Иван, которому тогда было 4
# ai: месяца, в росписи 1838 года назван сыном Марьи Авдеевой. Вдова Марья Авдеева — крёстная Павла, сына
# ai: Ивана Авдеева (октябрь 1839), по отчеству её брата; другой Марьи Авдеевой в росписи нет.
person("marija_avdeevna_guseva",
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member13", "mavra"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member20", "marija_avdeevna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member9", "marija_avdeevna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m120/godmother", "marija_avdeevna"),
       name=Name(aliases=["Мавра"]))

# ai: Дочь Ивана Полуектова: 12 лет в сказке 1834 года (семья 18), умерла 13 лет 29 августа 1835 года, отцом
# ai: назван Иван Полуевктов. Другой дочери Анны у него в прочитанных книгах нет.
person("anna_ivanovna_guseva_1822",
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member10", "anna_ivanovna"),
       mention("r1:Нижняя Верея/556-111-348/1835/death/f19/deceased", "anna_ivanovna"))

# ai: Дочь Ипполита Ефимова: 12 лет в сказке 1834 года (семья 16, Акулина). В росписи 1838 года (двор 328) она, 17 лет, жена
# ai: Андрея Калинникова. Крёстная Елисаветы, дочери Ксенофонта Иванова (август 1839), вместе с братом Григорием; перед именем
# ai: в книге стоит «женка».
person("akilina_ippolitovna_guseva",
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member6", "akilina_ippolitovna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/328/member9", "akilina_ippolitovna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f92/godmother", "akilina_ippolitovna"))

# ai: Дочь Ипполита Ефимова: 6 лет в сказке 1834 года (семья 16), 10 — в росписи 1838 года (двор 331).
person("glikerija_ippolitovna_guseva",
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member7", "glikerija_ippolitovna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/331/member4", "glikerija_ippolitovna"))
