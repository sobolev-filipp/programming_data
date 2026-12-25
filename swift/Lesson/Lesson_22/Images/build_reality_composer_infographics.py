"""Draw four-panel lesson graphics from an original concept render.

Run: python Images/build_reality_composer_infographics.py (requires Pillow).
The render is illustrative; UI labels follow Apple documentation. No panel is
a screenshot of the running Reality Composer Pro app.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

ROOT = Path(__file__).resolve().parent
ART = Image.open(ROOT / "beacon-editor-concept.png").convert("RGB")
W, H = 2200, 1570
BG = "#041927"
NAVY = "#092b43"
CYAN = "#13e0f6"
ORANGE = "#ff8b16"
WHITE = "#f6fbff"
MUTED = "#b3d4e5"
RED = "#ff6477"
GREEN = "#69da98"
BLUE = "#73aaff"


def font(size, bold=False):
    paths = (["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
             if bold else ["C:/Windows/Fonts/arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"])
    for path in paths:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise FileNotFoundError("A font with Cyrillic is required")


def txt(d, x, y, value, size=34, color=WHITE, bold=False, anchor="lt"):
    d.text((x, y), value, font=font(size, bold), fill=color, anchor=anchor,
           stroke_width=1 if size >= 50 else 0,
           stroke_fill="#061c29")


def box(d, bounds, fill=NAVY, outline=CYAN, r=20, width=3):
    d.rounded_rectangle(bounds, radius=r, fill=fill, outline=outline, width=width)


def stripe(d, bounds, color=CYAN):
    x0, y0, x1, y1 = bounds
    box(d, bounds, fill="#08527d", outline=color, r=17, width=2)
    d.rectangle((x0 + 1, y1 - 5, x1 - 1, y1), fill=color)


def arrow(d, a, b, color, width=10):
    d.line([a, b], fill=color, width=width)
    x, y = b
    if b[0] > a[0]:
        d.polygon([(x, y), (x - 30, y - 16), (x - 30, y + 16)], fill=color)
    elif b[1] < a[1]:
        d.polygon([(x, y), (x - 16, y + 30), (x + 16, y + 30)], fill=color)
    else:
        d.polygon([(x, y), (x - 16, y - 30), (x + 16, y - 30)], fill=color)


def art_crop(im, area, tint=0.93, zoom=1.0, focus=(0.5, 0.53), saturation=1.0):
    x0, y0, x1, y1 = area
    tw, th = x1 - x0, y1 - y0
    src_w, src_h = ART.size
    ratio = max(tw / src_w, th / src_h) * zoom
    rw, rh = round(src_w * ratio), round(src_h * ratio)
    rendered = ART.resize((rw, rh), Image.Resampling.LANCZOS)
    cx = max(0, min(rw - tw, round(rw * focus[0] - tw / 2)))
    cy = max(0, min(rh - th, round(rh * focus[1] - th / 2)))
    cut = rendered.crop((cx, cy, cx + tw, cy + th))
    cut = ImageEnhance.Color(cut).enhance(saturation)
    cut = ImageEnhance.Brightness(cut).enhance(tint)
    im.paste(cut, (x0, y0))


def start(title, subtitle):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    box(d, (52, 26, 117, 91), fill=ORANGE, outline="#ffb866", r=21, width=2)
    txt(d, 84, 58, "3D", 26, WHITE, True, "mm")
    txt(d, 130, 20, "REALITY COMPOSER PRO", 34, WHITE, True)
    d.line((570, 25, 570, 116), fill=CYAN, width=4)
    txt(d, 610, 12, title, 64, WHITE, True)
    txt(d, 613, 90, subtitle, 28, MUTED)
    return im, d


def panel(im, d, n, title, x, y, accent=CYAN, focus=(0.55, 0.5), saturation=1.0):
    bounds = (x, y, x + 1047, y + 602)
    art_crop(im, (x + 9, y + 9, x + 1038, y + 592), 0.52, 1.0, focus, saturation)
    d.rounded_rectangle(bounds, radius=28, outline=accent, width=5)
    stripe(d, (x + 7, y + 7, x + 1040, y + 104), accent)
    box(d, (x + 28, y + 23, x + 104, y + 94), fill=ORANGE, outline="#ffb866", r=35, width=3)
    txt(d, x + 66, y + 58, str(n), 55, WHITE, True, "mm")
    txt(d, x + 130, y + 23, title, 49, WHITE, True)
    return bounds


def card(d, x, y, w, h, lines, accent=CYAN, sizes=None):
    box(d, (x, y, x + w, y + h), fill="#061d2e", outline=accent, r=20, width=3)
    sizes = sizes or [30] * len(lines)
    dy = (h - sum(sizes) - (len(lines) - 1) * 13) / 2
    for line, size in zip(lines, sizes):
        txt(d, x + 26, y + dy, line, size, WHITE, size >= 37)
        dy += size + 13


def finish(im, d, takeaway, out):
    box(d, (16, 1432, 2184, 1547), fill="#061e2d", outline=CYAN, r=24, width=4)
    txt(d, 53, 1450, takeaway, 44, WHITE, True)
    txt(d, 2155, 1517, "Учебная иллюстрация · не скриншот", 23, MUTED, anchor="rt")
    im.save(ROOT / out, optimize=True)


# 1: the actual sequence a learner performs in the visual editor.
im, d = start("Сцена без угадывания координат", "Четыре действия: открыть → добавить → увидеть → записать")
panel(im, d, 1, "Открой отдельный редактор", 16, 167, CYAN, (0.25, 0.45))
card(d, 43, 309, 505, 283,
     ["Finder → Applications", "Reality Composer Pro", "Create New Project", "Открой сцену World"], CYAN, [34, 34, 32, 32])
txt(d, 625, 695, "РЕЗУЛЬТАТ: открыта 3D-сцена", 27, CYAN, True)

panel(im, d, 2, "Добавь Box и Sphere", 1137, 167, CYAN, (0.57, 0.5))
card(d, 1165, 320, 485, 258,
     ["Hierarchy → World", "Control-клик", "Add Child Entity", "Geometry → Box / Sphere"], CYAN, [32, 32, 31, 31])
txt(d, 1670, 697, "РЕЗУЛЬТАТ: видимые фигуры", 27, CYAN, True)

panel(im, d, 3, "Двигай одну ось", 16, 797, CYAN, (0.56, 0.52))
card(d, 43, 933, 463, 213,
     ["Выдели BeaconDraft", "Красный X", "Зелёный Y", "Синий Z"], CYAN, [30, 30, 30, 30])
arrow(d, (642, 1114), (802, 1114), RED, 12)
txt(d, 654, 1150, "Потяни цветной конус", 26, WHITE, True)

panel(im, d, 4, "Прочитай Transform", 1137, 797, CYAN, (0.61, 0.52))
card(d, 1165, 935, 550, 227,
     ["Inspector → Position", "X  −1.25    Y  +0.72", "Z  +0.9", "Запиши (X, Y, Z)"], CYAN, [32, 32, 32, 32])
finish(im, d, "Выдели предмет → двигай его в Viewport → проверь числа в Inspector.",
       "reality-composer-workspace.png")


# 2: world coordinates versus child-local coordinates.
im, d = start("От движения мышью к координатам в Swift", "Проверь ось и родителя прежде, чем переносить три числа")
panel(im, d, 1, "Найди начало мира", 16, 167, CYAN, (0.54, 0.54))
card(d, 43, 322, 446, 223,
     ["World = (0, 0, 0)", "Остров: X ±2", "Остров: Z ±1.9", "Y=0 на поверхности"], CYAN, [34, 32, 32, 32])
txt(d, 492, 700, "Точка O — середина острова", 28, WHITE, True)

panel(im, d, 2, "Смести только X", 1137, 167, RED, (0.5, 0.51))
card(d, 1165, 313, 508, 222,
     ["Было  X = −1.25", "Стало X = −0.5", "Сдвиг = +0.75 м", "Y и Z не менялись"], RED, [34, 34, 34, 32])
arrow(d, (1790, 549), (2050, 549), RED, 14)
txt(d, 1780, 592, "К ЦЕНТРУ", 28, RED, True)

panel(im, d, 3, "Проверь родителя", 16, 797, GREEN, (0.44, 0.5))
card(d, 43, 929, 497, 255,
     ["Hierarchy:", "World", "└ Beacon", "  └ Light", "Light внутри Beacon"], GREEN,
     [32, 32, 32, 32, 30])

panel(im, d, 4, "Вычти точку родителя", 1137, 797, GREEN, (0.6, 0.5))
card(d, 1165, 926, 824, 280,
     ["Шар в мире: (−1.25, 0.72, 0.9)",
      "Маяк в мире: (−1.25, 0, 0.9)",
      "Шар внутри маяка:",
      "(0, 0.72, 0)  ← локально"], GREEN,
     [32, 32, 33, 37])
finish(im, d, "Мировая точка − положение родителя = локальная точка ребёнка.",
       "reality-composer-transform.png")


# 3: the exact workflow used in lesson 22, without implying automatic import.
im, d = start("Как макет превращается в игру", "В уроке 22 переносим координаты вручную и проверяем результат")
panel(im, d, 1, "Поставь предмет в редакторе", 16, 167, CYAN, (0.50, 0.5))
card(d, 43, 315, 490, 220,
     ["BeaconDraft", "Inspector → Position", "(−1.25, 0.72, 0.9)", "Это точка в World"], CYAN,
     [35, 32, 33, 30])

panel(im, d, 2, "Выбери родителя в игре", 1137, 167, GREEN, (0.55, 0.5))
card(d, 1165, 315, 516, 221,
     ["world → beacon → light", "beacon: (−1.25, 0, 0.9)", "light: (0, 0.72, 0)", "Числа ребёнка локальные"], GREEN,
     [31, 31, 31, 29])

panel(im, d, 3, "Впиши в Swift", 16, 797, BLUE, (0.50, 0.5))
card(d, 43, 940, 799, 216,
     ["beacon.position =", "  SIMD3<Float>(x, 0, 0.9)",
      "let light = makeSphere(", "  radius: 0.23, color: color,",
      "  position: SIMD3<Float>(0, 0.72, 0))"], BLUE,
     [28, 28, 28, 28, 28])

panel(im, d, 4, "Запусти и сравни", 1137, 797, ORANGE, (0.55, 0.5))
card(d, 1165, 938, 649, 212,
     ["Xcode → Cmd + R", "Шар стоит над стойкой?", "Измени только X", "Предскажи результат"], ORANGE,
     [35, 33, 33, 33])
finish(im, d, "Связь проекта редактора с Xcode сама по себе не меняет этот Swift-код.",
       "reality-composer-to-swift.png")


# 4: a material asset is created first, then assigned to one geometry entity.
im, d = start("Как добавить материал на фигуру", "От общего default_material к отдельному зелёному покрытию")
panel(im, d, 1, "Выдели нужный Box", 16, 167, CYAN, (0.50, 0.5), 0.16)
card(d, 43, 320, 550, 213,
     ["Hierarchy → IslandDraft", "Inspector → Model Component", "Material Slots:", "default_material"], CYAN,
     [31, 29, 29, 31])

panel(im, d, 2, "Создай свой ресурс", 1137, 167, ORANGE, (0.57, 0.5), 0.35)
card(d, 1165, 320, 541, 221,
     ["Project Browser → +", "Material → IslandGreen", "Пока на острове старый", "материал"], ORANGE,
     [32, 32, 29, 29])

panel(im, d, 3, "Задай вид поверхности", 16, 797, BLUE, (0.50, 0.5), 0.75)
card(d, 43, 937, 600, 211,
     ["Inspector → Shader", "Physically Based", "Base Color Tint → зелёный", "RGB: 76 / 175 / 95"], BLUE,
     [31, 32, 29, 32])

panel(im, d, 4, "Назначь острову", 1137, 797, GREEN, (0.56, 0.5), 1.0)
card(d, 1165, 937, 650, 214,
     ["Снова выбери IslandDraft", "Model Component →", "Material Slots → IslandGreen", "Проверь цвет в Viewport"], GREEN,
     [30, 30, 30, 30])
finish(im, d, "Ресурс материала сам по себе не перекрашивает фигуру — назначь его в Material Slots.",
       "reality-composer-materials.png")
print("Wrote four Blender-style four-panel diagrams to", ROOT)
