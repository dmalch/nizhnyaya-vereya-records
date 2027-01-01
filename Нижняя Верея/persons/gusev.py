# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import Death, Known, Name, Reject, mention, person

person("praskovja_savvatievna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f2/mother", "praskovja_savvatievna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/3/member3", "praskovja_savvatievna_guseva"))

# ai: Р. 1856 (сказка 1857 года, семья 17; перепись 1897 года, семья 14, даёт 42 года), жена Мария
# ai: Дорофеева. Не путать с тёзкой р. 1891, женатым на Елене Павловне Здобновой:
# ai: `aleksandr_semenovich_gusev_1891`.
person("aleksandr_semenovich_gusev",
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member12", "aleksandr_semenovich_gusov"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f8/father", "aleksandr_semenovich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/14/member1", "aleksandr_semenovich_gusev"),
       name=Name(aliases=["Гусов"]))

# ai: Внук Ивана Полуектова: в сказке 1857 года (семья 18, № 17) ему 23 года 9 мес (р. 1834), в
# ai: переписи 1897 года (семья 11, № 1) — 64 года (р. 1833), «поденные заработки». В обеих жена
# ai: Мавра Дмитриевна, и опознание держится на ней: Гусевых и Ладугиных в селе слишком много, чтобы
# ai: имя что-то значило само по себе. Не путать с `ivan_fedorovich_gusev`, сыном Фёдора Григорьева,
# ai: р. 1879.
person("ivan_fedorovich_gusev_1833",
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member8", "ivan_fedorovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member17", "ivan_fedorovich"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/11/member1", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/death/m1/deceased", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member10", "ivan_fedorovich"))

# ai: Жена Ивана Фёдоровича (выше): 22 года в сказке 1857 года (семья 18, № 18), 62 — в переписи
# ai: 1897 года (семья 11, № 2).
person("mavra_dmitrievna_guseva",
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member18", "mavra_dmitrievna"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/11/member2", "mavra_dmitrievna_guseva"))

# ai: Жена Дмитрия Ксенофонтова и в сказке 1857 года (семья 18, № 15, 22 года; семья записана
# ai: «Гусов»), и в переписи 1897 года (семья 17, № 2). Муж сходится точно: 21 год 9 мес в 1857 году
# ai: и 63 года в 1897-м. Её собственный возраст в 1897 году — 52, то есть занижен примерно на 10
# ai: лет. Это не второй брак: вторая Феврония Афанасьевна у того же мужа была бы невозможным
# ai: совпадением, а по возрасту 1897 года ей было бы 12 лет в 1857-м.
person("fevronija_afanasievna_guseva",
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member15", "fevronija_afanasievna_gusova"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/17/member2", "fevronija_afanasievna_guseva"),
       name=Name(surname="Гусева", aliases=["Гусова"]))

