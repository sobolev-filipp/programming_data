"""Рисует схемы и референс страницы урока 5. Нужен Pillow."""
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
INK, ORANGE, PALE = "#653B27", "#A34822", "#FFF8F0"


def svg(name, title, body, width=900, height=360):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
        f'<rect width="{width}" height="{height}" fill="{PALE}"/>'
        f'<text x="30" y="44" font-family="Segoe UI,Arial" font-size="28" fill="{INK}">{escape(title)}</text>'
        f'{body}</svg>', encoding="utf-8")


def rect(x, y, w, h, fill="white"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="#E2C6B3" stroke-width="2"/>'


def txt(x, y, value, size=20, color=INK):
    return f'<text x="{x}" y="{y}" font-family="Segoe UI,Arial" font-size="{size}" fill="{color}">{escape(value)}</text>'


body = rect(30,85,400,225) + rect(470,85,400,225)
body += txt(50,120,"RadioButton: один из группы",22)
body += txt(55,165,"◉  Маленькая — 300 ₽") + txt(55,205,"○  Средняя — 400 ₽")
body += txt(55,245,"○  Большая — 500 ₽")
body += txt(490,120,"CheckBox: независимые добавки",22)
body += txt(495,165,"☑  Сыр +50 ₽") + txt(495,205,"☑  Грибы +40 ₽")
body += txt(495,255,"Оба флажка могут быть включены.",18)
svg("radio-и-checkbox.svg","Как выбирать варианты?",body)

body = rect(35,90,830,225)
body += txt(55,135,"GroupName = PizzaSize",24)
body += txt(55,182,"Маленькая   ○     Средняя   ◉     Большая   ○",23)
body += txt(55,230,"Новый выбор снимает отметку с прежнего размера.",20)
body += txt(55,274,"У флажков добавок GroupName нет: они независимы.",20)
svg("группа-размеров.svg","Одна группа — один выбранный размер",body)

body = rect(30,95,250,170)+rect(325,95,250,170)+rect(620,95,250,170)
body += txt(50,135,"Выбор на странице",20)+txt(50,185,"Radio / CheckBox",18)+txt(50,215,"Picker",18)
body += txt(295,188,"→",35,ORANGE)+txt(345,135,"Событие",20)+txt(345,185,"CheckedChanged",18)+txt(345,215,"SelectedIndexChanged",18)
body += txt(590,188,"→",35,ORANGE)+txt(640,135,"UpdatePrice()",20)+txt(640,185,"Цена: 490 ₽",21,ORANGE)
svg("событие-и-цена.svg","Почему цена меняется сразу?",body)

body = rect(35,90,830,225)
body += txt(60,140,"Средняя пицца",24)+txt(375,140,"400 ₽",24,ORANGE)
body += txt(60,185,"Сыр + грибы",24)+txt(375,185,"50 ₽ + 40 ₽",24,ORANGE)
body += txt(60,245,"Итого",26)+txt(375,245,"490 ₽",28,ORANGE)
body += txt(550,180,"Каждый расчёт начинается",19)+txt(550,210,"с цены выбранного размера.",19)
svg("расчёт-цены.svg","Считаем стоимость заново",body)

body = rect(30,85,400,245) + rect(470,85,400,245)
body += txt(50,120,"baseNames → Picker.Items",22)
body += txt(50,165,'[0]  «Тонкая»',20)+txt(50,205,'[1]  «Пышная»',20)
body += txt(50,265,"foreach добавляет оба пункта",18)
body += txt(490,120,"sizePrices → RadioButton и цена",21)
body += txt(490,165,"[0]  Маленькая — 300 ₽",19)
body += txt(490,205,"[1]  Средняя — 400 ₽",19)
body += txt(490,245,"[2]  Большая — 500 ₽",19)
svg("массивы-и-picker.svg","Два массива — два назначения",body)

# Референс заполненной страницы: выбранная средняя пицца, обе добавки, тонкая основа.
im = Image.new("RGB", (640, 940), PALE)
d = ImageDraw.Draw(im)
normal = Path("C:/Windows/Fonts/segoeui.ttf")
bold = Path("C:/Windows/Fonts/segoeuib.ttf")


def font(size, heavy=False):
    return ImageFont.truetype(str(bold if heavy else normal), size)


def label(y, value, size=20, heavy=False, color=INK):
    d.text((40,y), value, font=font(size,heavy), fill=color)


label(30,"Собери пиццу",30,True)
label(78,"Выбери размер, основу и добавки",18,color="#725E50")
label(127,"Размер",20,True)
for y, value, checked in [(165,"Маленькая — 300 ₽",False),(216,"Средняя — 400 ₽",True),(267,"Большая — 500 ₽",False)]:
    d.ellipse((41,y,69,y+28),fill="white",outline=ORANGE,width=2)
    if checked: d.ellipse((48,y+7,62,y+21),fill=ORANGE)
    d.text((85,y+1),value,font=font(20),fill=INK)
label(335,"Основа",20,True)
d.rounded_rectangle((40,372,600,430),radius=10,fill="white",outline="#D9B69B",width=2)
d.text((58,385),"Тонкая",font=font(20),fill=INK)
d.line([(560,393),(571,404),(582,393)],fill=ORANGE,width=3)
label(466,"Добавки",20,True)
for y, value in [(507,"Сыр +50 ₽"),(560,"Грибы +40 ₽")]:
    d.rounded_rectangle((41,y,70,y+29),radius=4,fill=ORANGE,outline=ORANGE)
    d.line([(48,y+14),(54,y+20),(64,y+8)],fill="white",width=3)
    d.text((85,y),value,font=font(20),fill=INK)
label(622,"Цена: 490 ₽",24,True,ORANGE)
d.rounded_rectangle((40,684,600,746),radius=12,fill=ORANGE)
d.text((320,715),"Оформить заказ",font=font(21,True),fill="white",anchor="mm")
label(784,"Заказ: средняя пицца, тонкая основа,",18)
label(815,"сыр, грибы. Цена: 490 ₽",18)
im.save(OUT / "итоговый-проект.png")
