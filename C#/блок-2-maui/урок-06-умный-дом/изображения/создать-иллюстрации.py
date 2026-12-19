"""Создаёт технические SVG и нарисованный референс SmartHomeApp (Pillow)."""
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
BG, INK, BLUE = "#F4F7FA", "#22364B", "#2769A5"


def rect(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="white" stroke="#B9CBDC" stroke-width="2"/>'


def txt(x, y, s, size=20, color=INK):
    return f'<text x="{x}" y="{y}" font-family="Segoe UI,Arial" font-size="{size}" fill="{color}">{escape(s)}</text>'


def svg(name, title, body, w=900, h=360):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'
        f'<rect width="{w}" height="{h}" fill="{BG}"/>{txt(30,45,title,28)}{body}</svg>',
        encoding="utf-8",
    )


body = ""
for x, title, value in [(25,"Switch","да / нет"),(245,"Slider","0…100"),(465,"Stepper","16…30"),(685,"ProgressBar","0…1")]:
    body += rect(x,95,190,175)+txt(x+15,145,title,22)+txt(x+15,190,value,21,BLUE)
body += txt(35,325,"Три элемента меняют значение; ProgressBar только показывает долю яркости.",19)
svg("четыре-элемента.svg","Четыре элемента управления",body)

body = rect(35,100,235,150)+rect(330,100,235,150)+rect(625,100,235,150)
body += txt(55,145,"Действие",22)+txt(55,190,"двигай / нажимай",18)
body += txt(280,185,"→",34,BLUE)+txt(350,145,"Событие",22)+txt(350,190,"Toggled / ValueChanged",17)
body += txt(575,185,"→",34,BLUE)+txt(645,145,"UpdateHome()",21)+txt(645,190,"надписи и шкала",18)
svg("событие-и-экран.svg","Выбор сразу меняет экран",body)

body = rect(35,95,830,215)
body += txt(60,145,"Slider.Value = 60",24)+txt(380,145,"60 / 100.0 = 0.6",24,BLUE)
body += txt(60,200,"Шкала ползунка: 0…100",20)+txt(470,200,"Шкала индикатора: 0…1",20)
body += txt(60,270,"При выключении света Progress = 0; выбранное значение Slider остаётся 60.",18)
svg("две-шкалы.svg","Яркость и индикатор: разные шкалы",body)

body = rect(35,95,830,210)
body += txt(60,145,"ready = false",23)+txt(355,145,"InitializeComponent()",23)+txt(690,145,"ready = true",23)
body += txt(280,145,"→",30,BLUE)+txt(620,145,"→",30,BLUE)
body += txt(60,205,"Пока XAML создаёт элементы, их события могут сработать.",20)
body += txt(60,255,"После создания страницы вызываем UpdateHome() один раз.",20)
svg("порядок-запуска.svg","Когда безопасно обновлять страницу?",body)

# Референс заполненного состояния, соответствующего значениям в XAML и C#.
im = Image.new("RGB", (640, 840), BG)
d = ImageDraw.Draw(im)
normal = Path("C:/Windows/Fonts/segoeui.ttf")
bold = Path("C:/Windows/Fonts/segoeuib.ttf")


def font(size, heavy=False):
    return ImageFont.truetype(str(bold if heavy else normal), size)


def label(x, y, s, size=20, heavy=False, color=INK):
    d.text((x,y),s,font=font(size,heavy),fill=color)


label(40,38,"Умный дом",30,True)
label(40,88,"Управляй светом и температурой",18,color="#526579")
label(40,145,"Освещение",22,True)
d.rounded_rectangle((40,193,98,225),radius=16,fill=BLUE)
d.ellipse((70,196,95,222),fill="white")
label(116,194,"Свет включён",20)
label(40,260,"Яркость: 60 %",20)
d.line([(47,329),(593,329)],fill="#C7D7E5",width=7)
d.line([(47,329),(374,329)],fill=BLUE,width=7)
d.ellipse((362,317,386,341),fill="white",outline=BLUE,width=3)
label(40,373,"Индикатор яркости",18,color="#526579")
d.rounded_rectangle((40,414,600,431),radius=8,fill="#D4DFE9")
d.rounded_rectangle((40,414,376,431),radius=8,fill=BLUE)
label(40,486,"Температура",22,True)
d.rounded_rectangle((40,539,92,582),radius=8,fill="white",outline="#C7D7E5",width=2)
d.rounded_rectangle((94,539,146,582),radius=8,fill="white",outline="#C7D7E5",width=2)
label(56,542,"−",27,color=BLUE)
label(111,542,"+",27,color=BLUE)
label(177,548,"22 °C",21)
label(40,631,"Свет включён, температура 22 °C",19)
d.rounded_rectangle((40,699,600,764),radius=12,fill=BLUE)
d.text((320,731),"Вернуть настройки",font=font(21,True),fill="white",anchor="mm")
im.save(OUT / "итоговый-проект.png")
