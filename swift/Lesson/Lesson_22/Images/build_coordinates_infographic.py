"""Draw the lesson 22 coordinate infographic from the project's actual numbers.

Run with: python Images/build_coordinates_infographic.py
Requires Pillow. The rendered scene in panel 1 is the existing lesson illustration,
not an Xcode screenshot. All coordinate labels are drawn deterministically.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "coordinates-world-local.png"
SCENE = ROOT / "beacons-preview.png"
W, H = 2200, 1490
S = 2

NAVY = (4, 19, 34)
PANEL = (8, 39, 62)
CYAN = (16, 222, 245)
ORANGE = (255, 122, 18)
WHITE = (247, 252, 255)
MUTED = (171, 207, 226)
XCOL = (255, 110, 125)
YCOL = (92, 178, 255)
ZCOL = (255, 211, 105)
GREEN = (83, 180, 90)

def first_font(*paths):
    for path in paths:
        candidate = Path(path)
        if candidate.exists():
            return candidate
    raise FileNotFoundError("Нужен шрифт Arial или DejaVu Sans с кириллицей")

FONTS = {
    "regular": first_font("C:/Windows/Fonts/arial.ttf",
                          "/Library/Fonts/Arial.ttf",
                          "/System/Library/Fonts/Supplemental/Arial.ttf",
                          "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    "bold": first_font("C:/Windows/Fonts/arialbd.ttf",
                       "/Library/Fonts/Arial Bold.ttf",
                       "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                       "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
}

def font(size, bold=False):
    return ImageFont.truetype(str(FONTS["bold" if bold else "regular"]), size * S)

def box(x0, y0, x1, y1):
    return tuple(int(v * S) for v in (x0, y0, x1, y1))

def xy(x, y):
    return int(x * S), int(y * S)

def tx(draw, x, y, value, size=28, fill=WHITE, bold=False, anchor="lt"):
    draw.text(xy(x, y), value, font=font(size, bold), fill=fill, anchor=anchor,
              stroke_width=0)

def rr(draw, area, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box(*area), radius=radius*S, fill=fill,
                           outline=outline, width=width*S)

def line(draw, pts, fill, width=3, joint="curve"):
    draw.line([xy(*p) for p in pts], fill=fill, width=width*S, joint=joint)

def dot(draw, x, y, r, fill, outline=None, width=2):
    draw.ellipse(box(x-r, y-r, x+r, y+r), fill=fill, outline=outline, width=width*S)

def arrow(draw, start, end, color, width=7, head=19):
    line(draw, [start, end], color, width)
    ang = math.atan2(end[1]-start[1], end[0]-start[0])
    a = (end[0]-head*math.cos(ang-0.55), end[1]-head*math.sin(ang-0.55))
    b = (end[0]-head*math.cos(ang+0.55), end[1]-head*math.sin(ang+0.55))
    draw.polygon([xy(*end), xy(*a), xy(*b)], fill=color)

def sphere(draw, cx, cy, r, base):
    # Soft shadow and multiple rings make the top-view markers read as 3D balls.
    dot(draw, cx+5, cy+8, r+4, (17, 52, 48))
    for k in range(r, 0, -1):
        t = 1 - k/r
        shade = tuple(min(255, int(c*(0.62+0.46*t))) for c in base)
        dot(draw, cx-0.16*(r-k), cy-0.16*(r-k), k, shade, None)
    dot(draw, cx-r*0.28, cy-r*0.32, max(3, r*0.10), (238, 247, 255), None)

def panel(draw, x0, y0, x1, y1, num, title, subtitle):
    rr(draw, (x0+7,y0+12,x1+7,y1+12), 28, (1, 11, 23))
    rr(draw, (x0,y0,x1,y1), 28, PANEL, CYAN, 3)
    rr(draw, (x0+6,y0+6,x1-6,y0+83), 22, (9, 69, 103))
    dot(draw, x0+58, y0+48, 37, ORANGE, (255, 177, 82), 3)
    tx(draw, x0+58, y0+49, str(num), 45, WHITE, True, "mm")
    tx(draw, x0+113, y0+27, title, 39, WHITE, True)
    tx(draw, x0+34, y0+99, subtitle, 22, MUTED)

def card(draw, area, title, rows, accent=CYAN):
    rr(draw, area, 18, (4, 26, 47), accent, 2)
    x0,y0,x1,y1 = area
    tx(draw, x0+20, y0+16, title, 26, WHITE, True)
    line(draw, [(x0+20,y0+51),(x1-20,y0+51)], accent, 2)
    for i, (label, value, color) in enumerate(rows):
        y = y0+69+i*41
        tx(draw, x0+20,y, label, 22, MUTED)
        tx(draw, x1-19,y, value, 23, color, True, "rt")

canvas = Image.new("RGB", (W*S,H*S), NAVY)
pix = canvas.load()
for yy in range(H*S):
    a = yy/(H*S)
    color = (int(4+3*a), int(20+14*a), int(37+18*a))
    ImageDraw.Draw(canvas).line([(0,yy),(W*S,yy)],fill=color)
d = ImageDraw.Draw(canvas)

# Header like the Blender course, with strong title and color cues.
rr(d, (42,23,2148,150), 22, (3, 26, 44))
line(d, [(64,149),(2134,149)], CYAN, 3)
rr(d, (68,47,190,126), 19, (10, 78, 111), CYAN, 2)
tx(d,129,84,"XYZ",34,WHITE,True,"mm")
tx(d,215,34,"Как прочитать точку (X, Y, Z)",57,WHITE,True)
tx(d,216,103,"RealityKit · урок 22 · все координаты мира — в метрах",25,MUTED)
rr(d,(1696,59,2118,114),20,(23,66,79),CYAN,2)
tx(d,1907,88,"СМОТРИМ → СЧИТАЕМ → ДВИГАЕМ",22,WHITE,True,"mm")

panel(d,42,174,1080,788,1,"Узнай место на острове","Объёмный вид: камера смотрит со стороны +Z")
panel(d,1110,174,2158,788,2,"X и Z — вид сверху","Ноль O в центре верхней поверхности острова")
panel(d,42,810,1080,1401,3,"Y — вид сбоку","Высота отсчитывается от поверхности острова")
panel(d,1110,810,2158,1401,4,"Складываем точки","Здесь родитель не повёрнут и не масштабирован")

# Panel 1: the existing 3D scene rendering is an explanatory illustration.
preview = Image.open(SCENE).convert("RGB")
pw,ph=preview.size
crop=preview.crop((0,int(ph*.205),pw,int(ph*.865)))
crop=crop.resize((950*S,410*S),Image.Resampling.LANCZOS)
mask=Image.new("L",crop.size,0)
ImageDraw.Draw(mask).rounded_rectangle((0,0,crop.width-1,crop.height-1),radius=17*S,fill=255)
canvas.paste(crop,xy(86,310),mask)
d=ImageDraw.Draw(canvas)
rr(d,(86,310,1036,720),17,None,CYAN,2)
# Label two visible depth layers without pretending to mark a hidden origin.
rr(d,(114,335,390,392),14,(3,28,46),ZCOL,2)
tx(d,252,364,"Сундук: Z = −0.85",23,WHITE,True,"mm")
arrow(d,(373,390),(560,390),ZCOL,4,13)
rr(d,(640,641,1005,699),14,(3,28,46),CYAN,2)
tx(d,822,670,"Маяки: Z = +0.9",23,WHITE,True,"mm")
arrow(d,(741,641),(565,511),CYAN,4,13)
rr(d,(92,728,1029,766),12,(11,65,84))
tx(d,560,747,"Камера впереди (+Z); это иллюстрация, не кадр из Xcode",19,WHITE,False,"mm")

# Panel 2: orthographic plan. This is the exact instructional frame.
rr(d,(1156,303,1815,723),20,(25,91,78),CYAN,2)
for xx in [1286,1441,1596,1751]:
    line(d,[(xx,311),(xx,716)],(66,130,106),1)
for yy in [348,453,558,663]:
    line(d,[(1164,yy),(1806,yy)],(66,130,106),1)
# Island top: 4 x 3.8 m. Drawing maps +Z down, toward viewer.
rr(d,(1218,346,1750,663),16,(92,174,79),(178,229,107),4)
O=(1484,504)
# Axes and negatives
arrow(d,O,(1698,504),XCOL,7,18)
arrow(d,O,(1484,636),ZCOL,7,18)
line(d,[(1484,504),(1254,504)],(218,128,134),4)
line(d,[(1484,504),(1484,377)],(235,224,164),4)
dot(d,*O,14,WHITE,(3,38,57),3)
tx(d,1500,477,"O",24,(9,45,57),True)
tx(d,1689,473,"+X",25,WHITE,True)
tx(d,1250,476,"−X",23,WHITE,True)
tx(d,1527,578,"+Z",24,(23,49,61),True)
tx(d,1590,365,"−Z",24,(27,54,60),True)
# Chest at Z negative and the 3 beacons at +Z
rr(d,(1419,410,1549,458),8,(133,75,43),(250,204,82),4)
rr(d,(1414,402,1554,423),7,(249,195,66))
tx(d,1484,395,"сундук",19,(17,55,50),True,"mb")
for cx,color in [(1317,(53,116,237)),(1484,(37,190,96)),(1651,(234,69,76))]:
    sphere(d,cx,581,26,color)
tx(d,1317,623,"−1.25",21,(17,48,53),True,"mm")
tx(d,1484,623,"0",21,(17,48,53),True,"mm")
tx(d,1651,623,"+1.25",21,(17,48,53),True,"mm")
rr(d,(1197,677,1772,714),10,(8,53,70))
tx(d,1484,695,"Камера ниже карты: Z = +7.5  ↑ смотрит к O",20,WHITE,True,"mm")
card(d,(1831,322,2116,625),"Читай (X, Y, Z)",[
    ("левый","−1.25, 0, +0.9",WHITE),
    ("центр","0, 0, +0.9",WHITE),
    ("правый","+1.25, 0, +0.9",WHITE),
    ("сундук","0, 0, −0.85",WHITE),
],CYAN)
rr(d,(1831,642,2116,722),13,(66,50,21),ZCOL,2)
tx(d,1974,655,"Z: + к камере",23,ZCOL,True,"mt")
tx(d,1974,686,"− в глубину",23,WHITE,False,"mt")

# Panel 3: side profile and explicit Y values.
rr(d,(88,934,727,1328),18,(9,40,59),CYAN,2)
# island side with thickness; surface y=1203, center y=1228
rr(d,(149,1203,657,1260),8,(55,136,51),(166,220,91),3)
line(d,[(132,1203),(672,1203)],(181,241,129),4)
# Post and ball centered at local y +0.72
rr(d,(384,1097,435,1203),5,(73,80,89),(187,201,213),3)
sphere(d,409,1066,44,(52,118,233))
# Y axis from surface
arrow(d,(225,1203),(225,989),YCOL,7,17)
line(d,[(225,1203),(225,1250)],(117,168,208),4)
tx(d,246,991,"+Y вверх",23,WHITE,True)
tx(d,242,1232,"−Y вниз",23,WHITE,True)
dot(d,225,1203,11,WHITE,(5,47,65),3)
tx(d,244,1175,"Y = 0",22,WHITE,True)
# Dimension line from surface to ball center, with dashed guides
line(d,[(409,1066),(579,1066)],YCOL,2)
line(d,[(409,1203),(579,1203)],YCOL,2)
arrow(d,(569,1190),(569,1080),YCOL,3,11)
tx(d,587,1128,"0.72 м",23,WHITE,True)
rr(d,(744,946,1037,1282),17,(4,26,47),YCOL,2)
tx(d,766,968,"ТРИ ВЫСОТЫ",27,WHITE,True)
line(d,[(766,1011),(1015,1011)],YCOL,2)
tx(d,767,1020,"Поверхность",20,MUTED)
tx(d,767,1046,"Y = 0",23,WHITE,True)
tx(d,767,1086,"Центр острова",20,MUTED)
tx(d,767,1112,"Y = −0.15",23,WHITE,True)
tx(d,767,1152,"Центр шара",20,MUTED)
tx(d,767,1178,"Y = +0.72",23,WHITE,True)
rr(d,(765,1207,1017,1260),10,(20,75,100))
tx(d,891,1234,"Измени Y → выше/ниже",19,WHITE,True,"mm")
tx(d,96,1355,"Если маяк поднять на +0.30 м, шар окажется на Y = 1.02 м.",24,WHITE,True)

# Panel 4: vector addition, using distinct color coding for three components.
rr(d,(1154,947,2115,1018),15,(12,60,78),CYAN,2)
tx(d,1635,982,"Сначала найди родителя, потом прибавь точку внутри него",24,WHITE,True,"mm")
for cy,num,label,value,col in [
    (1077,"1","Маяк в мире","(−1.25, 0, +0.9)",CYAN),
    (1150,"2","Шар внутри маяка","(0, +0.72, 0)",ZCOL),
    (1237,"3","Шар в мире","(−1.25, +0.72, +0.9)",ORANGE),
]:
    rr(d,(1176,cy-27,2089,cy+35),12,(4,30,51),col,2)
    dot(d,1215,cy+3,23,ORANGE if num=="3" else (15,91,112))
    tx(d,1215,cy+3,num,27,WHITE,True,"mm")
    tx(d,1260,cy+3,label,27,WHITE,True,"lm")
    tx(d,2061,cy+3,value,30,col,True,"rm")
tx(d,1640,1321,"X: −1.25 + 0 = −1.25      Y: 0 + 0.72 = 0.72      Z: 0.9 + 0 = 0.9",22,MUTED,True,"mm")
rr(d,(1176,1350,2090,1385),9,(21,60,71))
tx(d,1633,1367,"Сдвинь родителя по X с −1.25 до −0.5 → шар тоже поедет вправо",19,WHITE,True,"mm")

tx(d,1100,1450,"Учебная схема по коду игры · художественный вид сцены в панели 1 не является скриншотом Xcode",21,MUTED,False,"mm")

canvas = canvas.resize((W,H),Image.Resampling.LANCZOS)
canvas.save(OUT,optimize=True)
print(OUT)

# A second card makes UIKit's automatic calls clear before the first Swift code.
LIFE_OUT = ROOT / "lifecycle-loadview-viewdidload.png"
LW, LH = 2200, 750
life = Image.new("RGB", (LW*S, LH*S), NAVY)
ld = ImageDraw.Draw(life)
for yy in range(LH*S):
    a = yy/(LH*S)
    ld.line([(0,yy),(LW*S,yy)],fill=(int(4+3*a),int(20+13*a),int(37+18*a)))
rr(ld,(44,25,2155,137),23,(3,26,44))
line(ld,[(63,136),(2139,136)],CYAN,3)
tx(ld,82,42,"От запуска до 3D-острова",54,WHITE,True)
tx(ld,84,101,"UIKit вызывает готовые методы сам; setup... — наши инструкции",25,MUTED)

steps = [
    (48,"1","Старт приложения","@main → ContentView","SwiftUI показывает экран игры","КТО: шаблон Xcode",CYAN),
    (590,"2","loadView()","СОЗДАЙ ЭКРАН","Появляется пустой ARView","КТО: UIKit сам",YCOL),
    (1132,"3","viewDidLoad()","ДОБАВЬ МИР","Экран уже есть; ставим world","КТО: UIKit сам",ZCOL),
    (1674,"4","setup...()","ПОСТАВЬ ПРЕДМЕТЫ","Камера, остров, маяки, сундук","КТО: мы вызываем",ORANGE),
]
for x,num,title,tag,desc,who,col in steps:
    rr(ld,(x+6,172,x+495,621),25,(1,10,22))
    rr(ld,(x,164,x+489,613),25,PANEL,CYAN,3)
    rr(ld,(x+6,170,x+483,252),20,(9,69,103))
    dot(ld,x+53,211,34,ORANGE,(255,177,82),3)
    tx(ld,x+53,212,num,41,WHITE,True,"mm")
    tx(ld,x+106,189,title,33,WHITE,True)
    rr(ld,(x+25,280,x+464,355),12,(3,26,47),col,2)
    tx(ld,x+244,317,tag,26,col,True,"mm")
    if num=="1":
        rr(ld,(x+164,390,x+324,475),14,(12,62,99),CYAN,3)
        tx(ld,x+244,432,"APP",39,WHITE,True,"mm")
    elif num=="2":
        rr(ld,(x+166,375,x+322,487),16,(11,58,98),YCOL,4)
        rr(ld,(x+178,389,x+310,471),9,(123,199,244))
        tx(ld,x+244,432,"пусто",24,(15,51,74),True,"mm")
    elif num=="3":
        rr(ld,(x+164,377,x+324,487),16,(11,58,98),ZCOL,3)
        line(ld,[(x+206,446),(x+282,446)],XCOL,3)
        line(ld,[(x+244,473),(x+244,415)],YCOL,3)
        dot(ld,x+244,446,9,WHITE,(3,32,49),2)
        tx(ld,x+244,397,"world",24,WHITE,True,"mm")
    else:
        rr(ld,(x+115,439,x+375,475),6,(73,166,68))
        for bx,c in [(x+173,(53,116,237)),(x+245,(37,190,96)),(x+317,(234,69,76))]:
            rr(ld,(bx-11,409,bx+11,439),3,(90,94,100))
            sphere(ld,bx,402,19,c)
    tx(ld,x+244,516,desc,23,WHITE,False,"mm")
    rr(ld,(x+49,550,x+440,590),11,(14,63,79))
    tx(ld,x+244,570,who,21,col,True,"mm")

for x in [557,1099,1641]:
    arrow(ld,(x,387),(x+25,387),CYAN,5,11)
rr(ld,(53,641,2148,706),17,(3,33,53),CYAN,2)
tx(ld,1100,674,"loadView() = делаем экран     →     viewDidLoad() = начинаем сцену     →     setup...() = ставим предметы",28,WHITE,True,"mm")
life.resize((LW,LH),Image.Resampling.LANCZOS).save(LIFE_OUT,optimize=True)
print(LIFE_OUT)
