"""Пульт миссий: состояние хранится внутри run и передаётся функциям."""

import random


MISSIONS = [
    ("проверить маяк", 30),
    ("найти сигнал", 40),
    ("забрать карту", 20),
]


def play_mission(score, completed, multiplier=1):
    # MISSIONS читаем снаружи; score и completed пришли через параметры.
    name, base_reward = random.choice(MISSIONS)
    reward = base_reward * multiplier
    print(f"Миссия: {name}. Награда: {reward}")
    while True:
        answer = input("Выполнено? [д/н]: ").lower()
        if answer == "д" or answer == "н":
            break
        print("Введите д или н.")
    if answer == "д":
        score += reward
        completed += 1
        print("Миссия засчитана.")
    else:
        print("Миссия не засчитана.")
    return score, completed


def show_status(score, completed):
    print(f"Выполнено миссий: {completed}. Очки: {score}")


def run():
    score = 0
    completed = 0
    while True:
        print("\n[1] Обычная миссия  [2] Двойная награда  [3] Статус  [0] Выход")
        choice = input("Выбор: ")
        if choice == "1":
            score, completed = play_mission(score, completed)
        elif choice == "2":
            score, completed = play_mission(score, completed, multiplier=2)
        elif choice == "3":
            show_status(score, completed)
        elif choice == "0":
            print("Смена окончена.")
            show_status(score, completed)
            break
        else:
            print("Нет такой команды.")


run()
