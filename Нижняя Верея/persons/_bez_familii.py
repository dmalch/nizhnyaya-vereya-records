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
# ai: 1816-го. В росписи 1805 года он записан «Васильевым», но это та же семья: ему 53 года, жена Евдокия,
# ai: сын Иван 23 лет, сноха Прасковья Панфилова.
person("polievkt_avraamovich",
       mention("r1:Степаньково/301-5-71/1762/household/_1/member6", "polievkt_avraamovich"),
       mention("r1:Степаньково/556-111-214/1805/household/6/member1", "polievkt_vasilevich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member2", "polievkt_avraamovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/18/member1", "polievkt_avraamovich"),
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
# ai: сказке 1816-го (семья 16). Отец Ипполита.
person("efim_avraamovich",
       mention("r1:Степаньково/301-5-71/1762/household/_1/member8", "efim_avraamovich"),
       mention("r1:Степаньково/301-3-161/1811/household/17/member4", "efim_avraamovich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/16/member1", "efim_avraamovich"))

# ai: Внук Абрама Дорофеева от сына Андрея: 30 лет в 1795 году (сказка 1811 года, семья 17), 50 — в
# ai: сказке 1816-го (семья 17).
person("pantelejmon_andreevich",
       mention("r1:Степаньково/301-3-161/1811/household/17/member6", "panteleimon_andreevich"),
       mention("r1:Нижняя Верея/301-5-371/1816/household/17/member1", "panteleimon_andreevich"))
