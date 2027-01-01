# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Death, Known, Name, Reject, implied, mention, person

# ai: В рождении 1910 года отчество неразборчиво.
person("tatjana_fedorovna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m6/mother", "tatjana_fedorovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f9/mother", "tatjana_rova_ladugina"),
       reject=[Reject(Name(patronymic="?рова"))])

# ai: В рождении 1910 года отчество неразборчиво.
person("aleksej_vasilevich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m6/father", "aleksej_vasilevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f9/father", "aleksej_v_ladugin"),
       reject=[Reject(Name(patronymic="В?"))])

person("mihail_vasilevich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m5/child", "mihail_vasilevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/death/m2/deceased", "mihail_vasilevich_ladugin"))

# ai: Жена Власа Алексеева Ладугина: сказка 1857 года, семья 35, № 6 (20 лет), и перепись 1897 года,
# ai: семья 5, № 2 (55, «род. в д. Черничка»). Муж сходится: 22 года 5 мес в 1857, 63 в 1897.
# ai: Отчество расходится, и виноват писарь 1857 года: «Матрена Власова, Власа Алексеева жена» — он
# ai: повторил имя мужа в графе отчества. У соседних жён того же двора отчества нормальные
# ai: (Прасковья Николаева, Варвара Силантьева). Настоящее отчество даёт 1897 год — Иванова.
person("matrona_vlasovna_ladugina",
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member6", "matrona_vlasovna"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member2", "matrona_ivanovna_ladugina"),
       name=Name(patronymic="Ивановна", aliases=["Власовна"]))

# ai: Род. 20.06.1909 (зап. 2), ум. 24.09.1914 (зап. 3) пяти лет — возраст сходится с промежутком (5
# ai: лет 3 мес). Отчество отца в метрике смерти прочитано неуверенно («Иоаннов?»); Иоанна Иоаннова
# ai: Ладугина в селе нет вообще, а Иоанн Иосифов Ладугин назван отцом в другой записи о смерти той
# ai: же книги (1914, мужская № 2).
person("praskovja__ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f2/child", "praskovja_ivanovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1914/death/f3/deceased", "praskovja_ivanovna"))

# ai: Первая жена Андрея Леонтьевича, ум. до переписи 1897 года. Мать Ивана, р. 1892, — она же.
person("ksenija_vasilevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/m5/mother", "ksenija_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member8", "ksenija_vasilevna"))

# ai: Глава семьи 4 в переписи 1897 года (вдовец) и двора в 1916-м (ГАВО 431-2-715 л.34). Он же
# ai: восприемник 1910 года; умер 22.06.1919, 80 лет.
person("leontij_savvatievich_ladugin",
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member11", "leontij_savvatievich"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member1", "leontij_savvatievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m3/godfather", "leontij_savvatievich_ladugin"),
       mention("r1:Нижняя Верея/431-2-715/1916/household/4/member1", "leontij_savvatievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1919/death/m1/deceased", "leontij_savvatievich_ladugin"))

person("andrej_iosifovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/m3/father", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f4/father", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/13/member1", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f4/father", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m2/father", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f2/father", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f6/father", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/f6/relative1", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/marriage/4/witness2", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f9/father", "andrej_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/2/witness1", "andrej_iosifovich_ladugin"))

person("anna_filippovna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/m3/mother", "anna_filippovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f4/mother", "anna_filippovna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/13/member2", "anna_filippovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f4/mother", "anna_filippovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m2/mother", "anna_filippovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f2/mother", "anna_filippovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f6/mother", "anna_filippovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f9/mother", "anna_filippovna_ladugina"))

