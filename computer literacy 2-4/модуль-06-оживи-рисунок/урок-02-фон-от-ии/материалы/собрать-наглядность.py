from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

lesson = Path(__file__).resolve().parents[1]
previous = lesson.parent / "урок-01-знакомство-и-слои"
font_dir = Path(r"C:\Windows\Fonts")


def font(size):
    return ImageFont.truetype(str(font_dir / "segoeuib.ttf"), size)


def landscape(colors, subject):
    sky, far, ground, light = colors
    image = Image.new("RGB", (800, 600), sky)
    draw = ImageDraw.Draw(image)
    draw.ellipse((628, 42, 713, 127), fill=light)
    draw.polygon([(0, 330), (150, 150), (330, 345), (515, 175),
                  (690, 333), (800, 225), (800, 600), (0, 600)], fill=far)
    draw.polygon([(0, 368), (243, 339), (471, 390), (800, 345),
                  (800, 600), (0, 600)], fill=ground)
    if subject == "observatory":
        draw.rectangle((490, 250, 618, 339), fill="#e1dfef")
        draw.pieslice((482, 192, 625, 323), 180, 360, fill="#7e8eef")
        draw.rectangle((537, 286, 563, 339), fill="#273161")
    elif subject == "dunes":
        draw.polygon([(80, 359), (186, 239), (252, 359)], fill="#fbcc84")
        draw.polygon([(186, 239), (252, 359), (219, 353)], fill="#b97050")
    else:
        draw.polygon([(0, 485), (252, 447), (520, 465), (800, 427),
                      (800, 600), (0, 600)], fill="#3484a4")
        for x in range(60, 780, 160):
            draw.line((x, 520, x + 57, 520), fill="#9adcf0", width=5)
    return image


def robot(draw, x, y, s=1):
    def rect(a, b, c, d):
        return tuple(round(v) for v in (x+a*s, y+b*s, x+c*s, y+d*s))
    draw.rounded_rectangle(rect(-72,-80,72,76), radius=round(23*s), fill="#ffcc57")
    draw.rounded_rectangle(rect(-53,-53,53,24), radius=round(12*s), fill="#253555")
    for dx in (-24, 24):
        draw.ellipse(rect(dx-10,-22,dx+10,-2), fill="#e7fbff")
    draw.line(rect(0,-80,0,-108), fill="#273653", width=max(1, round(7*s)))
    draw.ellipse(rect(-9,-119,9,-101), fill="#fc6f89")


def cards(title, items, path):
    page = Image.new("RGB", (1440, 610), "#eef5ff")
    draw = ImageDraw.Draw(page)
    draw.text((40, 22), title, font=font(43), fill="#183657")
    for i, (caption, picture, note) in enumerate(items):
        x = 35 + 465*i
        draw.rounded_rectangle((x, 107, x+440, 563), radius=24, fill="white")
        draw.text((x+15, 126), caption, font=font(28), fill="#194b82")
        page.paste(picture.resize((410, 307), Image.Resampling.LANCZOS), (x+15, 174))
        draw.text((x+15, 500), note, font=font(22), fill="#183657")
    page.save(path)


assets = lesson / "материалы"
images = lesson / "изображения"
assets.mkdir(exist_ok=True)
images.mkdir(exist_ok=True)
lab = landscape(("#252251","#4d4f84","#37476c","#fee3a5"), "observatory")
desert = landscape(("#f7b990","#d9886c","#be815e","#ffe3ab"), "dunes")
coast = landscape(("#a7eaff","#708fbc","#d7aa69","#fff3ba"), "coast")
for name, picture in [("фон-обсерватория",lab),("фон-дюны",desert),("фон-бухта",coast)]:
    picture.save(assets / f"{name}.png")

base = lab.copy()
robot(ImageDraw.Draw(base), 328, 420)
ready = lab.copy()
d = ImageDraw.Draw(ready)
d.ellipse((238, 470, 418, 514), fill="#252c4d")
robot(d, 328, 420)
cards("Обсерватория Бипа", [
    ("1. Загрузи фон", lab, "Фон занимает весь холст"),
    ("2. Поставь героя", base, "Бип стоит рядом с тропой"),
    ("3. Добавь тень", ready, "Тень видна под корпусом"),
], images / "шаги-обсерватории.png")
rover = desert.copy()
d = ImageDraw.Draw(rover)
d.rectangle((215, 386, 397, 456), fill="#fed363")
for x in (239, 354):
    d.ellipse((x, 436, x+47, 483), fill="#633f4c")
boat = coast.copy()
d = ImageDraw.Draw(boat)
d.polygon([(243, 469), (480, 469), (442, 511), (280, 511)], fill="#ffc85b")
d.polygon([(355, 458), (355, 332), (440, 458)], fill="#fff1d2")
cards("Выбери следующий сюжет", [
    ("Марсоход", rover, "Следы на отдельном слое"),
    ("Бухта", boat, "Лодка и круги на воде"),
    ("Афиша", ready, "Оставь место для заголовка"),
], images / "практика-и-доп.png")
badge = Image.new("RGB", (800,600), "#dae8fa")
d = ImageDraw.Draw(badge)
d.rounded_rectangle((92,132,709,462),radius=36,fill="#3478bd")
d.ellipse((307,192,493,378),fill="#fff2a1")
d.polygon([(364,330),(395,226),(450,326)],fill="#4155a0")
faces = Image.new("RGB",(800,600),"#50668f")
d = ImageDraw.Draw(faces)
robot(d,220,315,1.35)
robot(d,570,315,1.35)
d.arc((195,302,244,332),0,180,fill="white",width=5)
d.ellipse((555,304,580,328),outline="white",width=5)
mist = ready.copy()
fog = Image.new("RGBA",mist.size)
d = ImageDraw.Draw(fog)
d.rounded_rectangle((90,393,655,506),radius=53,fill=(230,245,255,96))
mist = Image.alpha_composite(mist.convert("RGBA"),fog).convert("RGB")
cards("Три задания для мастерской", [
    ("Пропуск", badge, "Сдвинь только эмблему"),
    ("Две рожицы", faces, "Переключи глаза и рот"),
    ("Туман", mist, "Попробуй 100%, 45% и 20%"),
], previous / "изображения" / "мини-проекты.png")
