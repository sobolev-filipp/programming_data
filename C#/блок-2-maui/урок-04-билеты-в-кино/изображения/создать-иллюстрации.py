"""Создаёт технические иллюстрации урока 4. Требуется Pillow для PNG-референса."""
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
INK = '#3C2B3F'
PURPLE = '#704763'
SOFT = '#F7F1EB'
LINE = '#D8C8D1'

def box(x, y, w, h, fill='#FFFFFF'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{LINE}" stroke-width="2"/>'

def text(x, y, value, size=20, color=INK, anchor='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" fill="{color}">{escape(value)}</text>'

def arrow(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{PURPLE}" stroke-width="3" marker-end="url(#arrow)"/>'

def save(name, title, body, w=900, h=400):
    content = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{PURPLE}"/></marker></defs>
<rect width="{w}" height="{h}" fill="#FBF8F5"/>{text(30,42,title,27)}{body}</svg>'''
    (OUT/name).write_text(content, encoding='utf-8')

b = box(35,110,360,170)+box(475,110,360,170)
b += text(55,145,'Entry: одна строка',23)+text(55,195,'Имя: Маша',21)
b += text(495,145,'Editor: несколько строк',23)+text(495,195,'Пожелание:',21)
b += text(495,225,'места рядом с друзьями',19)
b += text(35,340,'Оба элемента хранят текст в свойстве Text.',20)
save('entry-vs-editor.svg','Какой элемент выбрать для ввода?',b)

b = box(40,100,235,130)+box(335,100,240,130)+box(635,100,225,130)
b += text(157,150,'Editor.Text',22,anchor='middle')+text(157,185,'«Места рядом»',18,anchor='middle')
b += arrow(280,165,328,165)+text(455,150,'TextChanged',22,anchor='middle')
b += text(455,185,'e.NewTextValue',18,anchor='middle')+arrow(580,165,628,165)
b += text(747,150,'LengthLabel',22,anchor='middle')+text(747,185,'«Символов: 11»',18,anchor='middle')
b += text(40,310,'e.OldTextValue — текст до изменения; e.NewTextValue — после.',20)
save('editor-textchanged.svg','Что происходит при изменении Editor?',b)

b = ''
steps=[('Имя','не пустое'),('Фильм','выбран'),('Количество','целое 1–5'),('Цена','× количество'),('Билет','показать')]
for i,(a,c) in enumerate(steps):
    x=20+i*175
    b += box(x,125,155,105,'#F1E6EC' if i<3 else '#E9F4ED')
    b += text(x+77,165,a,20,anchor='middle')+text(x+77,195,c,16,anchor='middle')
    if i<4:b+=arrow(x+158,177,x+172,177)
b += text(30,315,'При ошибке: сообщение и return. Старый билет скрываем.',20)
save('проверка-билета.svg','Проверяем данные по порядку',b)

# Референс формы, повторяющий состав и порядок элементов итогового XAML.
im=Image.new('RGB',(640,1030),SOFT)
d=ImageDraw.Draw(im)
normal=Path('C:/Windows/Fonts/segoeui.ttf')
bold=Path('C:/Windows/Fonts/segoeuib.ttf')
def f(size,heavy=False):return ImageFont.truetype(str(bold if heavy else normal),size)
def label(y,s,heavy=False,size=19,color=INK):d.text((42,y),s,font=f(size,heavy),fill=color)
def field(y,s,height=55):
    d.rounded_rectangle((40,y,600,y+height),radius=10,fill='white',outline=LINE,width=2)
    d.text((58,y+height/2),s,font=f(19),fill='#756D77',anchor='lm')
def picker(y,s):
    d.rounded_rectangle((40,y,600,y+55),radius=10,fill='white',outline=PURPLE,width=2)
    d.text((58,y+27),s,font=f(19),fill=INK,anchor='lm')
    # Стрелка показывает, что фильм выбирают из списка, а не вводят вручную.
    d.line([(562,y+23),(572,y+33),(582,y+23)],fill=PURPLE,width=3,joint='curve')
label(32,'Билет в кино',True,30)
label(83,'Заполни форму и нажми «Создать билет»',size=17,color='#655869')
label(125,'Твоё имя',True);field(155,'Маша')
label(219,'Привет, Маша!',size=16,color='#655869')
label(260,'Фильм',True);picker(290,'Полёт к звёздам')
label(352,'Цена одного билета: 350 ₽',size=19,color=PURPLE)
label(392,'Сколько билетов? (от 1 до 5)',True);field(422,'2')
label(492,'Пожелание (необязательно)',True);field(523,'Места рядом',100)
label(631,'Символов: 11 из 80',size=16,color='#655869')
d.rounded_rectangle((40,668,600,726),radius=11,fill=PURPLE)
d.text((320,698),'Создать билет',font=f(21,True),fill='white',anchor='mm')
label(743,'Билет готов.',size=17,color=PURPLE)
d.rounded_rectangle((40,783,600,973),radius=10,fill='white',outline=PURPLE,width=2)
d.text((58,799),'КИНОТЕАТР «ЛУНА»',font=f(19,True),fill=PURPLE)
for i,s in enumerate(['Зритель: Маша','Фильм: Полёт к звёздам','Билетов: 2','Итого: 700 ₽','Пожелание: Места рядом']):
    d.text((58,830+i*23),s,font=f(16),fill=INK)
im.save(OUT/'итоговый-проект.png')
