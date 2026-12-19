"""Консольный квест: найти сокровище и показать путь к нему."""

BOXES = {
    "сундук": ["монета", "шкатулка"],
    "шкатулка": ["лента", "футляр"],
    "футляр": ["рубин"],
    "рюкзак": ["карта", "мешочек"],
    "мешочек": [],
}


def find_treasure(boxes, box, target):
    for item in boxes[box]:
        if item == target:
            return [box, item]

        if item in boxes:
            path = find_treasure(boxes, item, target)
            if path:
                # Добавляем текущую коробку к пути из вложенного вызова.
                return [box] + path

    return []


def play():
    places = {"1": "сундук", "2": "рюкзак"}
    print("Квест: найди рубин!")
    while True:
        print("[1] Сундук  [2] Рюкзак  [0] Выход")
        choice = input("Что открыть? ")
        if choice == "0":
            return
        if choice not in places:
            print("Введи 1, 2 или 0.")
            continue

        box = places[choice]
        path = find_treasure(BOXES, box, "рубин")
        if path:
            print("Рубин найден! Путь:")
            for number, item in enumerate(path, 1):
                print(f"{number}. {item}")
        else:
            print(f"Внутри «{box}» рубина нет.")


play()