# ai: Сын 7 лет в переписи 1897 года, жених 1908 года (18 лет) и отец пятерых детей Прасковьи
# ai: Григорьевны — один человек. Восприемник у трёх своих сестёр, дочерей Андрея Иосифова и Анны
# ai: Филипповой; в 1904 и 1906 годах назван «крестьянский сын». Смерть — по Книге памяти
# ai: Нижегородской области.
person("vasilij_andreevich_ladugin",
       mention("r1:Нижняя Верея/433-1-129/1897/household/13/member3", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f2/godfather", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f6/godfather", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/marriage/1/groom", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f9/godfather", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f1/father", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f8/father", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m11/father", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1~май/father", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1925/birth/f1~июнь/father", "vasilij_andreevich_ladugin"),
       known=[Known(Death(Date(1941, 2, 3)))])

# ai: Дата смерти — из семейного древа, а не из книг села.
person("evdokija_andreevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f6/child", "evdokija_andreevna_ladugina"),
       known=[Known(Death(Date(1991, 7, 15)))])

person("elena_andreevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f4/child", "elena_andreevna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/13/member4", "elena_andreevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1912/marriage/2/bride", "elena_andreevna_ladugina"))

person("evdokija_alekseevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/m4/mother", "evdokija_alekseevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f1/mother", "evdokija_alekseevna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/7/member2", "evdokija_alekseevna_ladugina"))

person("iosif_savvatievich_ladugin",
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member12", "iosif_savvatievich"),
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/m4/father", "iosif_savvatievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f1/father", "iosif_savvatievich_ladugin"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/7/member1", "iosif_savvatievich_ladugin"))

person("marija_iosifovna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f1/child", "marija_iosifovna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/7/member8", "marija_iosifovna_ladugina"))

person("aleksandra_vasilevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/f6/mother", "aleksandra_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/f4/mother", "aleksandra_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m2/mother", "aleksandra_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f4/mother", "aleksandra_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m5/mother", "aleksandra_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1~авг/mother", "aleksandra_vasilevna_ladugina"))

person("aleksej_vladimirovich_ladugin",
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member5", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/f6/father", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/f4/father", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1906/marriage/1/witness3", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m2/father", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1909/marriage/2/witness2", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f4/father", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m5/father", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/2/witness2", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/5/witness2", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1~авг/father", "aleksej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1920/death/f1/relative1", "aleksej_vladimirovich_ladugin"))

person("andrej_vladimirovich_ladugin",
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member8", "andrej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m8/father", "andrej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f5/father", "andrej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m10/father", "andrej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m4/relative1", "andrej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f7/father", "andrej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/m1/father", "andrej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1920/death/m1~окт/relative1", "andrej_vladimirovich_ladugin"))

person("marija_matveevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m8/mother", "marija_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f5/mother", "marija_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m10/mother", "marija_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f7/mother", "marija_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/m1/mother", "marija_matveevna_ladugina"))

# ai: Не путать с `vasilij_andreevich_ladugin`.
person("vasilij_andreevich_ladugin_2",
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m10/child", "vasilij_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m4/deceased", "vasilij_andreevich_ladugin"))

# ai: Сын Алексея Никитина: 3 недели в сказке 1834 года (семья 33), 23 года 6 мес — в сказке 1857-го (семья 35).
# ai: Из возраста 1857 года выходил май 1834-го, позже самой сказки 1834 года, поэтому рождение закреплено годом.
person("kondratij_alekseevich",
       mention("r1:Нижняя Верея/301-5-495/1834/household/33/member4", "kondratij_alekseevich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member2", "kondratij_alekseevich"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/6/member1", "kondratij_alekseevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1911/death/m1/deceased", "kondratij_alekseevich_ladugin"),
       fixed=[Birth(Date(1834, circa=True))])

# ai: Сын Алексея Никитина и Екатерины Саввиной: 22 года 5 мес в сказке 1857 года (семья 35), 63 года в переписи
# ai: 1897-го (семья 5). Крещён 5 февраля 1836 года (Степаньково, № 6 м) под именем «Василей». Это одно лицо: в
# ai: росписи 1838 года (двор 346, не вычитана) у Алексея нет Василия, а Власу 2 года 4 мес; крещения Власа и смерти
# ai: Василия Алексеева в прочитанных книгах нет, а между двумя рождениями вышло бы всего 8 месяцев.
# ai: Не путать с двоюродным братом, Василием Савватеевичем (р. 1838).
person("vlas_alekseevich",
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m6/child", "vasilij_alekseevich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member5", "vlas_alekseevich"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member1", "vlas_alekseevich_ladugin"),
       name=Name(given="Влас", aliases=["Василий"]))

person("agrippina_fedorovna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m5/mother", "agrippina_fedorovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/m5/mother", "agrippina_fedorovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/f1/mother", "agrippina_fedorovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m8/mother", "agrippina_fedorovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m11/mother", "agrippina_fedorovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m5/mother", "agrippina_fedorovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1/mother", "agrippina_fedorovna_ladugina"))

person("aleksandra_matveevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/m7/mother", "aleksandra_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m2/mother", "aleksandra_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m3/mother", "aleksandra_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/m6/mother", "aleksandra_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f7/mother", "aleksandra_matveevna_ladugina"))

