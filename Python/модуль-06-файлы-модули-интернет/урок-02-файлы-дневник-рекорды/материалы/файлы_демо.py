"""Короткий опыт с режимами: запускайте в папке, где можно создать файл."""

with open("demo_records.txt", "w", encoding="utf-8") as file:
    file.write("Лея;12\n")

with open("demo_records.txt", "a", encoding="utf-8") as file:
    file.write("Макс;17\n")

with open("demo_records.txt", "r", encoding="utf-8") as file:
    print(file.read(), end="")

with open("demo_records.txt", "r", encoding="utf-8") as file:
    for line in file:
        print("Строка:", line.strip())
