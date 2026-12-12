"""Собирает PNG урока 25. Реальные панели берутся из руководства Krita.

Источник: https://docs.krita.org/en/user_manual/getting_started/basic_concepts.html
и https://docs.krita.org/en/reference_manual/dockers/layers.html
Лицензия исходных снимков и производных карт: CC BY-SA 4.0, Krita Manual.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "изображения"
W, H = 1600, 900
INK = "#19334f"
BLUE = "#1674d1"
PURPLE = "#6e46ce"
YELLOW = "#ffc841"

def font(size, bold=False):
    path = r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf"
    return ImageFont.truetype(path, size)

def base(title, subtitle):
    im = Image.new("RGB", (W, H), "#eef6ff")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((36, 26, W-36, H-30), 34, fill="white", outline="#cadef5", width=3)
    d.rounded_rectangle((36, 26, W-36, 146), 34, fill="#1764b0")
    d.rectangle((36, 112, W-36, 146), fill="#1764b0")
    d.text((70, 47), title, font=font(51, True), fill="white")
    d.text((73, 107), subtitle, font=font(23), fill="#d5ecff")
    return im, d

def card(d, box, title, lines, color=BLUE):
    d.rounded_rectangle(box, 24, fill="#f2f7ff", outline="#c9def1", width=2)
    x,y,x2,y2=box
    d.rounded_rectangle((x+14,y+14,x2-14,y+65),15,fill=color)
    d.text((x+31,y+20),title,font=font(30,True),fill="white")
    yy=y+81
    for line in lines:
        d.text((x+27,yy),line,font=font(26),fill=INK)
        yy+=43

def tag(d, x, y, num, text, target, color=YELLOW):
    d.line([(x+20,y+20),target],fill=color,width=7)
    d.ellipse((x,y,x+44,y+44),fill=color,outline="#a96b00",width=2)
    d.text((x+12,y+4),str(num),font=font(26,True),fill=INK)
    d.rounded_rectangle((x+49,y-3,x+49+min(470,len(text)*17),y+46),13,fill="white",outline=color,width=3)
    d.text((x+61,y+3),text,font=font(25,True),fill=INK)

# 1. Карта реального окна. Никакой отрисованной имитации интерфейса.
im,d=base("Krita: где что находится", "Подлинное окно Krita из официального руководства; подписи добавлены для урока")
shot=Image.open(OUT/"источник-интерфейс-krita.png").convert("RGB")
shot.thumbnail((1460,675))
im.paste(shot,(70,166))
d.rounded_rectangle((70,839,1530,868),8,fill="#dbeaff")
d.text((84,840),"У школьной версии цвет и положение панелей могут отличаться. Ищем названия и значки.",font=font(18),fill=INK)
# Координаты привязаны к подлинному снимку 1366x768, масштаб 0.879.
sx=shot.width/1366; sy=shot.height/768
def target(x,y): return (70+int(x*sx),166+int(y*sy))
tag(d,80,183,1,"Меню File / Файл",target(38,42))
tag(d,390,183,2,"Размер кисти",target(950,70))
tag(d,870,183,3,"Цвет",target(1116,185))
tag(d,100,475,4,"Инструменты",target(28,220))
tag(d,450,720,5,"Холст",target(493,380))
tag(d,990,575,6,"Слои",target(1110,345))
im.save(OUT/"инфо-интерфейс-krita.png")

# 2. Реальная панель слоёв: выделяем четыре действия.
im,d=base("Панель Layers: четыре нужных места", "Это настоящий докер Krita. На уроке ищем глаз, имя слоя, плюс и порядок.")
panel=Image.open(OUT/"источник-панель-слоёв.png").convert("RGB")
panel=panel.resize((705,591))
im.paste(panel,(70,192))
tag(d,690,234,1,"Глаз — показать/спрятать",(91,337))
tag(d,690,343,2,"Строка — активный слой",(310,667))
tag(d,690,452,3,"Плюс — новый слой",(96,760))
tag(d,690,561,4,"Стрелки — поднять/опустить",(211,759))
d.rounded_rectangle((825,704,1492,799),20,fill="#eaf5e9")
d.text((852,721),"Рисуем только на выделенном слое.",font=font(29,True),fill="#22613f")
im.save(OUT/"инфо-панель-слоёв.png")

# 3. Схема действий, а не рисунок несуществующего интерфейса.
im,d=base("От пустого холста до двух миров", "Короткая карта работы: после каждого шага есть видимый результат")
steps=[
 ("1. Лист",["Создать документ", "800 × 600 пикселей", "На экране белый холст"],BLUE),
 ("2. ДЕНЬ",["Новый слой", "Голубое небо, солнце", "Слой выше Background"],"#3b9f70"),
 ("3. НОЧЬ",["Новый слой", "Тёмное небо, звёзды", "Слой выше ДНЯ"],PURPLE),
 ("4. БИП",["Новый верхний слой", "Тело, глаза, антенна", "Герой виден всегда"],"#d47d12"),
]
for i,(t,ls,c) in enumerate(steps):
    x=65+(i%2)*740; y=180+(i//2)*320
    card(d,(x,y,x+690,y+285),t,ls,c)
d.rounded_rectangle((80,825,1520,863),12,fill="#fff0c1")
d.text((111,828),"Глаз у слоя НОЧЬ: видно / не видно → герой остаётся, мир меняется.",font=font(23,True),fill=INK)
im.save(OUT/"инфо-шаги-портал.png")

def world(d,box,night=False,hero=True):
    x,y,x2,y2=box
    d.rounded_rectangle(box,24,fill="#172b5e" if night else "#8ed9ff",outline="#386aa0",width=3)
    d.ellipse((x2-110,y+35,x2-42,y+103),fill="#f4f4e3" if night else "#ffce42")
    if night:
        for dx,dy in [(90,60),(170,90),(300,56),(400,145),(45,160),(260,182)]:
            d.ellipse((x+dx,y+dy,x+dx+8,y+dy+8),fill="#fff4a8")
    d.polygon([(x,y2-85),(x+130,y2-145),(x+280,y2-80),(x2,y2-123),(x2,y2),(x,y2)],fill="#3e6e72" if night else "#66b96c")
    if hero:
        cx=(x+x2)//2; cy=y2-142
        d.rounded_rectangle((cx-60,cy-85,cx+60,cy+55),28,fill="#ffca31",outline="#384e77",width=6)
        d.rounded_rectangle((cx-42,cy-50,cx+42,cy+18),12,fill="#244b79")
        for off in (-20,20): d.ellipse((cx+off-10,cy-30,cx+off+10,cy-10),fill="#d8f8ff")
        d.line([(cx,cy-85),(cx,cy-116)],fill="#384e77",width=7)
        d.ellipse((cx-10,cy-130,cx+10,cy-110),fill="#ff5e7b")

# 4. Видимый результат проекта.
im,d=base("Портал Бипа: два мира, один герой", "Мы не перерисовываем робота — переключаем видимость слоя НОЧЬ")
world(d,(85,205,770,690),False)
world(d,(830,205,1515,690),True)
d.text((285,704),"ДЕНЬ",font=font(42,True),fill=BLUE)
d.text((1062,704),"НОЧЬ",font=font(42,True),fill=PURPLE)
card(d,(310,775,1290,854),"Порядок слоёв",[""],PURPLE)
d.text((633,797),"БИП  /  НОЧЬ  /  ДЕНЬ  /  Background",font=font(26,True),fill="white")
im.save(OUT/"инфо-результат-портал.png")

# 5. Практика: другой сюжет и другое действие со слоями.
im,d=base("Практика: маяк во время грозы", "Два независимых переключателя: луч света и внезапный дождь — каждый на своём слое")
world(d,(75,205,820,650),True,False)
for cx,cy in [(155,285),(230,265),(285,290),(690,255),(735,282)]:
    d.ellipse((cx,cy,cx+105,cy+55),fill="#a8b7cc")
for rx,ry in [(145,370),(195,385),(255,370),(295,400),(570,360),(650,390),(730,365)]:
    d.line((rx,ry,rx-17,ry+45),fill="#83c7f5",width=6)
d.polygon([(325,610),(415,320),(505,610)],fill="#f8e9d1",outline="#724b46")
d.ellipse((399,348,431,380),fill="#ffdd74")
d.polygon([(415,362),(715,290),(715,420)],fill="#ffef8a")
card(d,(865,215,1510,635),"Задачи художника",[
 "Маяк стоит неподвижно.","Луч света — отдельный слой.","Дождь — отдельный слой.","Спрячь дождь: стало ясно.","Спрячь луч: маяк погас."],BLUE)
d.text((133,731),"Проверка: море и маяк не исчезают при переключении погоды.",font=font(30,True),fill=INK)
im.save(OUT/"инфо-практика-маяк.png")

# 6. Догоняющее задание с другим объектом.
im,d=base("Для пропустивших: остров с вулканом", "Три плёнки: остров, вулкан и дым. Меняем только дым.")
world(d,(75,205,820,650),False,False)
d.polygon([(250,610),(440,330),(620,610)],fill="#8f7582")
d.polygon([(380,420),(440,330),(500,420)],fill="#e8684d")
for xx,yy in [(405,285),(445,250),(470,195)]: d.ellipse((xx,yy,xx+55,yy+40),fill="#b1b8c5")
card(d,(865,215,1510,635),"Проверь себя",[
 "Остров не пропадает.","Вулкан не пропадает.","Глаз у ДЫМА меняет погоду.","Дым можно сдвинуть отдельно."],"#d47d12")
d.text((125,731),"Это тот же навык слоёв, но новая собственная картинка.",font=font(30,True),fill=INK)
im.save(OUT/"инфо-доп-вулкан.png")

print("PNG ready:", *(p.name for p in OUT.glob('инфо-*.png')), sep="\n")
