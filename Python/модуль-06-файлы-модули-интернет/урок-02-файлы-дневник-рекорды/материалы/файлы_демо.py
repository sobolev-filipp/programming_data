"""Четыре способа прочитать один и тот же учебный файл."""

NAME = "demo_radio.txt"

with open(NAME, "w", encoding="utf-8") as file:
    file.writelines(["Маяк\n", "\n", "Мост"])

with open(NAME, "r", encoding="utf-8") as file:
    print(f"Весь текст: {repr(file.read())}")

with open(NAME, "r", encoding="utf-8") as file:
    print(f"Все строки: {file.readlines()}")

with open(NAME, "r", encoding="utf-8") as file:
    print("Цикл for:")
    for number, line in enumerate(file, 1):
        print(f"{number}: {repr(line)}")

with open(NAME, "r", encoding="utf-8") as file:
    print("Цикл while и readline:")
    while True:
        line = file.readline()
        print(repr(line))
        if line == "":
            break
