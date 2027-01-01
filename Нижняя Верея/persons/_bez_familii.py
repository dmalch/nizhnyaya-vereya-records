# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Сын Дорофея Андреева из Степанькова: 33 года в сказке 1762 года, 65 — в 1795-м (сказка 1811 года,
# ai: семья 17). В обеих при нём сыновья Полуект и Ефим. В 1801 году переселён с семьёй в Нижнюю Верею.
person("avraam_dorofeevich",
       mention("r1:Степаньково/301-5-71/1762/household/_1/member3", "avraam_dorofeevich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member1", "avraam_dorofeevich"))

# ai: Старший сын Абрама Дорофеева: 15 лет в сказке 1762 года. В сказке 1811 года самого Андрея нет, назван
# ai: его сын: «Абрама внук Пантелей Андреев», 30 лет в 1795-м.
person("andrej_avraamovich",
       mention("r1:Степаньково/301-5-71/1762/household/_1/member5", "andrej_avraamovich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member7", "andrej"))

# ai: Сын Абрама Дорофеева: 13 лет в сказке 1762 года, 45 — в 1795-м (сказка 1811 года), 65 — в сказке
# ai: 1816-го, умер в 1822 году (сказка 1834 года, семья 18). В росписи 1805 года он записан «Васильевым», но это та же семья: ему 53 года, жена Евдокия,
# ai: сын Иван 23 лет, сноха Прасковья Панфилова.
person("polievkt_avraamovich",
       mention("r1:Степаньково/301-5-71/1762/household/_1/member6", "polievkt_avraamovich"),
       mention("r1:Степаньково/556-111-214/1805/household/6/member1", "polievkt_vasilevich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member2", "polievkt_avraamovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member1", "polievkt_avraamovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/18/member1", "polievkt_avraamovich"),
       name=Name(aliases=["Васильевич"]))