# ai: Невеста венчания 1909 года (зап. 1; Елена Павлова Здобнова из Дмитриевых Гор, 16 лет) и мать в
# ai: рождениях 1913 (зап. 1) и 1918 (зап. 1) годов.
person("elena_pavlovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1909/marriage/1/bride", "elena_pavlovna_zdobnova"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f1/mother", "elena_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/m1/mother", "elena_pavlovna_guseva"))

# ai: Жених венчания 1909 года (зап. 1): 18 лет, первым браком, невеста Елена Павлова Здобнова из
# ai: Дмитриевых Гор, 16 лет. Он же отец в рождениях 1913 (зап. 1) и 1918 (зап. 1) годов — в обоих
# ai: мать Елена Павлова. Отчество в 1913 году записано «Иванов»; опознание держится на жене. Это не
# ai: `aleksandr_semenovich_gusev` (р. 1856, жена Мария Дорофеева). В самой записи 1909 года есть
# ai: оба: жених — Александр Семёнов Гусев, а поручитель — Александр Семионов Гусев, то есть
# ai: старший.
person("aleksandr_semenovich_gusev_1891",
       mention("r1:Нижняя Верея/2800-1-14/1909/marriage/1/groom", "aleksandr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f1/father", "aleksandr_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/m1/father", "aleksandr_gusev"),
       name=Name(patronymic="Семенович", aliases=["Иванович"]))

# ai: Сын Ксенофонта Иванова: в сказке 1857 года (семья 18, № 14) ему 21 год 9 мес (р. около 1836),
# ai: в переписи 1897 года (семья 17, № 1) — 63 года (р. около 1834); глава двора в 1916 году (ГАВО
# ai: 431-2-714 л.45). Смерть 1919 года (зап. 1, «Дмитрей Ксенофонтов Гусев», 72 года) — его же,
# ai: хотя ему было бы 83. Проверено по сказке (ГАВО 301-5-787, лл. 707об-736об): в мужской части
# ai: Нижней Вереи 49 дворов плюс дополнение, и Ксенофонт во всём селе один, с тремя сыновьями
# ai: (Григорий, Антон, Дмитрий). Другого Дмитрия Ксенофонтова, мальчика лет десяти, каким был бы
# ai: человек 1847 года рождения, в сказке нет. После 1919-го Дмитрий в наших книгах не упоминается,
# ai: другой записи о его смерти в них нет: возраст в метрике 1919 года — ошибка писца. Оговорка: сказка
# ai: охватывает государственных крестьян; помещичьих дворов в Нижней Верее не видно. Крещение найдено:
# ai: родился 5 февраля 1836 года (Степаньково, № 7 м; сказка 1850 года называет 3 февраля), как и выходит по
# ai: сказке 1857 года; прежняя граница «1834–1836» больше не нужна.
person("dmitrij_ksenofontovich_gusev",
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m7/child", "dmitrij_ksenofontovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member14", "dmitrij_ksenofontovich_gusov"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/17/member1", "dmitrij_ksenofontovich_gusev"),
       mention("r1:Нижняя Верея/431-2-714/1916/household/5/member1", "dmitrij_ksenofontovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/death/m1~окт/deceased", "dmitrij_ksenofontovich_gusev"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/332/member8", "dmitrij_ksenofontovich"),
       name=Name(aliases=["Гусов"]))

# ai: Глава семьи 3 в переписи 1897 года и двора в 1916-м (ГАВО 431-2-714 л.65). Смерть — по метрике
# ai: 1917 года.
person("ivan_antonovich_gusev",
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member13", "ivan_antonovich_gusov"),
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f2/father", "ivan_antonovich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/3/member1", "ivan_antonovich_gusev"),
       mention("r1:Нижняя Верея/431-2-714/1916/household/6/member1", "ivan_antonovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1917/death/m1~сент/deceased", "ivan_antonovich_gusev"),
       name=Name(aliases=["Гусов"]))

# ai: Девица, глава двора в переписи 1897 года (семья 18) и в 1916 году (ГАВО 431-2-715 л.33).
person("anna_grigorevna_guseva",
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member7", "anna_grigorevna_gusova"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/18/member1", "anna_grigorevna_guseva"),
       mention("r1:Нижняя Верея/431-2-715/1916/household/3/member1", "anna_grigorevna_guseva"),
       known=[Known(Death(after=1916))])

# ai: Жена Александра Семёнова (перепись 1897 года, семья 14), в 1916 году глава двора (ГАВО
# ai: 431-2-716 л.15). «Дарофеева» в записи о рождении 1895 года (№ 8) — отчество, а не фамилия.
person("marija_dorofeevna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f8/mother", "marija_dorofeevna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/14/member2", "marija_dorofeevna_guseva"),
       mention("r1:Нижняя Верея/431-2-716/1916/household/2/member1", "marija_dorofeevna_guseva"),
       known=[Known(Death(after=1916))])

