"""Два сообщения на каждом уровне рекурсии."""


def doll(level):
    if level <= 0:
        print("Середина")
        return

    print(f"Открыли {level}")
    doll(level - 1)
    print(f"Закрыли {level}")


doll(3)