# ai: Жена Полуекта Абрамова: 51 год в росписи 1805 года, 63 — в сказке 1816-го.
person("evdokija_ivanovna_1753",
       mention("r1:Степаньково/556-111-214/1805/household/6/member2", "evdokija_ivanovna"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member7", "evdokija"))

# ai: Сын Абрама Дорофеева: 7 лет в сказке 1762 года, 39 — в 1795-м (сказка 1811 года, семья 18). В 1804
# ai: году вышел в меленковское купечество.
person("maksim_avraamovich",
       mention("r1:Степаньково/301-5-71/1762/household/_1/member7", "maksim_avraamovich"),
       mention("r1:Степаньково/301-3-161/1811/household/18/member1", "maksim_avraamovich"))

# ai: Младший сын Абрама Дорофеева: 2 года в сказке 1762 года, 34 — в 1795-м (сказка 1811 года), 54 — в
# ai: сказке 1816-го (семья 16), умер в 1821 году (сказка 1834 года, семья 16). Отец Ипполита.
person("efim_avraamovich",
       mention("r1:Степаньково/301-5-71/1762/household/_1/member8", "efim_avraamovich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member4", "efim_avraamovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/16/member1", "efim_avraamovich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/16/member1", "efim_avraamovich"))

# ai: Внук Абрама Дорофеева от сына Андрея: 30 лет в 1795 году (сказка 1811 года, семья 17), 50 — в
# ai: сказке 1816-го (семья 17), 68 — в сказке 1834-го. Крёстный Григория (1824) и Марьи (1834), детей своего двоюродного брата Ипполита Ефимова;
# ai: другого Пантелея Андреева в прочитанных книгах деревни нет.
# ai: Умер 22 июня 1836 года, 67 лет (Степаньково, № 28 м). Сказка 1850 года ставит его смерть на 1837-й.
person("pantelejmon_andreevich",
       mention("r1:Степаньково/301-3-161/1811/household/17/member6", "panteleimon_andreevich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/17/member1", "panteleimon_andreevich"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/17/member1", "panteleimon_andreevich"),
       mention("r1:Нижняя Верея/556-106-453/1824/birth/m2/godfather", "panteleimon_andreevich"),
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f23/godfather", "panteleimon_andreevich"),
       mention("r1:Нижняя Верея/556-106-600/1836/death/m28/deceased", "panteleimon_andreevich"))

# ai: Жена Пантелея Андреева: 45 лет в сказке 1816 года (семья 17), 63 — в сказке 1834-го (семья 17).
# ai: Отчества сказки не называют. В росписи 1838 года (двор 331) есть Авдотья Саввина, 67 лет, «тетка
# ai: Ипполитова дѣвка»: возраст подходит, но она названа девкой, поэтому не сведена.
person("evdokija_1771",
       mention("r1:Нижняя Верея/301-5-371/1816/household/17/member2", "evdokija"),
       mention("r1:Нижняя Верея/301-5-495/1834/household/17/member2", "evdokija"))

# ai: Племянник Григория Пантелеева: 21 год в 1795 году (сказка 1811 года, семья 1), в 1801-м переселён с
# ai: ним в Нижнюю Верею. Поручитель венчания 1821 года. В записи нет ни возраста, ни родства: свод держится на
# ai: имени и отчестве. Авдей Иванов 63 лет есть и в росписи 1838 года (двор 335, не вычитана) — возраст
# ai: сходится; другого Авдея Иванова в прочитанных книгах деревни нет.
person("avdej_ivanovich",
       mention("r1:Степаньково/301-3-161/1811/household/1/member5", "avdej_ivanovich"),
       mention("r1:Нижняя Верея/556-106-416/1821/marriage/2/witness2", "avdej_ivanovich"))

# ai: Поручитель на венчании Ксенофонта Иванова и Соломеи Максимовой (1821) и крёстный их дочери Авдотьи
# ai: (1834). Отец Василия (февраль 1839) и крёстный Ивана Емельянова (март 1839). Вероятно, это Ананий 38 лет, сын Семёна
# ai: Григорьева, росписи 1838 года (двор 334, не вычитана; жена Матрона Андреянова, как и в крещении 1839 года);
# ai: тогда он внук Григория Пантелеева и родня Авдея Иванова. Другого Анания Семёнова в прочитанных книгах
# ai: деревни нет.
person("ananij_semenovich",
       mention("r1:Нижняя Верея/556-106-416/1821/marriage/2/witness1", "ananij_semenovich"),
       mention("r1:Нижняя Верея/556-106-573/1834/birth/f14/godfather", "ananij_semenovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m24/father", "ananij_semenovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m39/godfather", "ananij_semenovich"))

# ai: Отец Павла, 9 лет, и Евгения, 2 лет, умерших в деревне 29 августа и 12 октября 1835 года. Отец
# ai: и Анны, умершей годовалой в феврале 1839 года. Вероятно, это Герасим 37 лет, сын Авдея Иванова, росписи 1838
# ai: года (двор 335, не вычитана): там при нём дочь Анна трёх месяцев. Другого Герасима Авдеева в росписи нет.
person("gerasim_avdeevich",
       mention("r1:Нижняя Верея/556-111-348/1835/death/m15/relative1", "gerasim_avdeevich"),
       mention("r1:Нижняя Верея/556-111-348/1835/death/m23/relative1", "gerasim_avdeevich"),
       mention("r1:Нижняя Верея/556-106-635/1839/death/f12/relative1", "gerasim_avdeevich"))

# ai: Муж Анны Исаевой, умершей 20 марта 1835 года, и вдовец, 1 июля того же года взявший вдову Маланью
# ai: Григорьеву из Степанькова. В росписи 1838 года (двор 321) — Пётр 32 лет, сын Ефрема
# ai: Иванова, при нём жена Меланья Григорьева, 26 лет.
person("petr_efremovich",
       mention("r1:Нижняя Верея/556-111-348/1835/death/f8/relative1", "petr_efremovich"),
       mention("r1:Нижняя Верея/556-111-348/1835/marriage/14/groom", "petr_efremovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/321/member3", "petr_efremovich"))

# ai: Крёстный Татьяны Емельяновой (январь 1837) и Ивана Козьмина (июнь 1837). Ни возраста, ни родства записи не
# ai: называют, свод держится на имени и отчестве: в росписи 1838 года (двор 323) Иван Еремеев в
# ai: деревне один, 64 лет. По сказке 1811 года (семья 4) Иванов, сыновей Еремея Фёдорова, было двое, около 1776 и
# ai: около 1780 года рождения; который из них поручитель 1830 года, неизвестно, поэтому тот сюда не сведён.
person("ivan_eremeevich",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f3/godfather", "ivan_eremeevich"),
       mention("r1:Нижняя Верея/556-106-611/1837/birth/m62/godfather", "ivan_eremeevich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/323/member1", "ivan_eremeevich"))

# ai: Сын Тихона Иванова: 22 года в 1795 году (сказка 1811 года, семья 40), в 1801-м переселён с отцом в Нижнюю
# ai: Верею. Поручитель на венчании Ипполита Ефимова (1819) и крёстный Павла, сына Алексея Павлова (октябрь 1837). В
# ai: этих двух записях нет ни возраста, ни родства: свод держится на имени и отчестве. В росписи 1838 года (двор 343, не вычитана) Андрей Тихонов один, 68 лет, а Алексей Павлов — его зять, Павел —
# ai: внук.
person("andrej_tihonovich",
       mention("r1:Степаньково/301-3-161/1811/household/40/member2", "andrej_tihonovich"),
       mention("r1:Нижняя Верея/556-106-390/1819/marriage/5/witness2", "andrej_tihonovich"),
       mention("r1:Нижняя Верея/556-106-611/1837/birth/m126/godfather", "andrej_tihonovich"))

# ai: Отец Михаила (ноябрь 1835, жена Аксинья Яковлева) и приёмный отец Ольги, умершей двух лет в июне 1837
# ai: года. В росписи 1838 года (двор 323) Ульян, 32 лет, с женой Ксенией Яковлевой — сын Ивана
# ai: Еремеева; другого Ульяна в деревне нет.
person("uljan_ivanovich",
       mention("r1:Нижняя Верея/556-111-348/1835/birth/m39/father", "julian_ivanovich"),
       mention("r1:Нижняя Верея/556-106-611/1837/death/f28/relative1", "julian_ivanovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/323/member3", "julian_ivanovich"))

# ai: Девка из Нижней Вереи: крёстная Анны, дочери Марка Иванова (январь 1837), и невеста Луки Фёдорова из Верхних
# ai: Верей (ноябрь 1837). В январе она ещё девица, поручитель невесты — Харлампий Степанов, по отчеству брат. Мать
# ai: той же Анны — тоже Ксения Степанова, но она замужем, это другая женщина.
person("ksenija_stepanovna",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f14/godmother", "ksenija_stepanovna"),
       mention("r1:Нижняя Верея/556-106-611/1837/marriage/50/bride", "ksenija_stepanovna"))

# ai: Девка, крёстная Дмитрия Ксенофонтова (февраль 1836) и Ивана Козьмина (июнь 1837). В росписи 1838 года (двор
# ai: 334, не вычитана) такая в деревне одна: Марфа 18 лет, дочь Анания Семёнова; у других Ананьевых в росписи
# ai: Марфы нет. Марфа Ананьина, крёстная двух крещений 1839 года (№ 24 и № 39), названа «женкой», поэтому сюда
# ai: не сведена.
person("marfa_ananievna",
       mention("r1:Нижняя Верея/556-106-600/1836/birth/m7/godmother", "marfa_ananievna"),
       mention("r1:Нижняя Верея/556-106-611/1837/birth/m62/godmother", "marfa_ananevna"),
       name=Name(aliases=["Ананьевна"]))

# ai: Крёстный Михаила, сына Ульяна Иванова (1835), и старший сын Никиты Яковлева, 22 лет, в росписи 1838 года
# ai: (двор 316). Другого Маркиана в деревне роспись не называет.
person("markian_nikitich",
       mention("r1:Нижняя Верея/556-111-348/1835/birth/m39/godfather", "markian_nikitich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/316/member3", "markian_nikitich"))

# ai: Вторая жена Петра Ефремова: вдова из Степанькова, венчалась с ним 1 июля 1835 года; в росписи 1838 года (двор 321) она
# ai: при нём, 26 лет, с пометой «находится в бегах».
person("melanija_grigorevna",
       mention("r1:Нижняя Верея/556-111-348/1835/marriage/14/bride", "melanija_grigorevna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/321/member5", "melanija_grigorevna"))

# ai: Сын Ивана Никонова: 12 лет в 1795 году (сказка 1811 года, семья 22), в 1801-м переселён в Нижнюю Верею. В росписи
# ai: 1838 года (двор 321) ему 57 лет; возраст сходится, другого Ефрема Иванова в росписи нет.
person("efrem_ivanovich",
       mention("r1:Степаньково/301-3-161/1811/household/22/member2", "efrem_ivanovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/321/member1", "efrem_ivanovich"))

# ai: Брат Ивана Никонова: 22 года в 1795 году (сказка 1811 года, семья 22), в 1801-м переселён в Нижнюю Верею. В росписи
# ai: 1838 года (двор 320) ему 66 лет, рядом, в дворе 321, племянник Ефрем.
person("jakov_nikonovich",
       mention("r1:Степаньково/301-3-161/1811/household/22/member4", "jakov_nikonovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/320/member1", "jakov_nikonovich"))

# ai: Старший сын Якова Никонова, 42 лет в росписи 1838 года (двор 320), там он Климент. Климом назван поручитель Петра
# ai: Ефремова, своего двоюродного племянника (1835), и отец Ивана, умершего полугода в октябре 1839 года. Другого Клима
# ai: или Климента в росписи нет.
person("kliment_jakovlevich",
       mention("r1:Нижняя Верея/556-111-348/1835/marriage/14/witness2", "kliment_jakovlevich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/320/member3", "kliment_jakovlevich"),
       mention("r1:Нижняя Верея/556-106-635/1839/death/m84/relative1", "kliment_jakovlevich"))

# ai: Младший сын Якова Никонова, 22 лет в росписи 1838 года (двор 320), и отец Ивана (март 1839). В обеих записях жена
# ai: Фёкла Ананьина.
person("emeljan_jakovlevich",
       mention("r1:Нижняя Верея/556-107-246/1838/household/320/member4", "emeljan_jakovlevich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m39/father", "emeljan_jakovlevich"))

# ai: Жена Емельяна Яковлева (выше).
person("fekla_ananievna",
       mention("r1:Нижняя Верея/556-107-246/1838/household/320/member10", "fekla_ananevna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m39/mother", "fekla_ananevna"))

# ai: Отец Татьяны (январь 1837) и хозяин двора 322 росписи 1838 года, 40 лет. В обеих записях жена Авдотья Ильина и дочь
# ai: Татьяна.
person("emeljan_onisimovich",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f3/father", "emeljan_onisimovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/322/member1", "emeljan_onisimovich"))

# ai: Жена Емельяна Анисимова (выше).
person("evdokija_ilinichna",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f3/mother", "evdokija_ilinichna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/322/member2", "evdokija_ilinichna"))

# ai: Крещена в январе 1837 года, в росписи 1838 года (двор 322) показана двух лет.
person("tatjana_emeljanovna",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f3/child", "tatjana_emeljanovna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/322/member11", "tatjana_emeljanovna"))

# ai: Старший сын Емельяна Анисимова, 22 лет в росписи 1838 года (двор 322), и отец Неонилы (октябрь 1839). В обеих записях
# ai: жена Матрона Павлова. Крёстный Ефима, сына Евстигнея Павлова (январь 1839), — по имени и отчеству: другого Алексея
# ai: Емельянова в росписи нет.
person("aleksej_emeljanovich",
       mention("r1:Нижняя Верея/556-107-246/1838/household/322/member3", "aleksej_emeljanovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f116/father", "aleksej_emeljanovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m11/godfather", "aleksej_emeljanovich"))

# ai: Жена Алексея Емельянова (выше), 21 года в росписи 1838 года. Не путать с девкой Матроной Павловой 24 лет из двора 327.
person("matrona_pavlovna_1817",
       mention("r1:Нижняя Верея/556-107-246/1838/household/322/member12", "matrona_pavlovna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f116/mother", "matrona_pavlovna"))

# ai: Сестра Алексея Емельянова, 18 лет в росписи 1838 года (двор 322), и крёстная его дочери Неонилы (октябрь 1839), там она
# ai: девица.
person("mavra_emeljanovna",
       mention("r1:Нижняя Верея/556-107-246/1838/household/322/member4", "mavra_emeljanovna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f116/godmother", "mavra_emeljanovna"))

# ai: Жена Ульяна Иванова: Аксинья в крещении Михаила (ноябрь 1835), Ксения, 33 лет, в росписи 1838 года (двор 323).
person("ksenija_jakovlevna",
       mention("r1:Нижняя Верея/556-111-348/1835/birth/m39/mother", "ksenija_jakovlevna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/323/member4", "ksenija_jakovlevna"))

# ai: Сын Емельяна Фёдорова: 36 лет в 1795 году (сказка 1811 года, семья 4), в 1801-м переселён в Нижнюю Верею. В росписи 1838
# ai: года (двор 326) он вдов, 82 лет, при нём сын Григорий, известный и сказке.
person("ivan_emeljanovich",
       mention("r1:Степаньково/301-3-161/1811/household/4/member2", "ivan_emeljanovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/326/member1", "ivan_emeljanovich"))

# ai: Сын Ивана Емельянова (выше): 6 лет в 1795 году, 48 в росписи 1838 года.
person("grigorij_ivanovich",
       mention("r1:Степаньково/301-3-161/1811/household/4/member4", "grigorij_ivanovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/326/member2", "grigorij_ivanovich"))

# ai: Старший сын Григория Иванова (выше), 21 года в росписи 1838 года (двор 326), отец Любови (сентябрь 1837) и Елисаветы (август
# ai: 1839). Во всех трёх записях жена Надежда Яковлева. Крёстный Афанасии, дочери Силы Абрамова (октябрь 1839), — по имени и
# ai: отчеству: другого Василия Григорьева в росписи нет.
person("vasilij_grigorevich",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f100/father", "vasilij_grigorevich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/326/member4", "vasilij_grigorevich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f89/father", "vasilij_grigorevich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f107/godfather", "vasilij_grigorevich"))

# ai: Жена Василия Григорьева (выше).
person("nadezhda_jakovlevna",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f100/mother", "nadezhda_jakovlevna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/326/member7", "nadezhda_jakovlevna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f89/mother", "nadezhda_jakovlevna"))

# ai: Крещена в сентябре 1837 года, в росписи 1838 года (двор 326) ей 8 месяцев.
person("ljubov_vasilevna",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f100/child", "ljubov_vasilevna"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/326/member8", "ljubov_vasilevna"))

# ai: Брат Василия Григорьева (выше), 18 лет в росписи 1838 года, и крёстный Степана, сына Силы Абрамова (1837). Другого
# ai: Дениса в росписи нет.
person("denis_grigorevich",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/m142/godfather", "denis_grigorevich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/326/member5", "denis_grigorevich"))

# ai: Внук Емельяна Фёдорова: год от роду в 1795 году (сказка 1811 года, семья 4), 45 лет в росписи 1838 года (двор 327).
# ai: Соседний двор 326 — его дядя Иван Емельянов.
person("pavel_pavlovich",
       mention("r1:Степаньково/301-3-161/1811/household/4/member6", "pavel_pavlovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/327/member1", "pavel_pavlovich"))

# ai: Поручитель на венчании 1835 года (№ 3), 34 лет в росписи 1838 года (двор 327, жена Анна Емельянова) и отец Ефима (январь
# ai: 1839) при той же жене. Другого Евстигнея Павлова в росписи нет.
person("evstignej_pavlovich",
       mention("r1:Нижняя Верея/556-111-348/1835/marriage/3/witness2", "evstignej_pavlovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/327/member4", "evstignej_pavlovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m11/father", "evstignej_pavlovich"))

# ai: Жена Евстигнея Павлова (выше).
person("anna_emeljanovna",
       mention("r1:Нижняя Верея/556-107-246/1838/household/327/member5", "anna_emeljanovna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m11/mother", "anna_emeljanovna"))

# ai: Дочь Евстигнея Павлова, 14 лет в росписи 1838 года (двор 327), и крёстная его сына Ефима (январь 1839), там она девка.
person("agafja_evstigneevna",
       mention("r1:Нижняя Верея/556-107-246/1838/household/327/member6", "agafja_evstigneevna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m11/godmother", "agafja_evstigneevna"))

# ai: Сын Степана Романова: 29 лет в 1795 году (сказка 1811 года, семья 5), в 1801-м переселён в Нижнюю Верею. В росписи 1838
# ai: года (двор 328) ему 75 лет. Другого Пимена в росписи нет.
person("pimen_stepanovich",
       mention("r1:Степаньково/301-3-161/1811/household/5/member2", "pimen_stepanovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/328/member1", "pimen_stepanovich"))

# ai: Племянник Маркела Григорьева: 26 лет в 1795 году (сказка 1811 года, семья 12), в 1801-м переселён в Нижнюю Верею. В
# ai: росписи 1838 года (двор 318) ему 71 год. Поручитель на венчании 1835 года (№ 14) — по имени и отчеству: другого
# ai: Николая Яковлева в росписи нет.
person("nikolaj_jakovlevich",
       mention("r1:Нижняя Верея/556-111-348/1835/marriage/14/witness1", "nikolaj_jakovlevich"),
       mention("r1:Степаньково/301-3-161/1811/household/12/member2", "nikolaj_jakovlevich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/318/member1", "nikolaj_jakovlevich"))

# ai: Сын вдовы Матроны Васильевой, 26 лет в росписи 1838 года (двор 329), и отец Марфы (июнь 1839). В обеих записях жена
# ai: Настасья Ильина; отчество даёт крещение. Отец Амвросия, умершего в ноябре 1835 года, и крёстный Фёдора, сына Ивана
# ai: Гурьева (1837), — по имени и отчеству: другого Никиты Иванова в росписи нет.
person("nikita_ivanovich",
       mention("r1:Нижняя Верея/556-111-348/1835/death/m25/relative1", "nikita_ivanovich"),
       mention("r1:Нижняя Верея/556-106-611/1837/birth/m14/godfather", "nikita_ivanovich"),
       mention("r1:Нижняя Верея/556-107-246/1838/household/329/member3", "nikita"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f73/father", "nikita_ivanovich"))

# ai: Жена Никиты Иванова (выше), 26 лет в росписи 1838 года.
person("anastasija_ilinichna",
       mention("r1:Нижняя Верея/556-107-246/1838/household/329/member7", "anastasija_ilinichna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f73/mother", "anastasija_ilinichna"))

# ai: Сын вдовы Стефаниды Ивановой, 18 лет в росписи 1838 года (двор 314), и крёстный Павла, сына Ивана Авдеева (октябрь
# ai: 1839). Свод держится на имени и отчестве: другого Ивана Савельева в росписи нет.
person("ivan_savelevich",
       mention("r1:Нижняя Верея/556-107-246/1838/household/314/member3", "ivan_savelevich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m120/godfather", "ivan_savelevich"))

# ai: Поручитель невесты Ксении Степановой (ноябрь 1837), отец Ермила (январь 1839) и крёстный Марии, дочери Марка Иванова (июль
# ai: 1839). В росписи 1838 года (двор 342, не вычитана) Харлампий в деревне один: 24 года, сын Степана Иванова, жена Авдотья
# ai: Дементьева, как и у отца Ермила.
person("harlampij_stepanovich",
       mention("r1:Нижняя Верея/556-106-611/1837/marriage/50/witness4", "harlampij_stepanovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m6/father", "harlampij_stepanovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f83/godfather", "harlampij_stepanovich"))

# ai: Отец Анны (январь 1837) и Марии (июль 1839). В обеих записях жена Ксения Степанова. В росписи 1838 года (двор 349, не
# ai: вычитана) — Марко 22 лет, сын Ивана Дмитриева.
person("mark_ivanovich",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f14/father", "mark_ivanovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f83/father", "mark_ivanovich"))

# ai: Жена Марка Иванова (выше). Не путать с тёзкой, девкой 1837 года: `ksenija_stepanovna`.
person("ksenija_stepanovna_1813",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/f14/mother", "ksenija_stepanovna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f83/mother", "ksenija_stepanovna"))

# ai: Отец Дарьи, умершей двух лет в 1836 году, и другой Дарьи, крещённой в марте 1839-го. Имя редкое; в росписи 1838 года (двор
# ai: 339, не вычитана) Авив один — 35 лет, сын Гурия Петрова, жена Анна Семёнова, как и в крещении.
person("aviv_gurievich",
       mention("r1:Нижняя Верея/556-106-599/1836/death/f27/relative1", "aviv_gurievich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f35/father", "aviv_gurievich"))

# ai: Отец Степана (1837, записан Силантием) и Афанасии (октябрь 1839, записан Силой). В обеих записях жена Фёкла Корнилова. В
# ai: росписи 1838 года (двор 338, не вычитана) — Сила 37 лет, сын Абрама Петрова.
person("sila_avraamovich",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/m142/father", "silan_avraamovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f107/father", "sila_avraamovich"))

# ai: Жена Силы Абрамова (выше).
person("fekla_kornilievna",
       mention("r1:Нижняя Верея/556-106-611/1837/birth/m142/mother", "fekla_kornilievna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/f107/mother", "fekla_kornilievna"))

# ai: Отец Гликерии, умершей годовалой в 1837 году, и крёстный Ефима, сына Евлампия Иванова (октябрь 1839). Свод держится на
# ai: имени и отчестве. В росписи 1838 года (двор 337, не вычитана) Кирилов в деревне один, двоюродный брат Евлампия; имя его
# ai: там читается «Малахий».
person("makar_kirillovich",
       mention("r1:Нижняя Верея/556-106-611/1837/death/f20/relative1", "makar_kirillovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m107/godfather", "makar_kirillovich"))

# ai: Отец Конона (февраль 1839) и Трофима, умершего двух лет в июле 1839 года. В росписи 1838 года (двор 344, не вычитана)
# ai: Федот 27 лет, жена Авдотья Кирилова, как в крещении, и сын Трофим двух лет.
person("fedot_fedorovich",
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m32/father", "fedot_fedorovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/death/m67/relative1", "fedot_fedorovich"))

# ai: Сын Григория Пантелеева: 23 года в 1795 году (сказка 1811 года, семья 1), в 1801-м переселён с отцом в Нижнюю
# ai: Верею. Умер в апреле 1839 года 67 лет; оба возраста дают 1772 год рождения. В росписи 1838 года (двор 334, не
# ai: вычитана) Симеон Григорьев в деревне один, тоже 67 лет.
person("semen_grigorevich",
       mention("r1:Степаньково/301-3-161/1811/household/1/member3", "semen_grigorevich"),
       mention("r1:Нижняя Верея/556-106-635/1839/death/m26/deceased", "semen_grigorevich"))

# ai: «Женка» из Нижней Вереи, крёстная Василия, сына Анания Семёнова (февраль 1839), и Ивана, сына Емельяна Яковлева
# ai: (март 1839), во втором крещении вместе с самим Ананием. С девкой Марфой Ананьиной 1836–1837 годов (`marfa_ananievna`)
# ai: не сведена: та ли это женщина, уже замужняя, записи не говорят.
person("marfa_ananievna_1839",
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m24/godmother", "marfa_ananevna"),
       mention("r1:Нижняя Верея/556-106-635/1839/birth/m39/godmother", "marfa_ananevna"))

# ai: Сын Пимена Степанова: 42 года в росписи 1838 года (двор 328). В погребении дочери Вассы (сентябрь 1839) записан
# ai: «Калина Пиминовъ».
person("kallinik_pimenovich",
       mention("r1:Нижняя Верея/556-107-246/1838/household/328/member2", "kallinik_pimenovich"),
       mention("r1:Нижняя Верея/556-106-635/1839/death/f72/relative1", "kallinik_pimenovich"),
       name=Name(given="Калинник", aliases=["Калина"]))

# ai: Дочь Калинника Пименова: 3 года в росписи 1838 года (двор 328), умерла от оспы в сентябре 1839 года четырёх лет.
person("vassa_kallinikovna",
       mention("r1:Нижняя Верея/556-107-246/1838/household/328/member8", "vassa_kallinikovna"),
       mention("r1:Нижняя Верея/556-106-635/1839/death/f72/deceased", "vassa_kallinikovna"))
