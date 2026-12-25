# ai: Нижняя Верея: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Муж Иван Андреевич: брак 1913 года, ребёнок 1915-го.
person("pelageja_ivanovna_ladugina",
       mention("r1:Нижняя Верея/2800-1-14/1913/marriage/1/bride", "pelageja_ivanovna_suslova"),
       mention("r1:Нижняя Верея/2800-1-15/1915/birth/m1~март/mother", "pelageja_ivanovna_ladugina"))
