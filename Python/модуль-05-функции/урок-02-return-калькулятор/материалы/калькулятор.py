"""Консольный калькулятор: функции вычисляют и возвращают результат."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def read_number(prompt):
    """Спрашивает целое число повторно, пока ввод не станет правильным."""
    while True:
        raw = input(prompt).strip()
        digits = raw
        if raw[:1] == "-":
            digits = raw[1:]
        valid = len(digits) > 0
        for char in digits:
            if char not in "0123456789":
                valid = False
        if valid:
            return int(raw)
        print("Введите целое число, например 12 или -3.")


def show_history(history):
    if len(history) == 0:
        print("История пока пуста.")
    else:
        for number, entry in enumerate(history, start=1):
            sign, a, b, answer = entry
            print(f"{number}. {a} {sign} {b} = {answer}")


history = []
while True:
    print("\n[1] +  [2] -  [3] *  [4] /  [5] история  [0] выход")
    choice = input("Выбор: ").strip()
    if choice == "0":
        print("До встречи!")
        break
    if choice == "5":
        show_history(history)
        continue
    if choice not in ("1", "2", "3", "4"):
        print("Нет такой команды.")
        continue

    a = read_number("Первое число: ")
    b = read_number("Второе число: ")
    if choice == "1":
        sign = "+"
        answer = add(a, b)
    elif choice == "2":
        sign = "-"
        answer = subtract(a, b)
    elif choice == "3":
        sign = "*"
        answer = multiply(a, b)
    else:
        sign = "/"
        answer = divide(a, b)

    if answer is None:
        print("На ноль делить нельзя. Вычисление не записано в историю.")
    else:
        print(f"Результат: {answer}")
        history.append((sign, a, b, answer))