# ai: В переписи 1897 года один Андрей Леонтьев Ладугин, сын Леонтия. Рождение 1892 года — от первого
# ai: брака: жена Аксинья Васильева умерла молодой, около 1896 года он женился на Марии Дорофеевой.
person("andrej_leontievich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/m5/father", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member2", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f1/father", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/f4/father", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/death/f1/relative1", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f1/father", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1909/marriage/2/witness1", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m6/father", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m2/father", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1~окт/father", "andrej_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/m1~сент/father", "andrej_leontievich_ladugin"))

# ai: Р. 18.10.1896, «3 мес» в переписи 1897 года: один ребёнок, родители те же. Другая Анна Васильевна
# ai: Ладугина (ниже) — мать в 1899 и 1905 годах.
person("anna_vasilevna_ladugina_2",
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f5/child", "anna_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member7", "anna_vasilevna_ladugina"))

person("ekaterina_grigorevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f5/mother", "ekaterina_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member6", "ekaterina_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m5/mother", "ekaterina_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m5/mother", "ekaterina_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m3/mother", "ekaterina_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f3/mother", "ekaterina_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f3/mother", "ekaterina_grigorevna_ladugina"))

# ai: Отчество: Дорофеевна в метриках, Ерофеевна в переписи.
person("marija_erofeevna_ladugina",
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member4", "marija_erofeevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f1/mother", "marija_dorofeevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/f4/mother", "marija_dorofeevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f1/mother", "marija_dorofeevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m6/mother", "marija_dorofeevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m2/mother", "marija_dorofeevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1~окт/mother", "marija_dorofeevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/m1~сент/mother", "marija_dorofeevna_ladugina"),
       name=Name(aliases=["Ерофеевна"]))

person("natalja_jakovlevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f2/mother", "natalja_jakovlevna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member4", "natalja_jakovlevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/m3/mother", "natalja_jakovlevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m4/mother", "natalja_jakovlevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f4/mother", "natalja_jakovlevna_ladugina"))

# ai: Отчество: Иванович в метриках 1895 и 1908 годов, Ионович в 1899, 1901 и 1904-м. Взято
# ai: Иванович, второе чтение сохранено как вариант.
person("pavel_ionovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/m7/father", "pavel_ivanovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m2/father", "pavel_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m3/father", "pavel_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/m6/father", "pavel_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f7/father", "pavel_ivanovich_ladugin"),
       name=Name(aliases=["Ионович"]))

person("petr_iosifovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m5/father", "petr_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/m5/father", "petr_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/f1/father", "petr_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m8/father", "petr_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m11/father", "petr_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m5/father", "petr_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1/father", "petr_iosifovich_ladugin"))

# ai: Отчество Григорьевна — в записях 1908, 1912, 1914, 1918 и 1925 годов; в записи 1910 года оно
# ai: не прочитано.
person("praskovja_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1908/marriage/1/bride", "praskovja_grigorevna_panteleeva"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f1/mother", "praskovja_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f8/mother", "praskovja_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m11/mother", "praskovja_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1~май/mother", "praskovja_grigorevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1925/birth/f1~июнь/mother", "praskovja_grigorevna_ladugina"),
       name=Name(patronymic="Григорьевна"))