person("aleksandra_alekseevna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m3/mother", "aleksandra_alekseevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m4/mother", "aleksandra_alekseevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m6/mother", "aleksandra_alekseevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f7/mother", "aleksandra_alekseevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m8/mother", "aleksandra_alekseevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/f1/mother", "aleksandra_alekseevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1920/birth/f1/mother", "aleksandra_alekseevna_guseva"))

person("aleksej_fedorovich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/8/member3", "aleksej_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/f1/father", "aleksej_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m1/father", "aleksej_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m6/father", "aleksej_fedorovich_gusev"))

person("evdokija_fedorovna_guseva",
       mention("r1:Нижняя Верея/433-1-129/1897/household/8/member9", "evdokija_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/f1/mother", "evdokija_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m1/mother", "evdokija_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m6/mother", "evdokija_fedorovna_guseva"))

person("fedor_grigorevich_gusev",
       mention("r1:Нижняя Верея/301-5-787/1857/household/18/member8", "fedor_grigorevich_gusov"),
       mention("r1:Нижняя Верея/card/criminal/rsl01005432875-page-81/person", "fedor_grigorevich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f3/father", "fedor_grigorevich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/8/member1", "fedor_grigorevich_gusev"),
       mention("r1:Нижняя Верея/431-2-715/1916/household/1/member1", "fedor_grigorevich_gusev"),
       name=Name(aliases=["Гусов"]),
       known=[Known(Death(after=1916))])

# ai: Сын Семёна Ипполитова (перепись 1897 года, семья 2). Он же восприемник и глава двора 1916
# ai: года; последняя запись — рождение 1920 года.
person("fedor_semenovich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member5", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m3/father", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m4/father", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/death/m1/relative1", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m6/father", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f7/father", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/f8/relative1", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m8/father", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/431-2-714/1916/household/2/member1", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m2/godfather", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/f1/father", "fedor_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1920/birth/f1/father", "fedor_semenovich_gusev"))

# ai: Отчество: «Маркина» в метрике 1893 года, «Меркулова» в переписи 1897-го. Взято Марковна,
# ai: второе чтение сохранено как вариант.
person("nadezhda_markovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f3/mother", "nadezhda_markovna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/8/member2", "nadezhda_merkurievna_guseva"),
       name=Name(aliases=["Меркуриевна"]))

# ai: Муж Анны Павловой, дети 1899–1912 годов. Перепись 1897 года знает двух Павлов Ивановых
# ai: Гусевых: в семье 12 — глава, 27 лет (жена Евфросиния Кириллова, `pavel_ivanovich_gusev_2`), в
# ai: другой семье — внук 3 лет (`pavel_ivanovich_gusev_3`). Внук — точно другой человек: жених 1913
# ai: № 4 (19 лет, первым браком) не мог быть отцом детей 1899 и 1905 годов. Был ли глава семьи 12
# ai: этим Павлом, не решено: жена у него другая.
person("pavel_ivanovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f7/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m6/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/m1/relative1", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m4/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m4/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m5/relative1", "pavel_ivanovich_gusev"))

person("petr_pavlovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m4/child", "petr_pavlovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m5/deceased", "petr_pavlovich_gusev"))

# ai: Фамилия в сказке 1857 года — «Гусов». В сказке 1834 года (семья 16) ему 3 года.
person("semen_ippolitovich_gusev",
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member4", "semen_ippolitovich"),
       mention("r1:Нижняя Верея/301-5-787/1857/household/17/member9", "semen_ippolitovich_gusov"),
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f6/father", "semen_ippolitovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f6/father", "semen_ippolitovich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member1", "semen_ippolitovich_gusev"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/331/member5", "semen_ippolitovich"),
       name=Name(aliases=["Гусов"]))

person("alek_filippovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1894/birth/m1/mother", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f4/mother", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member9", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/m3/mother", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m4/mother", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m1/mother", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m7/mother", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/f3/mother", "aleksandra_filippovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f14/mother", "aleksandra_filippovna_guseva"))

# ai: Сын Семёна Ипполитова (перепись 1897 года, семья 2), р. 1892.
person("aleksej_semenovich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member7", "aleksej_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f5/father", "aleksej_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m9/father", "aleksej_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~d/father", "aleksej_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1925/birth/f1~май/father", "aleksej_semenovich_gusev"))

