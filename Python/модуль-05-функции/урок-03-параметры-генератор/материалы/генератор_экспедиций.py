"""Генератор экспедиций: значения по умолчанию и именованные аргументы."""

import random


PLACES = ["маяк", "пещера", "старый мост", "обсерватория"]
ITEMS = ["карту", "кристалл", "ключ", "дневник"]


def make_quest(place, item, reward=50, danger=1):
    # Обязательные данные идут первыми. Награду и опасность можно не указывать.
    return {"place": place, "item": item, "reward": reward, "danger": danger}


def generate_board(count=3, reward=50, danger=1):
    quests = []
    for _ in range(count):
        place = random.choice(PLACES)
        item = random.choice(ITEMS)
        # По именам видно, какое число отвечает за награду, а какое за опасность.
        quest = make_quest(place, item, reward=reward, danger=danger)
        quests.append(quest)
    return quests


def total_reward(quests):
    total = 0
    for quest in quests:
        total += quest["reward"]
    return total


def show_board(quests, title="Доска экспедиции"):
    print("\n" + title)
    if len(quests) == 0:
        print("Пока нет заданий.")
    for number, quest in enumerate(quests, 1):
        print(f"{number}. Найти {quest['item']}: {quest['place']}")
        print(f"   Награда: {quest['reward']}; опасность: {quest['danger']}")
    print(f"Всего наград: {total_reward(quests)}")


def run():
    while True:
        print("\n[1] Обычная доска  [2] Один квест  [3] Опасный рейд  [0] Выход")
        choice = input("Выбор: ")
        if choice == "0":
            print("Экспедиция окончена.")
            break
        if choice == "1":
            quests = generate_board()
            title = "Обычная доска"
        elif choice == "2":
            quests = generate_board(count=1)
            title = "Быстрый выход"
        elif choice == "3":
            quests = generate_board(count=4, danger=3, reward=100)
            title = "Опасный рейд"
        else:
            print("Нет такой команды.")
            continue
        show_board(quests, title=title)


run()