person("vasilij_leontievich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f5/father", "vasilij_leontievich_ladugin"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member3", "vasilij_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m5/father", "vasilij_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m5/father", "vasilij_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/death/m2/relative1", "vasilij_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m3/father", "vasilij_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f3/father", "vasilij_leontievich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f3/father", "vasilij_leontievich_ladugin"))

person("vladimir_vlasovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f2/father", "vladimir_vlasovich_ladugin"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member3", "vladimir_vlasovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/m3/father", "vladimir_vlasovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m4/father", "vladimir_vlasovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f4/father", "vladimir_vlasovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/death/f7/relative1", "vladimir_vlasovich_ladugin"))

person("aleksej_ivanovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m4/child", "aleksej_ivanovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m9/deceased", "aleksej_ivanovich_ladugin"))

person("anna_vasilevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m8/mother", "anna_vasilevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m1/mother", "anna_vasilevna_ladugina"))

# ai: Смерть 1912 № 2, «Анна Ивановна, 1 года», — его дочь, р. около 1911.
person("ivan_ionovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/m1/father", "ivan_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m8/father", "ivan_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f1/father", "ivan_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m5/father", "ivan_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1912/death/f2/relative1", "ivan_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m4/father", "ivan_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m9/relative1", "ivan_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1~май/father", "ivan_ionovich_ladugin"))

person("matrona_platonovna_ladugina",
       mention("r1:Нижняя Верея/433-1-129/1897/household/6/member3", "matrona_platonovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f5/mother", "matrona_platonovna_ladugina"))

# ai: В рождении 1916 года отчество другое: Ивановна.
person("pelageja_andreevna_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/m1/mother", "pelageja_andreevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m8/mother", "pelageja_andreevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f1/mother", "pelageja_andreevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m5/mother", "pelageja_andreevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m4/mother", "pelageja_andreevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1~май/mother", "pelageja_ivanovna_ladugina"),
       name=Name(aliases=["Ивановна"]))

person("prohor_kondratevich_ladugin",
       mention("r1:Нижняя Верея/433-1-129/1897/household/6/member2", "prohor_kondratevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f5/father", "prohor_kondratevich_ladugin"))

person("timofej_ionovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m8/father", "timofej_ionovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m1/father", "timofej_ionovich_ladugin"))

# ai: «Иоаннов?» в смерти 1914 года (зап. 3) — неуверенное чтение, а не вариант отчества: Иоанна
# ai: Иоаннова Ладугина в селе нет вообще, а в другой записи о смерти той же книги (мужская № 2)
# ai: отцом назван Иоанн Иосифов. Не путать с Иоанном Ионовичем (`ivan_ionovich_ladugin`), у
# ai: которого дети 1893–1916 годов: «Анна Ивановна, 1 года» (смерть 1912 № 2) — его дочь. Возраст
# ai: младенцев эта книга пишет в месяцах, так что «1» здесь — год, и это не его дочь Анна,
# ai: родившаяся 30.01.1912.
person("ivan_iosifovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f2/father", "ivan_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f1/father", "ivan_iosifovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1914/death/f3/relative1", "ivan_ioannov_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/m2/father", "ivan_iosifovich_ladugin"),
       reject=[Reject(Name(patronymic="Иоаннов?"))])

person("pelageja_matveevna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f2/mother", "pelageja_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f1/mother", "pelageja_matveevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/m2/mother", "pelageja_matveevna_ladugina"))

# ai: Жена Анна Ильинична, дети 1901, 1912 и 1918 годов (в 1912-м мать не названа). Глава двора в
# ai: 1916 году (ГАВО 431-2-714 л.66).
person("fedor_vladimirovich_ladugin",
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member6", "fedor_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/f7/father", "fedor_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m8/godfather", "fedor_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m2/father", "fedor_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/5/witness3", "fedor_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/431-2-714/1916/household/7/member1", "fedor_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/m1/godfather", "fedor_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1/father", "fedor_vladimirovich_ladugin"))

# ai: Муж Фёдор Владимирович, дети 1901 и 1918 годов.
person("anna_ilinichna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/f7/mother", "anna_ilinichna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1/mother", "anna_ilinichna_ladugina"))

