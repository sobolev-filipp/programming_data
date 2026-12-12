"""Табло экспедиции: свои функции выполняют действия, не возвращая ответ."""

import random


def line():
    print("-" * 32)


def card(member):
    # Одна карточка подходит любому участнику: данные приходят через параметр.
    line()
    print(f"{member['name']} — {member['role']}")
    print(f"Энергия: {member['energy']}")


def show_crew(crew):
    if len(crew) == 0:
        print("Экипаж пока пуст.")
    else:
        for member in crew:
            card(member)
        line()


def show_ready(crew, minimum):
    print(f"Готовы к вылету (энергия от {minimum}):")
    found = False
    for member in crew:
        if member["energy"] >= minimum:
            print(member["name"])
            found = True
    if not found:
        print("Пока никого нет.")


def announce_mission(missions):
    if len(missions) == 0:
        print("Заданий пока нет.")
    else:
        print("Новое задание:", random.choice(missions))


def show_menu():
    print("\n[1] Экипаж  [2] Готовы к вылету  [3] Задание  [0] Выход")


crew = [
    {"name": "Лея", "role": "пилот", "energy": 85},
    {"name": "Макс", "role": "механик", "energy": 45},
    {"name": "Ира", "role": "исследователь", "energy": 70},
]
missions = ["проверить маяк", "собрать образцы", "найти сигнал"]

while True:
    show_menu()
    choice = input("Выбор: ")
    if choice == "1":
        show_crew(crew)
    elif choice == "2":
        show_ready(crew, 60)
    elif choice == "3":
        announce_mission(missions)
    elif choice == "0":
        print("Смена окончена.")
        break
    else:
        print("Нет такой команды.")
