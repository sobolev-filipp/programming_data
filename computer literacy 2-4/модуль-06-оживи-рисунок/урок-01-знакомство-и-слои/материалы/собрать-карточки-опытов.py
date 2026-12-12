"""Рисует примеры результатов и памятки для трёх опытов Krita."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "изображения"
INK = "#203754"
BLUE = "#145ba0"


def font(size, bold=False):
    family = "segoeuib.ttf" if bold else "segoeui.ttf"
    return ImageFont.truetype(str(Path(r"C:\Windows\Fonts") / family), size)


def sheet(title, entries):
    image = Image.new("RGB", (1440, 670), "#edf5ff")
    draw = ImageDraw.Draw(image)
    draw.text((40, 20), title, font=font(46, True), fill=BLUE)
    for i, (heading, lines) in enumerate(entries):
        x = 35 + 465*i
        draw.rounded_rectangle((x, 108, x+440, 611), radius=25, fill="white")
        draw.text((x+19, 122), heading, font=font(29, True), fill=BLUE)
        for j, line in enumerate(lines):
            size = 23
            while draw.textlength(line, font=font(size)) > 400:
                size -= 1
            draw.text((x+19, 173+j*29), line, font=font(size), fill=INK)
        draw.rounded_rectangle((x+18, 320, x+422, 580), radius=16, fill="#f3f6fc",
                               outline="#c9dcee", width=2)
    return image, draw


def wave(draw, x, y, width, color, gap=False):
    points = [(x+32, y+17), (x+95, y-15), (x+158, y+15),
              (x+220, y-15), (x+279, y+16), (x+360, y-8)]
    if gap:
        draw.line(points[:3], fill=color, width=width, joint="curve")
        draw.line(points[3:], fill=color, width=width, joint="curve")
    else:
        draw.line(points, fill=color, width=width, joint="curve")


image, draw = sheet("Опыт А. Два следа и ластик", [
    ("Синий след", ["Кисть → Size / Размер: 15 px", "Синий в палитре справа", "Opacity / Непрозрачность: 100%"]),
    ("Жёлтый след", ["Кисть → Size / Размер: 35 px", "Жёлтый в той же палитре", "Opacity / Непрозрачность: 100%"]),
    ("Разрыв и отмена", ["Включи ластик наверху", "Сотри кусочек жёлтой линии", "Выключи ластик → Ctrl+Z"]),
])
for i in range(3):
    x = 52 + 465*i
    wave(draw, x, 397, 15, "#377bdb")
    if i:
        wave(draw, x, 494, 35, "#eeb326", gap=i == 2)
image.save(OUT / "опыт-а-кисть.png")

image, draw = sheet("Опыт Б. Ровные фигуры и красная кнопка", [
    ("1. Прямоугольник", ["Rectangle Tool", "Tool Options / Параметры инструмента", "Fill / Заливка: Foreground Color", "Цвет переднего плана", "Outline / Контур: No Outline / Без контура"]),
    ("2. Эллипс", ["Ellipse Tool", "Tool Options / Параметры инструмента", "Fill / Заливка: Foreground Color", "Цвет переднего плана", "Outline / Контур: No Outline / Без контура"]),
    ("3. Кнопка с бликом", ["Красный овал внизу", "Светлый овал сверху", "Оба видны на холсте"]),
])
draw.rounded_rectangle((109, 378, 399, 529), radius=2, fill="#da425c")
draw.ellipse((574, 367, 864, 541), fill="#da425c")
draw.ellipse((1039, 367, 1329, 541), fill="#da425c")
draw.ellipse((1103, 390, 1214, 430), fill="#ffc5ba")
image.save(OUT / "опыт-б-фигуры.png")

image, draw = sheet("Опыт В. Куда спряталась точка?", [
    ("Точка видна", ["ПРОБА видна", "Background виден", "На белом листе есть точка"]),
    ("Точка спряталась", ["Выключен глаз ПРОБЫ", "Background виден", "На листе остался белый фон"]),
    ("Виден прозрачный слой", ["ПРОБА снова видна", "Background скрыт", "За точкой появилась шахматка"]),
])
for i in range(3):
    x = 79 + 465*i
    draw.rectangle((x, 348, x+350, 551), fill="white", outline="#9db3d2", width=2)
    if i == 2:
        for row in range(8):
            for col in range(14):
                if (row + col) % 2:
                    draw.rectangle((x+col*25+1, 349+row*25, x+col*25+24, 372+row*25),
                                   fill="#d5dde9")
    if i != 1:
        draw.ellipse((x+153, 427, x+197, 471), fill="#427cdb")
image.save(OUT / "опыт-в-видимость.png")

image, draw = sheet("Как передвинуть и удалить рисунок", [
    ("1. Выдели кнопку", ["На активном слое", "Прямоугольное выделение", "Возьми кнопку целиком"]),
    ("2. Передвинь", ["Move Tool / Перемещение", "Move current layer", "Перемещать текущий слой", "Потяни внутри рамки"]),
    ("3. Удали вторую фигуру", ["Сними прежнюю рамку", "Выдели вторую → Delete", "Первая фигура на месте"]),
])
for i in range(3):
    x = 52 + i*465
    left = x + (35 if i == 0 else 90)
    draw.ellipse((left, 387, left+117, 469), fill="#da425c")
    if i < 2:
        draw.rectangle((x+275, 458, x+358, 517), fill="#68a3ef")
        a,b,c,d = left-12, 375, left+129, 481
        for xx in range(a,c,16):
            draw.line((xx,b,min(xx+8,c),b), fill=INK, width=3)
            draw.line((xx,d,min(xx+8,c),d), fill=INK, width=3)
        for yy in range(b,d,16):
            draw.line((a,yy,a,min(yy+8,d)), fill=INK, width=3)
            draw.line((c,yy,c,min(yy+8,d)), fill=INK, width=3)
image.save(OUT / "опыт-б-выделение.png")

image, draw = sheet("Как день и ночь сменяют друг друга", [
    ("Кадры 0–11", ["01-день.png", "Дневной рисунок держится", "одну секунду"]),
    ("Кадры 12–23", ["02-ночь.png", "Ночной рисунок держится", "одну секунду"]),
    ("Снова кадр 0", ["Krita повторяет просмотр", "День появляется снова", "Два вида за две секунды"]),
])
for i, night in enumerate((False, True, False)):
    x = 70 + 465*i
    sky = "#233761" if night else "#81caff"
    draw.rounded_rectangle((x, 340, x+367, 554), 14, fill=sky)
    draw.ellipse((x+287, 367, x+330, 410), fill="#f3eed8" if night else "#ffcf4f")
    draw.rectangle((x, 483, x+367, 540), fill="#435e68" if night else "#64b475")
    draw.rounded_rectangle((x+147, 422, x+217, 492), 12, fill="#ffc94e")
    draw.rounded_rectangle((x+156, 433, x+208, 465), 6, fill="#234365")
    for eye in (x+168, x+186):
        draw.ellipse((eye, 443, eye+9, 452), fill="#edfdff")
image.save(OUT / "анимация-день-ночь.png")