person("ivan_andreevich_ladugin_2",
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/m1/child", "ivan_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1920/death/m1~окт/deceased", "ivan_andreevich_ladugin"))

# ai: Родился 25.11.1892 у Андрея Леонтьевича и Ксении; в переписи 1897 года — «внук и сын №2», 4
# ai: года, у Леонтия Савватиевича. Он же жених 1913 № 1 (20 лет, жена Пелагея Ивановна) и отец 1915
# ai: № 1: из двух Иванов Андреевичей 1892 года в переписи только он. Сына Андрея Иосифовича (1892 №
# ai: 3, р. 17.09.1892) в отцовской семье 13 нет, и у младших он ни разу не восприемник, в отличие
# ai: от Василия и Елены. На свадьбе среди поручителей дед жениха Леонтий (в записи «Савинов»);
# ai: первым, правда, назван Петр Осипов Ладугин.
person("ivan_andreevich_ladugin_3",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/m5/child", "ivan_andreevich_ladugin"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/4/member5", "ivan_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/1/groom", "ivan_andreevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/m1~март/father", "ivan_andreevich_ladugin"))

person("aleksandra_vladimirovna_ladugina",
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member9", "aleksandra_vladimirovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1906/marriage/1/bride", "aleksandra_vladimirovna_ladugina"))

person("aleksej_pavlovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-15/1920/birth/m1/child", "aleksej_pavlovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1920/death/m1/deceased", "aleksej_pavlovich_ladugin"))

person("anna_vladimirovna",
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f4/child", "anna_vladimirovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1904/death/f7/deceased", "anna_vladimirovna"))

person("grigorij_vladimirovich_ladugin",
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member10", "grigorij_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f4/godfather", "grigorij_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/f4/godfather", "grigorij_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m2/godfather", "grigorij_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1909/marriage/2/groom", "grigorij_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1925/birth/m1~март/father", "grigorij_vladimirovich_ladugin"))

person("pavel_petrovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-15/1920/birth/m1/father", "pavel_petrovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1920/death/m1/relative1", "pavel_petrovich_ladugin"))

person("sergej_vladimirovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/m3/child", "sergej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f4/godfather", "sergej_vladimirovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m10/godfather", "sergej_vladimirovich_ladugin"))

# ai: Сын Павла Ионова, р. 1895; в 1918 году записан «Ладугин-Витушкин».
person("andrej_pavlovich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/m7/child", "andrej_pavlovich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/m1~нояб/father", "andrej_pavlovich_ladugin-vitushkin"),
       name=Name(aliases=["Ладугин-Витушкин"]))

# ai: Сын Тимофея Ионова, р. 1899.
person("nikolaj_timofeevich_ladugin",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m8/child", "nikolaj_timofeevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m6/godfather", "nikolaj_timofeevich_ladugin"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1~май/godfather", "nikolaj_timofeevich_ladugin"))

