"""Сигнал с маяка. Результаты остаются в records.txt между запусками."""

import random


FILE_NAME = "records.txt"


def prepare_file():
    with open(FILE_NAME, "a", encoding="utf-8"):
        pass


def valid_score(text):
    return text.isascii() and text.isdigit() and len(text) <= 9


def add_record(name, score):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"{name};{score}\n")


def load_records():
    records = []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(";")
            if len(parts) != 2:
                continue
            name, score_text = parts
            name = name.strip()
            score_text = score_text.strip()
            if name != "" and valid_score(score_text):
                records.append((name, int(score_text)))
    return records


def show_records(records):
    if not records:
        print("Рекордов пока нет.")
    for number, (name, score) in enumerate(records, 1):
        print(f"{number}. {name}: {score}")


def show_best(records):
    if not records:
        print("Победителя пока нет.")
        return

    best_name, best_score = records[0]
    for name, score in records[1:]:
        if score > best_score:
            best_name, best_score = name, score
    print(f"Лучший результат: {best_name} — {best_score}")


def play_round(secret):
    print("Код маяка — число от 1 до 9. У тебя три попытки.")
    remaining = 3
    while remaining > 0:
        guess = input(f"Осталось попыток: {remaining}. Код: ").strip()
        if len(guess) != 1 or guess not in "123456789":
            print("Введи одну цифру от 1 до 9.")
            continue

        number = int(guess)
        if number == secret:
            points = remaining * 10
            print(f"Сигнал принят! Очки: {points}")
            return points
        if number < secret:
            print("Код больше.")
        else:
            print("Код меньше.")
        remaining -= 1

    print(f"Связь потеряна. Код был {secret}. Очки: 0")
    return 0


def run():
    prepare_file()
    print("Сигнал с маяка")
    while True:
        print("\n[1] Новый рекорд  [2] Все рекорды  [3] Лучший  [4] Играть  [0] Выход")
        choice = input("Выбор: ").strip()
        if choice == "1" or choice == "4":
            name = input("Имя: ").strip()
            if name == "" or ";" in name:
                print("Введите непустое имя без точки с запятой.")
                continue

            if choice == "4":
                score = play_round(random.randint(1, 9))
            else:
                score_text = input("Очки (от 1 до 9 цифр): ").strip()
                if not valid_score(score_text):
                    print("Введите от 1 до 9 цифр от 0 до 9.")
                    continue
                score = int(score_text)

            add_record(name, score)
            print("Результат сохранён.")
        elif choice == "2":
            show_records(load_records())
        elif choice == "3":
            show_best(load_records())
        elif choice == "0":
            print("До новой игры!")
            break
        else:
            print("Нет такого пункта.")


run()
