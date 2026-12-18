"""Небольшие опыты с обязательными, необязательными и именованными аргументами."""


def ticket(name, price=100, count=1):
    return f"{name}: {count * price} руб"


print(ticket("Лея"))
print(ticket("Макс", 80))
print(ticket("Ира", count=3))
print(ticket("Олег", count=2, price=150))


def total_points(*points):
    total = 0
    for point in points:
        total += point
    return total


print("Очки:", total_points(3, 5, 2))
print("Без раундов:", total_points())
