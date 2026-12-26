"""Создаёт учебный школьный журнал и читает сохранённые строки."""

import random

from russian_names import RussianNames


COUNT = 100
SUBJECTS = ["Математика", "Русский", "Физра"]
FILE_NAME = "chine.txt"


def make_students(names, subjects):
    students = []
    for name in names:
        grades = {}
        total = 0
        for subject in subjects:
            grade = random.randint(1, 6)
            grades[subject] = grade
            total += grade
        students.append({"name": name, "grades": grades, "average": total / len(subjects)})
    return students


def save_journal(file_name, students, subjects):
    header = ";".join(["Имя"] + subjects + ["Средний балл"])
    lines = []
    for student in students:
        fields = [student["name"]]
        for subject in subjects:
            fields.append(str(student["grades"][subject]))
        fields.append(f'{student["average"]:.2f}')
        lines.append(";".join(fields) + "\n")

    with open(file_name, "w", encoding="utf-8") as file:
        file.write(header + "\n")
        file.writelines(lines)


def show_preview(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        header = file.readline()
        rows = file.readlines()

    print(header.rstrip("\n"))
    for row in rows[:3]:
        print(row.rstrip("\n"))
    print(f"Записей в файле: {len(rows)}")


names = RussianNames(count=COUNT, gender=0.5).get_batch()
students = make_students(names, SUBJECTS)
save_journal(FILE_NAME, students, SUBJECTS)
show_preview(FILE_NAME)