person("anisja_grigorevna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1908/marriage/4/bride", "anisja_grigorevna_kudysova"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m5/mother", "anisja_grigorevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f8/mother", "anisja_grigorevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f9/mother", "anisja_grigorevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/m1~февр/mother", "anisja_grigorevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/f1~июнь/mother", "anisja_grigorevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1/mother", "anisja_grigorevna_guseva"))

person("dmitrij_fedorovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/m2/father", "dmitrij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1904/death/m4/relative1", "dmitrij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f9/father", "dmitrij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1907/death/f1/relative1", "dmitrij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m5/father", "dmitrij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m3/father", "dmitrij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m6/father", "dmitrij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m2/relative1", "dmitrij_fedorovich_gusev"))

person("evdokija_ivanovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f5/mother", "evdokija_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m9/mother", "evdokija_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~d/mother", "evdokija_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1925/birth/f1~май/mother", "evdokija_ivanovna_guseva"))

person("ivan_semenovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1894/birth/m1/father", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f4/father", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member3", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/m3/father", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/m4/father", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m1/father", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m7/father", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/f3/father", "ivan_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f14/father", "ivan_semenovich_gusev"))

person("marija_ivanovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/m2/mother", "marija_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f9/mother", "marija_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m5/mother", "marija_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m3/mother", "marija_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m6/mother", "marija_ivanovna_guseva"))

person("mihail_stepanovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f3/father", "mihail_stepanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f12/father", "mihail_stepanovich_gusev"))

person("neonilla_ksenofontovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f6/mother", "neonilla_ksenofontovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f6/mother", "neonilla_ksenofontovna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member2", "neonilla_ksenofontovna_guseva"))

person("pelageja_andreevna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f3/mother", "pelageja_andreevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f12/mother", "pelageja_andreevna_guseva"))

person("vasilij_avraamovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1908/marriage/4/groom", "vasilij_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m5/father", "vasilij_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/death/m1/relative1", "vasilij_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f8/father", "vasilij_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f9/father", "vasilij_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/m1~февр/father", "vasilij_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1917/birth/f1~июнь/father", "vasilij_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1/father", "vasilij_avraamovich_gusev"))

person("adrian_arhippovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1894/birth/f2/father", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/f5/father", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m2/father", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/m7/relative1", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/f5/father", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m8/father", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/death/m2/relative1", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m8/father", "adrian_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m7/relative1", "adrian_arhippovich_gusev"))

person("aleksej_filippovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m4/father", "aleksej_filippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/f9/father", "aleksej_filippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m4/father", "aleksej_filippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f4/father", "aleksej_filippovich_gusev"),
       mention("r1:Нижняя Верея/card/wwi/chelovek_gospital545998/person", "aleksej_filippovich_gusev"))

person("anastasija_pankratievna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1894/birth/f2/mother", "anastasija_pankratievna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/f5/mother", "anastasija_pankratievna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m2/mother", "anastasija_pankratievna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/f5/mother", "anastasija_pankratievna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m8/mother", "anastasija_pankratievna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m8/mother", "anastasija_pankratievna_guseva"))

person("anna_ionovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m7/mother", "anna_ionovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f7/mother", "anna_ionovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m6/mother", "anna_ionovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f6/mother", "anna_ionovna_guseva"))

