# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Поручитель на шести браках 1912–1914 годов — один человек. На карточке о судимости отчество
# ai: «Михеевич»: Михея и Минея писцы путали.
person("nikolaj_mineevich_frolov",
       mention("r1:Нижняя Верея/card/criminal/rsl01005433067-page-186/person", "nikolaj_miheevich_frolov"),
       mention("r1:Нижняя Верея/2800-1-14/1912/marriage/2/witness2", "nikolaj_mineevich_frolov"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/1/witness2", "nikolaj_mineevich_frolov"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/3/witness4", "nikolaj_mineevich_frolov"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/4/witness3", "nikolaj_mineevich_frolov"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/5/witness4", "nikolaj_mineevich_frolov"),
       mention("r1:Нижняя Верея/2800-1-14/1914/marriage/2/witness4", "nikolaj_mineevich_frolov"),
       name=Name(aliases=["Михеевич"]))
