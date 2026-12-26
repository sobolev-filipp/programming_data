"""Радиожурнал маяка: проверка сообщений и подготовка текста журнала."""


def parse_message(raw):
    parts = raw.split("|")
    if len(parts) != 3:
        return None
    name = parts[0].strip()
    place = parts[1].strip().replace("_", " ")
    report = parts[2].strip().replace("_", " ")
    if name == "" or place == "" or report == "":
        return None
    return {"name": name, "place": place, "report": report}


def format_message(entry):
    return " | ".join([entry["name"], entry["place"], entry["report"]])


def build_log(entries):
    lines = []
    for entry in entries:
        lines.append(format_message(entry))
    return "\n".join(lines)


def show_entries(entries):
    if len(entries) == 0:
        print("Журнал пуст.")
    for number, entry in enumerate(entries, 1):
        print(f"{number}. {format_message(entry)}")


def search_entries(entries, query):
    query = query.strip().lower()
    if query == "":
        print("Введите слово для поиска.")
        return
    found = 0
    for entry in entries:
        text = format_message(entry).lower()
        if text.find(query) != -1:
            print(format_message(entry))
            found += 1
    if found == 0:
        print("Совпадений нет.")


def run():
    entries = []
    while True:
        print("\n[1] Добавить  [2] Показать  [3] Найти  [4] Текст для файла  [0] Выход")
        choice = input("Выбор: ")
        if choice == "1":
            raw = input("Сообщение (имя | место | отчёт): ")
            entry = parse_message(raw)
            if entry is None:
                print("Нужны три непустые части через |.")
            else:
                entries.append(entry)
                print("Запись добавлена.")
        elif choice == "2":
            show_entries(entries)
        elif choice == "3":
            query = input("Что найти: ")
            search_entries(entries, query)
        elif choice == "4":
            if entries:
                print(build_log(entries))
            else:
                print("Журнал пуст.")
        elif choice == "0":
            print("Смена окончена.")
            break
        else:
            print("Нет такой команды.")


run()