# ai: Анна Павлова Клопова — невеста ноября 1913 года (17 лет, первым браком) и мать детей 1914–1920
# ai: годов. Не путать со старшей тёзкой, `anna_pavlovna_guseva_2`.
person("anna_pavlovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/4/bride", "anna_pavlovna_klopova"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f10/mother", "anna_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/m1/mother", "anna_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/f2/mother", "anna_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1920/birth/f1~май/mother", "anna_pavlovna_guseva"))

# ai: Старшая Анна Павлова — жена старшего Павла, мать детей 1899–1912 годов. Отдельный человек: невеста
# ai: 1913 года венчалась первым браком. Ни года рождения, ни девичьей фамилии источники не дают.
person("anna_pavlovna_guseva_2",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f7/mother", "anna_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m6/mother", "anna_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m4/mother", "anna_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m4/mother", "anna_pavlovna_guseva"))

person("anna_petrovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f2/child", "anna_petrovna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/3/member6", "anna_petrovna_guseva"))

# ai: Во всех записях муж — Василий Семёнович.
person("anna_trofimovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1904/marriage/3/bride", "anna_trofimovna_sofonova"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m4/mother", "anna_trofimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m6/mother", "anna_trofimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f10/mother", "anna_trofimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m1/mother", "anna_trofimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1~июнь/mother", "anna_trofimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m2/mother", "anna_trofimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~c/mother", "anna_trofimovna_guseva"))

person("efim_maksimovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/f6/father", "efim_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f5/father", "efim_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/f2/father", "efim_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m2/father", "efim_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f3/father", "efim_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f7/father", "efim_maksimovich_gusev"))

person("evdokija_ilinichna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/f6/mother", "evdokija_ilinichna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f5/mother", "evdokija_ilinichna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/f2/mother", "evdokija_ilinichna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m2/mother", "evdokija_ilinichna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/f3/mother", "evdokija_ilinichna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f7/mother", "evdokija_ilinichna_guseva"))

person("evdokija_jakovlevna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/f2/mother", "evdokija_jakovlevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f2/mother", "evdokija_jakovlevna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/3/member4", "evdokija_jakovlevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f1/mother", "evdokija_jakovlevna_guseva"))

person("fedor_ivanovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m6/child", "fedor_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/death/m1/deceased", "fedor_ivanovich_gusev"))

person("ivan_adrianovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m8/child", "ivan_adrianovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m7/deceased", "ivan_adrianovich_gusev"))

# ai: Сын Фёдора Григорьева, р. 1879 (перепись 1897 года, семья 8). Не путать с
# ai: `ivan_fedorovich_gusev_1833`.
person("ivan_fedorovich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/8/member4", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m7/father", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f7/father", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/death/f3/relative1", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m6/father", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f6/father", "ivan_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/death/m1/relative1", "ivan_fedorovich_gusev"))

person("mihail_arhippovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f4/father", "mihail_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f9/father", "mihail_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f6/father", "mihail_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m1/father", "mihail_arhippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f8/father", "mihail_arhippovich_gusev"))

person("natalja_petrovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/f2/child", "natalja_petrovna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/3/member5", "natalja_petrovna_guseva"))

person("olga_petrovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m4/mother", "olga_petrovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/f9/mother", "olga_petrovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m4/mother", "olga_petrovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f4/mother", "olga_petrovna_guseva"))

person("pavel_adrianovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m8/child", "pavel_adrianovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/death/m2/deceased", "pavel_adrianovich_gusev"))

person("petr_antipovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/f2/father", "petr_antipovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/f2/father", "petr_antonovich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/3/member2", "petr_antonovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f1/father", "petr_antonovich_gusev"),
       name=Name(patronymic="Антонович", aliases=["Антипович"]))

person("praskovja_porf_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1893/birth/f4/mother", "praskovja_porfirevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f9/mother", "praskovja_porfirevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1897/birth/f6/mother", "praskovja_porfirevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m1/mother", "praskovja_porf_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f8/mother", "praskovja_porfirevna_guseva"),
       reject=[Reject(Name(patronymic="Порф?"))])

person("semen_pavlovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m6/child", "semen_pavlovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/m1/deceased", "semen_pavlovich_gusev"))

person("taras_maksimovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/f1/father", "taras_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/m5/father", "taras_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/m3/father", "taras_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/m2/father", "taras_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f6/father", "taras_maksimovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m10/father", "taras_maksimovich_gusev"))

