"""Воспроизводимые учебные схемы урока 3. Запуск: python создать-схемы.py."""
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
INK, BLUE, LIGHT, EDGE, GREEN = '#183153', '#385EA8', '#EDF2FA', '#C6D3E7', '#DDF4EA'

def svg(name, title, body, w=900, h=420):
    content = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<rect width="{w}" height="{h}" fill="#F8FAFD"/>
<text x="32" y="42" font-family="Segoe UI,Arial,sans-serif" font-size="27" font-weight="700" fill="{INK}">{escape(title)}</text>
{body}</svg>'''
    (OUT/name).write_text(content, encoding='utf-8')

def rect(x,y,w,h,fill=LIGHT,stroke=EDGE,r=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'

def txt(x,y,s,size=20,color=INK,anchor='start',weight='400'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>'

def line(x1,y1,x2,y2,color=BLUE):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="3" fill="none" marker-end="url(#arrow)"/>'

ARROW='<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#385EA8"/></marker></defs>'

b=rect(35,95,370,270)+txt(55,130,'VerticalStackLayout',22,weight='700')
for i,s in enumerate(['Заголовок','Экран','Кнопка']):
    b+=rect(65,160+i*60,310,46,'#D9E6F7')+txt(220,190+i*60,s,18,anchor='middle')
b+=rect(465,95,400,270)+txt(485,130,'Grid: 2 строки × 3 столбца',21,weight='700')
for row in range(2):
    for col in range(3):
        b+=rect(490+col*116,160+row*85,104,70,'#D9E6F7')+txt(542+col*116,203+row*85,str(row*3+col+1),20,anchor='middle')
svg('stack-vs-grid.svg','Стек задаёт порядок; Grid задаёт адрес ячейки',b)

b=txt(130,95,'Столбец 0',19,anchor='middle')+txt(375,95,'Столбец 1',19,anchor='middle')+txt(620,95,'Столбец 2',19,anchor='middle')
for row in range(3):
    b+=txt(30,165+row*88,'Строка '+str(row),19)
    for col in range(3):
        x,y=145+col*245,125+row*88
        b+=rect(x,y,220,72,'#D9E6F7' if row==1 and col==2 else LIGHT)
        b+=txt(x+110,y+42,f'({row}, {col})',22,anchor='middle')
svg('grid-rows-columns.svg','Индексы строк и столбцов начинаются с нуля',b,h=440)

b=rect(85,120,620,210,'#FFFFFF')
for row in range(2):
    for col in range(3):
        x,y=100+col*195,135+row*90
        b+=rect(x,y,180,75,GREEN if (row,col)==(1,2) else LIGHT)
        b+=txt(x+90,y+45,'Кнопка' if (row,col)==(1,2) else 'ячейка',19,anchor='middle')
b+=txt(100,370,'Grid.Row="1"  Grid.Column="2" → вторая строка, третий столбец',20)
svg('grid-cell-position.svg','Размещение одного элемента',b)

b=txt(36,96,'Доступно 400 единиц: 100, *, 2*',22,weight='700')
for x,w,s,c in [(36,160,'100','#D9E6F7'),(204,160,'100','#DFE7FA'),(372,320,'200',GREEN)]:
    b+=rect(x,125,w,75,c)+txt(x+w/2,171,s,22,anchor='middle')
b+=txt(36,245,'Окно стало шире: доступно 700 единиц',22,weight='700')
for x,w,s,c in [(36,100,'100','#D9E6F7'),(144,200,'200','#DFE7FA'),(352,400,'400',GREEN)]:
    b+=rect(x,275,w,75,c)+txt(x+w/2,321,s,22,anchor='middle')
b+=txt(36,390,'Auto берёт размер по содержимому; * делит оставшееся место.',18)
svg('grid-sizing.svg','Фиксированный размер, Auto и звёздочки',b,h=430)

b=txt(45,100,'*, 2*, 3* = шесть долей остатка',22,weight='700')
for x,w,s in [(45,120,'1 доля'),(175,240,'2 доли'),(425,360,'3 доли')]:
    b+=rect(x,150,w,100,'#D9E6F7' if w==120 else (GREEN if w==360 else '#DFE7FA'))+txt(x+w/2,210,s,21,anchor='middle')
b+=txt(45,320,'Если осталось 600 единиц → 100 + 200 + 300.',20)
b+=txt(45,360,'Если осталось 300 единиц → 50 + 100 + 150.',20)
svg('grid-star-ratios.svg','Как делится свободное пространство',b)

b=txt(36,98,'ColumnSpan="3"',20,weight='700')+rect(36,115,720,70,'#D9E6F7')+txt(395,158,'Табло занимает столбцы 0–2',21,anchor='middle')
for row in range(2):
    for col in range(3):
        b+=rect(36+col*245,200+row*80,230,65,GREEN if col==2 else LIGHT)
        if col==2 and row==0:
            b+=txt(36+col*245+115,240,'Пуск ↓',19,anchor='middle')
b+=txt(36,395,'Row="1" + RowSpan="2" → строки 1 и 2.',20)
svg('grid-span.svg','Одна кнопка может занять несколько ячеек',b,h=430)

b=rect(65,105,690,250,'#FFFFFF')+txt(75,95,'Grid',18,weight='700')
b+=rect(95,145,290,160,'#E1EDFD')+rect(435,145,290,160,'#E1EDFD')
b+=rect(115,165,250,120,GREEN)+rect(455,165,250,120,GREEN)
b+=txt(95,135,'Padding: 30',18)+txt(388,230,'Spacing',18)+txt(115,330,'Margin у левого элемента: 20',18)
svg('grid-spacing.svg','Где находятся отступы',b)

keys=[['C','÷','×','−'],['7','8','9','+'],['4','5','6','='],['1','2','3','='],['0','0','.','=']]
b=''
for row,labels in enumerate(keys):
    for col,label in enumerate(labels):
        x,y=58+col*170,85+row*62
        if row==4 and col==1: continue
        if row in (3,4) and col==3: continue
        w=330 if row==4 and col==0 else 155
        h=178 if row==2 and col==3 else 53
        c=BLUE if label=='=' else ('#D9E6F7' if label in ['C','÷','×','−','+'] else '#FFFFFF')
        b+=rect(x,y,w,h,c)
        b+=txt(x+w/2,y+h/2+7,label,25,'#FFFFFF' if label=='=' else INK,anchor='middle',weight='700')
svg('calculator-layout.svg','Пять строк кнопок; широкий 0 и высокий =',b,w=770,h=425)

b=ARROW+rect(40,155,175,92,'#D9E6F7')+txt(128,190,'Кнопка 8',21,anchor='middle')+txt(128,222,'Clicked',18,anchor='middle')
b+=line(220,201,305,201)+rect(310,145,250,112,LIGHT)+txt(435,185,'OnDigitClicked',20,anchor='middle')+txt(435,217,'sender → Button.Text',17,anchor='middle')
b+=line(565,201,635,201)+rect(640,155,215,92,GREEN)+txt(748,190,'DisplayLabel',20,anchor='middle')+txt(748,222,'Text = "8"',18,anchor='middle')
b+=txt(45,330,'EventArgs e не содержит текст кнопки: читаем его из sender.',19)
svg('calculator-events.svg','Один обработчик работает для всех цифр',b)

b=ARROW
stages=[('12','Экран'),('+','Операция'),('8','Второе число'),('=','Вычисление'),('20','Результат')]
for i,(big,small) in enumerate(stages):
    x=22+i*174
    b+=rect(x,135,145,100,'#D9E6F7' if i<4 else GREEN)+txt(x+72,179,big,29,anchor='middle',weight='700')+txt(x+72,208,small,16,anchor='middle')
    if i<4:b+=line(x+148,185,x+170,185)
b+=txt(40,310,'Поля класса сохраняют 12 и + между отдельными нажатиями.',20)
svg('calculator-state.svg','Какие данные остаются в памяти страницы',b)

b=ARROW
stages=['Первое число','Выбери знак','Второе число','Нажми =','Покажи ответ']
for i,s in enumerate(stages):
    x=20+i*175
    b+=rect(x,145,150,90,GREEN if i==4 else LIGHT)+txt(x+75,195,s,18,anchor='middle',weight='700')
    if i<4:b+=line(x+153,190,x+172,190)
b+=txt(30,315,'Если второе число — 0 при ÷, вместо вычисления покажи ошибку.',19)
svg('calculator-algorithm.svg','Порядок вычисления',b)

# Референс итогового окна. Рисуем тот же порядок кнопок и подписи, что в XAML.
im=Image.new('RGB',(600,720),'#EDF2FA');d=ImageDraw.Draw(im)
font_path=Path('C:/Windows/Fonts/segoeui.ttf')
bold_path=Path('C:/Windows/Fonts/segoeuib.ttf')
def font(size,bold=False):return ImageFont.truetype(str(bold_path if bold else font_path),size)
d.text((52,35),'Калькулятор',fill='#183153',font=font(30,True))
d.text((52,85),'Сначала число, затем действие и второе число',fill='#425B7A',font=font(16))
d.rounded_rectangle((52,130,548,250),radius=14,fill='white',outline='#C6D3E7',width=2)
d.text((75,147),'Готов к работе',fill='#527099',font=font(16))
d.text((500,187),'0',fill='#183153',font=font(48),anchor='ra')
for row,labels in enumerate(keys):
    for col,label in enumerate(labels):
        if row==4 and col==1 or row in (3,4) and col==3:continue
        x,y=52+col*126,275+row*76
        w=244 if row==4 and col==0 else 118
        h=220 if row==2 and col==3 else 68
        fill='#385EA8' if label=='=' else ('#D9E6F7' if label in ['C','÷','×','−','+'] else '#FFFFFF')
        d.rounded_rectangle((x,y,x+w,y+h),radius=12,fill=fill)
        d.text((x+w/2,y+h/2),label,fill='#FFFFFF' if label=='=' else '#183153',font=font(28,True),anchor='mm')
im.save(OUT/'итоговый-проект.png')
