"""Показываем global и сравниваем с передачей результата через return."""

visits = 0


def register_visit_global():
    global visits
    visits += 1


register_visit_global()
register_visit_global()
print("Общий счётчик:", visits)  # 2


def next_visit(current):
    return current + 1


count = 0
count = next_visit(count)
count = next_visit(count)
print("Счётчик через return:", count)  # 2