person("tatjana_makarovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1892/birth/f1/mother", "tatjana_makarovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/m5/mother", "tatjana_makarovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1896/birth/m3/mother", "tatjana_makarovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1898/birth/m2/mother", "tatjana_makarovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f6/mother", "tatjana_makarovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/m10/mother", "tatjana_makarovna_guseva"))

person("tatjana_vasilevna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/f7/mother", "tatjana_vasilevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m13/mother", "tatjana_vasilevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f9/mother", "tatjana_vasilevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~b/mother", "tatjana_vasilevna_guseva"))

person("vasilij_adrianovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m2/child", "vasilij_adrianovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/m7/deceased", "vasilij_adrianovich_gusev"))

person("vasilij_fedorovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1905/birth/f7/father", "vasilij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m13/father", "vasilij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f9/father", "vasilij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~b/father", "vasilij_fedorovich_gusev"))

# ai: Жена во всех рождениях его детей и в браке 1904 года — Анна Трофимовна.
person("vasilij_semenovich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member6", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1904/marriage/3/groom", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m4/father", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/m5/relative1", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m6/father", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f10/father", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/4/witness1", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m1/father", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m1~июнь/father", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/m2/father", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~c/father", "vasilij_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/death/f1~нояб/relative1", "vasilij_semenovich_gusev"))

person("aleksej_tarasovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f3/father", "aleksej_tarasovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1904/death/f2/relative1", "aleksej_tarasovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1904/death/f5/relative1", "aleksej_tarasovich_gusev"))

person("anna_kuzminichna_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/m8/mother", "anna_kuzminichna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m7/mother", "anna_kuzminichna_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f3/mother", "anna_kuzminichna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~e/mother", "anna_kuzmina_guseva"),
       reject=[Reject(Name(surname="Гусев?")), Reject(Name(patronymic="Кузьмина?"))])

person("anna_mihajlovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f3/mother", "anna_mihajlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1904/death/f2/deceased", "anna_mihajlovna_guseva"))

# ai: В метрике 1899 года фамилия двойная: «Гусев-Ильинев».
person("boris_avraamovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f3/father", "boris_avraamovich_gusev-ilinev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/m4/relative1", "boris_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m8/father", "boris_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m2/father", "boris_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m2/father", "boris_avraamovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1~сент/father", "boris_avraamovich_gusev"),
       name=Name(surname="Гусев", aliases=["Ильинев"]))

person("elena_alekseevna",
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/f3/child", "elena_alekseevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1904/death/f5/deceased", "elena_alekseevna"))

person("elena_onisimovna_guseva",
       mention("r1:Нижняя Верея/433-1-129/1897/household/17/member5", "elena_onisimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m3/mother", "elena_onisimovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f1/mother", "elena_onisimovna_guseva"))

# ai: Её муж в метрике 1899 года записан с двойной фамилией: «Гусев-Ильинев».
person("evdokija_longinovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1899/birth/f3/mother", "evdokija_longinovna_gusev-ilineva"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m8/mother", "evdokija_longinovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m2/mother", "evdokija_longinovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m2/mother", "evdokija_longinovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/f1~сент/mother", "evdokija_longinovna_guseva"),
       name=Name(surname="Гусева", aliases=["Ильинева"]))

person("ivan_dmitrievich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m6/child", "ivan_dmitrievich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/m2/deceased", "ivan_dmitrievich_gusev"))

# ai: Имя отца в рождениях расходится: «Иван» в 1904 и 1919 годах, «Петр» в 1910-м (фамилия
# ai: прочитана неуверенно), «Исак» в 1913-м. Жена во всех четырёх записях — Анна Кузьминична,
# ai: отчество то же: один человек. «Петр» сохранён как вариант.
person("ivan_vasilevich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1904/birth/m8/father", "ivan_vasilevich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m7/father", "petr_vasilevich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/f3/father", "isaak_vasilevich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~e/father", "ivan_vasilevich_gusev"),
       name=Name(aliases=["Петр"]),
       reject=[Reject(Name(surname="Гусев?"))])

