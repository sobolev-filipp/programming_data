"""Показывает разницу между print и return."""


def show_sum(a, b):
    print(a + b)


def get_sum(a, b):
    return a + b


printed = show_sum(4, 5)       # На экране 9; в printed находится None.
answer = get_sum(4, 5)        # Пока ничего не напечатано; в answer находится 9.
print("После show_sum:", printed)
print("После get_sum:", answer)
print("Скидка от суммы:", answer - 2)
