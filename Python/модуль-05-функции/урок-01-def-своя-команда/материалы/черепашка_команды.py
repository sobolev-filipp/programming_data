# -*- coding: utf-8 -*-
# ===== СВОИ КОМАНДЫ ДЛЯ ЧЕРЕПАШКИ (10 заданий) =====
# Поле 16x16 клеток. Светлые точки показывают клетки нужного рисунка.
# Успех: закрашены ВСЕ нужные клетки, нет лишних и выходов за поле.
# Цвет проверяется только у задания 6 (флаг).
#
# КОМАНДЫ:
#   paint(x, y)          - закрасить клетку x, y (от 0 до 15)
#   paint(x, y, color)   - закрасить цветом: "red", "blue", "white" и т.д.
# СВОИ команды hline/vline/box ты пишешь через def в блоке ниже.
# Меняй TASK (1..10), затем пиши код для выбранного задания.
# Запускай файл целиком в PyCharm или VS Code.

import turtle
import time

_N = 16
_UNIT = 32
_ORIGIN = -_N * _UNIT / 2
_STEP_DELAY = 0.03


def _horizontal(x1, x2, y):
    return {(x, y) for x in range(x1, x2 + 1)}


def _vertical(x, y1, y2):
    return {(x, y) for y in range(y1, y2 + 1)}


def _rectangle(x1, y1, x2, y2):
    return {(x, y) for x in range(x1, x2 + 1) for y in range(y1, y2 + 1)}


def _frame(x1, y1, x2, y2):
    return (_horizontal(x1, x2, y1) | _horizontal(x1, x2, y2)
            | _vertical(x1, y1, y2) | _vertical(x2, y1, y2))


def _make_target(task):
    if task == 1:
        return _horizontal(2, 13, 2) | _horizontal(2, 13, 13)
    if task == 2:
        return _vertical(2, 0, 15) | _vertical(13, 0, 15)
    if task == 3:
        return _rectangle(5, 5, 10, 10)
    if task == 4:
        return _frame(2, 2, 13, 13)
    if task == 5:
        return _horizontal(0, 15, 8) | _vertical(8, 0, 15)
    if task == 6:
        return _rectangle(0, 0, 15, 15)
    if task == 7:
        cells = set()
        for i in range(6):
            cells |= _horizontal(i * 2, i * 2 + 3, i * 2)
        return cells
    if task == 8:
        return _frame(1, 1, 5, 5) | _frame(8, 8, 14, 14)
    if task == 9:
        return {(x, y) for x in range(16) for y in range(16) if (x + y) % 2 == 0}
    if task == 10:
        return _horizontal(4, 11, 13) | _vertical(4, 3, 13) | _vertical(11, 3, 13)
    raise ValueError("TASK должен быть от 1 до 10")


_screen = turtle.Screen()
_screen.setup(650, 690)
_screen.title("Свои команды - задание")
turtle.tracer(0, 0)

_grid = turtle.Turtle(visible=False)
_grid.speed(0)
_grid.pencolor("#cbd5e1")
for _i in range(_N + 1):
    _grid.penup()
    _grid.goto(_ORIGIN + _i * _UNIT, _ORIGIN)
    _grid.pendown()
    _grid.goto(_ORIGIN + _i * _UNIT, _ORIGIN + _N * _UNIT)
    _grid.penup()
    _grid.goto(_ORIGIN, _ORIGIN + _i * _UNIT)
    _grid.pendown()
    _grid.goto(_ORIGIN + _N * _UNIT, _ORIGIN + _i * _UNIT)
_grid.penup()

_pen = turtle.Turtle(visible=False)
_pen.speed(0)
_pen.penup()
_marks = turtle.Turtle(visible=False)
_marks.speed(0)
_marks.penup()
_status = turtle.Turtle(visible=False)
_status.speed(0)
_status.penup()

_painted = {}
_outside_count = 0


def paint(x, y, color="#e11d48"):
    """Готовая команда: закрасить одну клетку и запомнить её для проверки."""
    global _outside_count
    if type(x) is not int or type(y) is not int or not (0 <= x < _N and 0 <= y < _N):
        _outside_count += 1
        return
    _pen.goto(_ORIGIN + x * _UNIT, _ORIGIN + y * _UNIT)
    _pen.fillcolor(color)
    _pen.pencolor("#94a3b8")
    _pen.begin_fill()
    for _ in range(4):
        _pen.forward(_UNIT)
        _pen.left(90)
    _pen.end_fill()
    _painted[(x, y)] = color.lower()
    turtle.update()
    time.sleep(_STEP_DELAY)


def _report():
    missing = len(_target - set(_painted))
    extra = len(set(_painted) - _target)
    wrong_color = 0
    if TASK == 6:
        for (x, y), color in _painted.items():
            expected = "white" if y <= 4 else "blue" if y <= 9 else "red"
            if color != expected:
                wrong_color += 1
    _status.goto(0, -305)
    if not missing and not extra and not wrong_color and not _outside_count:
        message = "Готово! Рисунок совпал."
        _status.pencolor("#15803d")
    else:
        message = f"Не хватает: {missing}. Лишних: {extra}. Ошибок цвета: {wrong_color}. Вне поля: {_outside_count}."
        _status.pencolor("#b91c1c")
    _status.write(message, align="center", font=("Arial", 13, "bold"))
    _screen.title(f"Задание {TASK}: {message}")
    print(message)
    turtle.update()


# =========================================================
# ==================  ТВОИ КОМАНДЫ (def)  =================
# =========================================================
TASK = 1     # номер задания 1..10; описание каждого - в практика.md
_target = _make_target(TASK)
_screen.title(f"Свои команды - задание {TASK}")
for _x, _y in _target:
    _marks.goto(_ORIGIN + (_x + 0.5) * _UNIT, _ORIGIN + (_y + 0.5) * _UNIT)
    _marks.dot(7, "#94a3b8")
_status.goto(0, 285)
_status.pencolor("#334155")
_status.write(f"Задание {TASK}: закрась клетки с точками", align="center", font=("Arial", 16, "bold"))
turtle.update()

# ПРИМЕР (ЗАДАНИЕ 1): опиши hline один раз и вызови для двух рядов.
#
# def hline(x1, x2, y):
#     for x in range(x1, x2 + 1):
#         paint(x, y)
#
# hline(2, 13, 2)
# hline(2, 13, 13)
#
# Убери # с примера или напиши свой алгоритм ниже.
# Для других заданий меняй TASK и заменяй код задания.


# =========================================================
# ==================  КОНЕЦ - НЕ ТРОГАЙ  ==================
# =========================================================
_report()
turtle.done()
