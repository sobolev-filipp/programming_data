"""Two exact-number teaching diagrams for lesson 22. Run: python build_coordinate_practice.py."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

ROOT = Path(__file__).resolve().parent
W, H, S = 2000, 1150, 2
BG = (5, 23, 40)
PANEL = (9, 43, 66)
WHITE = (247, 252, 255)
MUTED = (177, 208, 222)
CYAN = (29, 220, 239)
ORANGE = (255, 142, 51)
BLUE = (99, 185, 255)
GREEN = (111, 209, 113)
YELLOW = (255, 217, 101)


def f(size, bold=False):
    name = "arialbd.ttf" if bold else "arial.ttf"
    path = Path("C:/Windows/Fonts") / name
    if not path.exists():
        path = Path("/usr/share/fonts/truetype/dejavu") / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(str(path), size * S)


def pt(x, y):
    return (round(x*S), round(y*S))


def rect(x0, y0, x1, y1):
    return (*pt(x0, y0), *pt(x1, y1))


def text(d, x, y, value, size=28, color=WHITE, bold=False, anchor="lt"):
    d.text(pt(x, y), value, font=f(size, bold), fill=color, anchor=anchor)


def rounded(d, coords, fill, outline=CYAN, radius=22, width=2):
    d.rounded_rectangle(rect(*coords), radius=radius*S, fill=fill,
                        outline=outline, width=width*S)


def line(d, coords, color, width=4):
    d.line([pt(*p) for p in coords], fill=color, width=width*S)


def arrow(d, a, b, color, width=6, head=18):
    line(d, [a, b], color, width)
    ang = math.atan2(b[1]-a[1], b[0]-a[0])
    d.polygon([pt(*b), pt(b[0]-head*math.cos(ang-.53), b[1]-head*math.sin(ang-.53)),
               pt(b[0]-head*math.cos(ang+.53), b[1]-head*math.sin(ang+.53))], fill=color)


def dot(d, x, y, radius=10, color=WHITE):
    d.ellipse(rect(x-radius, y-radius, x+radius, y+radius), fill=color,
              outline=BG, width=2*S)


def canvas(title, sub):
    im = Image.new("RGB", (W*S, H*S), BG)
    d = ImageDraw.Draw(im)
    for y in range(H*S):
        t = y/(H*S)
        d.line([(0,y),(W*S,y)], fill=(5, round(23+8*t), round(40+11*t)))
    rounded(d, (42, 26, W-42, 143), (5, 31, 51), radius=22)
    text(d, 77, 42, title, 53, WHITE, True)
    text(d, 78, 105, sub, 25, MUTED)
    return im, d


def panel(d, x0, y0, x1, y1, num, title, subtitle):
    rounded(d, (x0+8,y0+10,x1+8,y1+10), (1,12,24), outline=(1,12,24))
    rounded(d, (x0,y0,x1,y1), PANEL)
    rounded(d, (x0+5,y0+5,x1-5,y0+83), (11,72,100), outline=(11,72,100), radius=18)
    rounded(d, (x0+22,y0+17,x0+81,y0+70), ORANGE, outline=(255,190,103), radius=13)
    text(d, x0+51,y0+45,str(num),34,WHITE,True,"mm")
    text(d, x0+102,y0+24,title,36,WHITE,True)
    text(d, x0+30,y0+96,subtitle,22,MUTED)


def foot(d, statement):
    rounded(d,(49,1031,1950,1117),(7,49,67),outline=ORANGE,radius=17)
    text(d,1000,1074,statement,27,WHITE,True,"mm")


# 1: the island's size and its centre are different inputs.
im,d = canvas("Размер и положение острова", "Урок 22 · вид сбоку по Y · числа совпадают с setupIsland()")
panel(d,42,170,966,1005,1,"Сначала размер", "size: SIMD3<Float>(4, 0.3, 3.8)")
panel(d,994,170,1958,1005,2,"Затем положение центра", "position: SIMD3<Float>(0, -0.15, 0)")

# Left: place a 0.3m tall block on centre Y=0 to expose its upper half.
line(d,[(125,615),(857,615)],CYAN,5)
text(d,137,767,"Горизонтальная линия: Y=0",25,WHITE,True)
rounded(d,(340,504,706,726),(93,170,81),outline=GREEN,radius=12,width=3)
d.polygon([pt(340,504),pt(374,465),pt(739,465),pt(706,504)],fill=(143,220,112))
d.polygon([pt(706,504),pt(739,465),pt(739,688),pt(706,726)],fill=(48,119,67))
dot(d,523,615,12,ORANGE)
arrow(d,(262,615),(262,394),BLUE)
text(d,280,395,"+Y",26,BLUE,True)
text(d,280,725,"-Y",26,BLUE,True)
line(d,[(747,504),(810,504)],YELLOW,3)
line(d,[(747,726),(810,726)],YELLOW,3)
arrow(d,(800,710),(800,519),YELLOW,4)
text(d,792,603,"0.3 м",25,YELLOW,True,"rm")
rounded(d,(125,801,866,952),(6,31,51),outline=YELLOW,radius=14)
text(d,155,827,"Если центр Y=0, блок пересекает Y=0.",26,WHITE,True)
text(d,155,879,"Его верх: 0 + 0.15 = +0.15 м",25,YELLOW,True)
text(d,155,920,"Низ: 0 - 0.15 = -0.15 м",23,MUTED)

# Right: shift entire block down half its height.
line(d,[(1077,544),(1841,544)],CYAN,5)
text(d,1093,346,"Линия Y=0: будущая поверхность",26,WHITE,True)
rounded(d,(1306,544,1697,780),(93,170,81),outline=GREEN,radius=12,width=3)
d.polygon([pt(1306,544),pt(1340,509),pt(1731,509),pt(1697,544)],fill=(143,220,112))
d.polygon([pt(1697,544),pt(1731,509),pt(1731,744),pt(1697,780)],fill=(48,119,67))
dot(d,1501,662,12,ORANGE)
arrow(d,(1216,662),(1216,404),BLUE)
text(d,1231,402,"+Y",26,BLUE,True)
text(d,1231,791,"-Y",26,BLUE,True)
line(d,[(1737,544),(1805,544)],YELLOW,3)
line(d,[(1737,662),(1805,662)],ORANGE,3)
line(d,[(1737,780),(1805,780)],YELLOW,3)
text(d,1760,538,"верх  0",23,GREEN,True)
text(d,1760,656,"центр  -0.15",23,ORANGE,True)
text(d,1760,775,"низ  -0.30",23,YELLOW,True)
rounded(d,(1080,818,1866,957),(6,31,51),outline=GREEN,radius=14)
text(d,1110,845,"Половина толщины: 0.3 / 2 = 0.15 м",27,WHITE,True)
text(d,1110,900,"Верх: -0.15 + 0.15 = 0 м",29,GREEN,True)
foot(d,"size = величина блока   ·   position = место его центра   ·   отрицательный Y здесь допустим")
im.resize((W,H),Image.Resampling.LANCZOS).save(ROOT/"island-size-position.png",optimize=True)


# 2: explain the camera as two points in the Y/Z side view.
im,d = canvas("Камера: откуда смотрим и куда смотрим", "Урок 22 · вид сбоку по Y и Z · X=0 у камеры и у цели")
panel(d,42,170,968,1005,1,"Поставь камеру", "from: SIMD3<Float>(0, 4.2, 7.5)")
panel(d,994,170,1958,1005,2,"Направь её к острову", "at: SIMD3<Float>(0, 0.2, 0)")

# Both panels are side-view, +Z right, +Y up, camera on positive Z.
for ox, highlight in [(42,False),(994,True)]:
    x0=ox+102
    base=750
    island_x=x0+139
    camera_x=x0+665
    line(d,[(x0,base),(x0+730,base)],CYAN,4)
    arrow(d,(x0+220,base),(x0+220,390),BLUE,5)
    arrow(d,(x0+220,base),(x0+745,base),YELLOW,5)
    text(d,x0+237,405,"+Y",25,BLUE,True)
    text(d,x0+698,759,"+Z",25,YELLOW,True)
    text(d,x0+59,778,"-Z: за островом",23,MUTED)
    rounded(d,(island_x,base-12,island_x+155,base+35),(103,173,83),outline=GREEN,radius=9)
    d.polygon([pt(island_x,base-12),pt(island_x+22,base-38),pt(island_x+176,base-38),pt(island_x+155,base-12)],fill=(161,220,104))
    text(d,island_x+77,base+57,"O=(0,0,0)",24,WHITE,True,"mt")
    cy=431
    dot(d,camera_x,cy,30,ORANGE)
    d.polygon([pt(camera_x-12,cy-33),pt(camera_x-52,cy-49),pt(camera_x-50,cy-12)],fill=ORANGE)
    text(d,camera_x,cy-87,"КАМЕРА",28,ORANGE,True,"mm")
    text(d,camera_x+48,cy+3,"(0, 4.2, +7.5)",24,WHITE,True,"lm")
    line(d,[(camera_x,cy+40),(camera_x,base-8)],BLUE,2)
    text(d,camera_x-10,584,"высота 4.2 м",23,BLUE,True,"rm")
    if highlight:
        aim=(island_x+78,base-18)
        arrow(d,(camera_x-50,cy-22),aim,ORANGE,7,23)
        dot(d,*aim,12,YELLOW)
        text(d,island_x+81,base-109,"at=(0, 0.2, 0)",25,YELLOW,True)
        text(d,x0+318,520,"линия взгляда",26,ORANGE,True)
    else:
        text(d,x0+20,860,"from = место камеры, не предмета",25,WHITE,True)
        text(d,x0+20,909,"Камера впереди (+Z) и сверху (+Y).",24,MUTED)
text(d,1102,857,"at = точка, на которую она смотрит",25,WHITE,True)
text(d,1102,907,"relativeTo: nil → обе точки в мировых координатах",23,MUTED)
foot(d,"Меняй по одному числу: from Y — высота камеры; from Z — расстояние; at Y — высота цели")
im.resize((W,H),Image.Resampling.LANCZOS).save(ROOT/"camera-from-at.png",optimize=True)
print("Wrote island-size-position.png and camera-from-at.png")
