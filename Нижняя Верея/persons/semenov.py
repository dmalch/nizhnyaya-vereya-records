# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("marija_vladimirovna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1895/birth/f2/child", "marija_vladimirovna_ladugina"),
       mention("r1:Нижняя Верея/433-1-129/1897/household/5/member12", "marija_vladimirovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f4/godmother", "marija_vladimirovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1910/birth/f5/godmother", "marija_vladimirovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1912/birth/m10/godmother", "marija_vladimirovna_ladugina"),
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/2/bride", "marija_vladimirovna_ladugina"),
       name=Name(surname="Семенова", maiden="Ладугина"))
