"""Наблюдаем значения внутри и снаружи функции."""

station = "Маяк"


def show_station():
    visitor = "Лея"  # Локальная переменная одного вызова.
    print("Станция:", station)  # Читаем имя из внешнего кода.
    print("Гость:", visitor)


show_station()
print("Снаружи станция:", station)
# print(visitor)  # Здесь был бы NameError: visitor определён только внутри.


def test_score():
    score = 7  # Это другое имя score, доступное только внутри функции.
    print("Внутри:", score)


score = 100
test_score()
print("Снаружи:", score)  # 100, функция не изменила внешнюю переменную.