# ai: Родилась в 1904 году, умерла в 1906-м, дочь Андрея Иосифовича.
person("aleksandra_andreevna_ladugina_1904",
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f2/child", "aleksandra_andreevna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/f6/deceased", "aleksandra_andreevna"))

# ai: Сын Никиты Сергеева: 20½ лет в сказке 1834 года (семья 33); в сказке 1857 года (семья 35) ему 43 года 11 мес (р. около 1813–1814), «Алексея Никитина
# ai: брат»; Варвара Силантьева названа его второй женой, а сын Василий — «от первой жены». Первая — Татьяна
# ai: Алексеева, с которой он венчан в январе 1830 года. По сказке жениху около 16 лет; другого Савватея
# ai: Никитина в прочитанных книгах деревни нет. Родился, вероятно, в Степанькове: семья перечислена
# ai: оттуда в 1828 году (сказка 1834 года, семья 33); метрика не найдена. Крёстный Марфы, дочери Никиты
# ai: Иванова (июнь 1839), — по имени и отчеству: другого Савватея Никитина в росписи 1838 года нет.
person("savvatij_nikitich",
       mention("r1:Нижняя Верея/556-106-524/1830/marriage/3/groom", "savvatij_nikitich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/33/member5", "savvatij_nikitich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member7", "savvatij_nikitich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f73/godfather", "savvatij_nikitich"),
       fixed=[Birth(place="Степаньково")])

# ai: Брат Савватея: 32 года в сказке 1834 года (семья 33), 55 лет — в сказке 1857-го (семья 35), где он глава. Поручитель на
# ai: венчании Савватея в 1830 году; родство там не названо, но другого Алексея Никитина в прочитанных
# ai: книгах деревни нет. Отец Василия (февраль 1836), мать — Екатерина Саввина.
person("aleksej_nikitich",
       mention("r1:Нижняя Верея/556-106-524/1830/marriage/3/witness2", "aleksej_nikitich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/33/member2", "aleksej_nikitich"),
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m6/father", "aleksej_nikitich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member1", "aleksej_nikitich"))

# ai: Жена Алексея Никитина: 27 лет в сказке 1834 года (семья 33), где отчества нет, мать Василия (февраль 1836).
# ai: Екатерина Саввина при Алексее Никитине и в росписи 1838 года (двор 346, не вычитана).
person("ekaterina_savvichna",
       mention("r1:Нижняя Верея/301-5-495/1834/household/33/member7", "ekaterina"),
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m6/mother", "ekaterina_savvichna"))

# ai: Отец Алексея и Савватея. Сказка 1857 года (семья 35) знает его только по отчеству сыновей, сказка 1834-го
# ai: (семья 33) называет: «Никита Сергѣевъ», перечислен из Степанькова в 1828 году, умер в 1829-м. Возраста сказка
# ai: не даёт. В метрике Степанькова 30 января 1830 года умер «деревни Нижней Вѣрьи крестьянинъ Никита Сергеевъ»,
# ai: 68 лет (556-106-524, л. 804, № 4; в DSL ещё нет) — вероятно, он; год в сказке тогда неточен. Возраст сходится с
# ai: Никитой Сергеевым из Степанькова в сказке 1811 года (двор 30): там ему 49.
person("nikita_sergeevich",
       mention("r1:Нижняя Верея/301-5-495/1834/household/33/member1", "nikita_sergeevich"),
       implied("r1:Нижняя Верея/301-5-787/1857/household/35", "head", "aleksej_nikitich"))

# ai: Первая жена Савватея Никитина: невеста 1830 года, девица из Коннова; в сказке 1834 года ей 19 лет, то есть
# ai: в год венчания около 15. В росписи 1838 года (двор 346, не вычитана) она названа полностью, 26 лет, детей при ней
# ai: нет; возраст со сказкой расходится. Мать Василия: в сказке 1857 года (семья 35) он «сын от первой жены». Самой
# ai: Татьяны там нет, её запись скрытая. Границы смерти — вывод из возрастов той же сказки: Василию 19 лет 5 мес
# ai: (р. 1838), Леонтию, сыну от второй жены, 14 лет 4 мес (р. 1843). Сказка 1850 года (семья 37, не вычитана) даёт
# ai: и дни: 14 мая 1838 и 15 июня 1843. Записи о смерти у нас нет: из этих лет прочитан целиком только 1839 год.
person("tatjana_alekseevna",
       mention("r1:Нижняя Верея/556-106-524/1830/marriage/3/bride", "tatjana_alekseevna"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/33/member9", "tatjana"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member15", "tatjana_alekseevna"),
       fixed=[Death(Date(1838, range='between', end_year=1843))])

# ai: 4 месяца в росписи 1838 года (двор 318), дочь Евстрата Никитина и Лукерьи Абрамовой; в сказке 1857 года ей 19 лет,
# ai: она жена Василия Савватеевича (двор 35). Другого Евстрата в записях деревни нет; среди дочерей, оставшихся в его
# ai: дворе в 1857 году, Татьяны нет. Вдове Татьяне Евстратовой Ладугиной в переписи 1897 года 60 лет; эта запись не
# ai: вычитана и в свод не внесена.
person("tatjana_evstratovna",
       mention("r1:Нижняя Верея/556-107-246/1838/household/318/member9", "tatjana_evstratovna"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/35/member10", "tatjana_evstratovna"))
