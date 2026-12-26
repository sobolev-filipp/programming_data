"""Консольная экспедиция: состояние сохраняется в JSON между запусками."""

import json
import random

SAVE_FILE = "expedition_save.json"


def new_game():
    return {
        "player": {"name": "Путешественник", "coins": 0},
        "inventory": [],
        "visits": 0,
        "difficulty": "обычная",
    }


def save_game(state):
    # Полное состояние записываем целиком; режим w заменяет старую версию.
    with open(SAVE_FILE, "w", encoding="utf-8") as file:
        json.dump(state, file, ensure_ascii=False, indent=2)


def load_game():
    # Режим a создаст файл при первом запуске, сохранив прежний при следующих.
    with open(SAVE_FILE, "a", encoding="utf-8") as file:
        file.write("")
    with open(SAVE_FILE, "r", encoding="utf-8") as file:
        text = file.read()
    if text.strip() == "":
        state = new_game()
        save_game(state)
        return state
    with open(SAVE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def show_state(state):
    player = state["player"]
    print(f'Игрок: {player["name"]}; монеты: {player["coins"]}')
    print(f'Выходов: {state["visits"]}; сложность: {state["difficulty"]}')
    if len(state["inventory"]) == 0:
        print("Рюкзак пуст.")
    else:
        print("Рюкзак:", ", ".join(state["inventory"]))


def explore(state):
    event = random.choice(["coins", "find", "quiet"])
    state["visits"] += 1
    if event == "coins":
        amount = 4
        if state["difficulty"] == "сложная":
            amount = 2
        state["player"]["coins"] += amount
        print(f"Найдено монет: {amount}.")
    elif event == "find":
        item = random.choice(["карта", "компас", "ключ"])
        if item in state["inventory"]:
            print(f"Находка знакомая: {item}. Рюкзак не изменился.")
        else:
            state["inventory"].append(item)
            print(f"Найден предмет: {item}.")
    else:
        print("Сегодня тропа была спокойной.")
    save_game(state)


def buy_lantern(state):
    if "фонарь" in state["inventory"]:
        print("Фонарь уже куплен.")
    elif state["player"]["coins"] < 5:
        print("Фонарь стоит 5 монет. Пока не хватает.")
    else:
        state["player"]["coins"] -= 5
        state["inventory"].append("фонарь")
        save_game(state)
        print("Фонарь куплен и сохранён.")


def change_settings(state):
    name = input("Новое имя (пусто — оставить): ").strip()
    if name != "":
        state["player"]["name"] = name
    difficulty = input("Сложность: 1 обычная, 2 сложная, Enter — оставить: ").strip()
    if difficulty == "1":
        state["difficulty"] = "обычная"
    elif difficulty == "2":
        state["difficulty"] = "сложная"
    elif difficulty != "":
        print("Неизвестная сложность; оставлена прежняя.")
    save_game(state)
    print("Настройки сохранены.")


def run():
    state = load_game()
    print("Экспедиция загружена.")
    while True:
        print("\n[1] Статус  [2] Исследовать  [3] Купить фонарь  [4] Настройки  [0] Выход")
        choice = input("Выбор: ")
        if choice == "1":
            show_state(state)
        elif choice == "2":
            explore(state)
        elif choice == "3":
            buy_lantern(state)
        elif choice == "4":
            change_settings(state)
        elif choice == "0":
            print("До следующей экспедиции!")
            break
        else:
            print("Нет такого пункта.")


run()