person("ivan_vasilevich_gusev_2",
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m5/child", "ivan_vasilevich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/death/m1/deceased", "ivan_vasilevich_gusev"))

person("vasilij_dmitrievich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/17/member3", "vasilij_dmitrievich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m3/father", "vasilij_dmitrievich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f1/father", "vasilij_dmitrievich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/f2/relative1", "vasilij_dmitrievich_gusev"))

person("ivan_vasilevich_gusev_3",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m4/child", "ivan_vasilevich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/m5/deceased", "ivan_vasilevich_gusev"))

person("vasilij_fedorovich_gusev_2",
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m4/child", "vasilij_fedorovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/death/m1/deceased", "vasilij_fedorovich_gusev"))

person("efrosinija_kirillovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f3/mother", "efrosinija_kirillovna_guseva"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/12/member2", "efrosinija_kirillovna_guseva"))

person("pavel_ivanovich_gusev_2",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f3/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/12/member1", "pavel_ivanovich_gusev"))

person("nikolaj_ivanovich_gusev_1900",
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m7/child", "nikolaj_ivanovich_gusev"))

# ai: Жена Анна Михайловна, дети 1907 и 1919 годов.
person("vasilij_filippovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m7/father", "vasilij_filippovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f3/father", "vasilij_filippovich_gusev"))

# ai: Муж Василий Филиппович, дети 1907 и 1919 годов. Не путать с тёзкой `anna_mihajlovna_guseva`:
# ai: её муж — Алексей Тарасов, и она умерла в 1904 году.
person("anna_mihajlovna_guseva_2",
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m7/mother", "anna_mihajlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f3/mother", "anna_mihajlovna_guseva"))

person("marija_vasilevna_guseva",
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/f1~июль/mother", "marija_vasilevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/m1~окт/mother", "marija_vasilevna_guseva"))

# ai: Сын Семёна Ипполитова (перепись 1897 года, семья 2). Он же восприемник в шести записях
# ai: 1906–1914 годов; в записях 1906 и 1907 годов назван «крестьянский сын».
person("petr_semenovich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member8", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/m4/godfather", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1907/birth/m6/godfather", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f10/godfather", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/m6/godfather", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f5/godfather", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/m9/godfather", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/f1~июль/father", "petr_semenovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1918/birth/m1~окт/father", "petr_semenovich_gusev"))

# ai: Сын Михаила Архипова, р. 1901; к 1925 году сам отец.
person("aleksej_mihajlovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1901/birth/m1/child", "aleksej_mihajlovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/birth/m8/godfather", "aleksej_mihajlovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1925/birth/m1/father", "aleksej_mihajlovich_gusev"))

# ai: Родилась и умерла в 1906 году, дочь Василия Дмитриевича.
person("aleksandra_vasilevna_guseva_1906",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f1/child", "aleksandra_vasilevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1906/death/f2/deceased", "aleksandra_vasilevna"))

# ai: Родилась в 1906 году, умерла в 1907-м, дочь Дмитрия Фёдоровича. Возраст в записи о смерти — 4
# ai: месяца, на деле около восьми.
person("anastasija_dmitrievna_guseva_1906",
       mention("r1:Нижняя Верея/2800-1-14/1906/birth/f9/child", "anastasija_dmitrievna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1907/death/f1/deceased", "anastasija_dmitrievna"))

# ai: Родилась в 1909 году, умерла в 1910-м, дочь Ивана Фёдоровича.
person("ekaterina_ivanovna_guseva_1909",
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/f7/child", "ekaterina_ivanovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1910/death/f3/deceased", "ekaterina_ivanovna"))

# ai: Родилась в 1912 году, умерла в 1913-м, дочь Фёдора Семёновича.
person("marija_fedorovna_guseva_1912",
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/f7/child", "marija_fedorovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1913/death/f8/deceased", "marija_fedorovna"))

# ai: Родилась в 1914 году, умерла в 1916-м, дочь Павла Иоаннова.
person("aleksandra_pavlovna_guseva_1914",
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f10/child", "aleksandra_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1916/death/f1/deceased", "aleksandra_pavlovna"))

# ai: Родилась и умерла в 1919 году, дочь Василия Семёновича.
person("marija_vasilevna_guseva_1919",
       mention("r1:Нижняя Верея/2800-1-15/1919/birth/f1~c/child", "marija_vasilevna_guseva"),
       mention("r1:Нижняя Верея/2800-1-15/1919/death/f1~нояб/deceased", "marija_vasilevna"))

person("ivan_vasilevich_gusev_4",
       mention("r1:Нижняя Верея/433-1-129/1897/household/1/member6", "ivan_vasilevich_gusev"),
       mention("r1:Нижняя Верея/card/wwi/chelovek_donesenie13638130/person", "ivan_vasilevich_gusev"))

# ai: Один человек, р. около 1889 года: внук 7 лет в переписи 1897 года (р. 1890), крещён 11-летним
# ai: в феврале 1900 года (р. 1889), и он же на госпитальной карточке Первой мировой войны
# ai: 07.06.1917, 29 лет (р. 1888). Три приблизительных возраста расходятся на год, что для лет,
# ai: названных со слов, обычно.
person("aleksandr_ivanovich_gusev",
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member10", "aleksandr_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1900/birth/m1/child", "aleksandr_ivanovich_gusev"),
       mention("r1:Нижняя Верея/card/wwi/chelovek_gospital770654/person", "aleksandr_ivanovich_gusev"))

# ai: Младший Павел, р. 21.08.1894 (запись о рождении; внук 3 лет в переписи 1897). Жених ноября 1913
# ai: года (19 лет, первым браком). Старший тёзка — `pavel_ivanovich_gusev`.
person("pavel_ivanovich_gusev_3",
       mention("r1:Нижняя Верея/2800-1-14/1894/birth/m1/child", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/2/member11", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/4/groom", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f10/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/m1/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1916/death/f1/relative1", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1916/birth/f2/father", "pavel_ivanovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-15/1920/birth/f1~май/father", "pavel_ivanovich_gusev"))

# ai: Сын Дмитрия Феодорова Гусева и Марии Иоанновой. Восприемник у своих братьев: в 1908 и 1912
# ai: годах записан «крестьянский сын», в 1909 и 1912 — жителем Старой Вереи.
person("aleksandr_dmitrievich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1908/birth/m5/godfather", "aleksandr_dmitrievich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m3/godfather", "aleksandr_dmitrievich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m6/godfather", "aleksandr_dmitrievich_gusev"))

# ai: Дочь старших Павла Иоаннова Гусева и Анны Павловой (`pavel_ivanovich_gusev`), во всех трёх
# ai: записях «девица». В 1914 году крестит у младшей пары тех же имён; эта запись отнесена к ней по
# ai: имени, отчеству и брату рядом.
person("ekaterina_pavlovna_guseva",
       mention("r1:Нижняя Верея/2800-1-14/1909/birth/m4/godmother", "ekaterina_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m4/godmother", "ekaterina_pavlovna_guseva"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f10/godmother", "ekaterina_pavlovna_guseva"))

# ai: Сын старших Павла Иоаннова Гусева и Анны Павловой (`pavel_ivanovich_gusev`), «крестьянский
# ai: сын», брат Екатерины Павловны (выше): в обоих рождениях стоят вместе. Василий Павлов,
# ai: восприемник 29.05.1920 у Павла и Анны Гусевых, сюда не отнесён: он записан «Клипов», а Клиповы
# ai: и Клоповы в селе были.
person("vasilij_pavlovich_gusev",
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m4/godfather", "vasilij_pavlovich_gusev"),
       mention("r1:Нижняя Верея/2800-1-14/1914/birth/f10/godfather", "vasilij_pavlovich_gusev"))
