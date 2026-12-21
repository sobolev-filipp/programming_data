"""Книга рекордов. Файл records.txt создаётся в рабочей папке запуска."""

FILE_NAME = "records.txt"


def prepare_file():
    # Режим a создаёт файл, если его ещё нет, и сохраняет старые записи.
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write("")


def add_record(name, score):
    # Одну запись храним в одной строке: имя;очки.
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(name + ";" + str(score) + "\n")


def load_records():
    records = []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(";")
            if len(parts) == 2 and parts[1].isdigit():
                records.append({"name": parts[0], "score": int(parts[1])})
    return records


def show_records(records):
    if len(records) == 0:
        print("Рекордов пока нет.")
    else:
        for number, record in enumerate(records, 1):
            print(f'{number}. {record["name"]}: {record["score"]}')


def show_best(records):
    if len(records) == 0:
        print("Победителя пока нет.")
        return
    best = records[0]
    for record in records[1:]:
        if record["score"] > best["score"]:
            best = record
    print(f'Лучший результат: {best["name"]} — {best["score"]}')


def run():
    prepare_file()
    while True:
        print("\n[1] Новый рекорд  [2] Все рекорды  [3] Лучший  [0] Выход")
        choice = input("Выбор: ")
        if choice == "1":
            name = input("Имя: ").strip()
            score_text = input("Очки (целое неотрицательное число): ").strip()
            if name == "" or ";" in name or "\n" in name:
                print("Введите имя без точки с запятой.")
            elif not score_text.isdigit():
                print("Очки должны быть целым неотрицательным числом.")
            else:
                add_record(name, int(score_text))
                print("Рекорд сохранён.")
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
