"""Проверка результата функции перед дальнейшим вычислением."""


def divide(a, b):
    if b == 0:
        return None
    return a / b


for a, b in [(12, 3), (12, 0), (-9, 2)]:
    result = divide(a, b)
    if result is None:
        print(f"{a} / {b}: деление невозможно")
    else:
        print(f"{a} / {b} = {result}")
