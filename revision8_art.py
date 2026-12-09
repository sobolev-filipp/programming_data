from pathlib import Path
import html,math,xml.etree.ElementTree as E
L=Path('computer literacy/модуль-03-вектор-figma-illustrator/урок-08-illustrator-кавайные-персонажи');I=L/'изображения';T=L/'трафареты';T.mkdir(exist_ok=True)
source=Path('C:/Users/filip/.codex/visualizations/2026/11/19/01a1f248-a63c-7f82-b7d0-0c870c3078c1/lesson8-review/authoring/lesson8_kawaii_art.py').read_text(encoding='utf-8');ns={};exec(source[:source.index("save('результат-моти.svg'")],ns)
INK=ns['INK'];MINT=ns['MINT'];PINK=ns['PINK'];W=ns['CREAM'];rect=ns['rect'];ell=ns['ell'];path=ns['path'];ellipse=ns['ellipse'];boolean=ns['boolean'];bd=ns['bd'];uni=ns['uni'];pd=ns['pd'];body=ns['body'];egg=ns['egg'];text=ns['text']
def at(x,y,z,a):return f'<g transform="translate({x} {y}) scale({z})">{a}</g>'
def preview(a,view='150 80 300 440'):return '<svg x="70" y="72" width="350" height="280" viewBox="'+view+'">'+a+'</svg>'
def poster(name,title,sub,steps):
 s=rect(0,0,1600,1510,'#172230')+text(42,58,title,38,bold=True)+text(42,104,sub,24,'#c4d2de')
 for j,(label,art,lines)in enumerate(steps):
  x=35+(j%3)*520;y=145+(j//3)*655
  a=rect(0,0,490,625,'#2c3b4c',0,14)+text(22,42,f'{j+1:02d} · {label}',26,bold=True)+art
  for k,line in enumerate(lines):a+=text(22,405+36*k,line,23)
  s+=at(x,y,1,a)
 s+=text(42,1488,'Все размеры в pt. Цветные резаки временные. Перед операцией проверяем выбор и порядок.',21,'#c4d2de')
 (I/name).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1510" viewBox="0 0 1600 1510">'+s+'</svg>',encoding='utf-8')
# Eye: two real differences, each stage shown in full.
outer=ellipse(0,0,26,34);inner=ellipse(4,4,18,26);ring=boolean(outer,inner,'difference');cut=[(-8,17),(42,17),(42,47),(-8,47)]
arc=ns['eyeShape'];arcLocal=[[(x-238,y-234)for x,y in p]for p in arc]
bg=rect(55,100,380,245,MINT,0,12)
poster('глаза-пошагово.svg','Глаза-арки: от двух эллипсов до улыбки','Полная инструкция для части 6.2. Один глаз завершаем, затем создаём второй.',[
 ('Наружный эллипс',bg+at(180,130,5,ell(0,0,26,34,INK)),['Ellipse (L): 26×34','X238 Y234','Fill Контур · Stroke None']),
 ('Внутренний резак',bg+at(180,130,5,ell(0,0,26,34,INK)+ell(4,4,18,26,PINK)),['Ellipse (L): 18×26','X242 Y238 · Розовый / None','Резак выше наружного эллипса']),
 ('Первое вычитание',bg+at(180,130,5,bd(ring,INK)),['V: выбраны только два эллипса','Pathfinder → Minus Front','В центре пустое место, не Мята']),
 ('Убрать нижнюю половину',bg+at(180,110,5,bd(ring,INK)+rect(-8,17,50,30,PINK)),['Rectangle (M): 50×30','X230 Y251 · Розовый / None','Прямоугольник выше кольца']),
 ('Готовая арка',bg+at(180,160,5,bd(arcLocal,INK)),['V: кольцо + прямоугольник','Снова Minus Front','Fill Контур · Stroke None']),
 ('Второй глаз — копия',bg+at(65,150,3,bd(arcLocal,INK))+at(320,150,3,bd(arcLocal,INK))+path('M80 240H420','none',1).replace(INK,'#ffe17c'),['Copy → Paste готовой арки','Правый глаз: X336 Y234','Размер не менять · Y одинаковый'])])
# Mouth and tongue: preserve the dark original before intersection.
mouter=ellipse(0,0,40,40);mcut=[(-4,-4),(44,-4),(44,20),(-4,20)];mouth=boolean(mouter,mcut,'difference');tongue=boolean(max(mouth,key=len),ellipse(2,28,36,20),'intersect');mbg=rect(45,95,400,250,MINT,0,12)
poster('рот-язык-пошагово.svg','Рот и язычок: вырез, копия и Intersect','Часть 6.3. Исходный тёмный рот сохраняем под обрезанным языком.',[
 ('Основа рта',mbg+at(145,105,5,ell(0,0,40,40,INK)),['Ellipse (L): 40×40','X280 Y252','Контур / Stroke None']),
 ('Вырезать верх',mbg+at(145,105,5,ell(0,0,40,40,INK)+rect(-4,-4,48,24,PINK)),['Rectangle (M): 48×24','X276 Y248 · Розовый / None','Резак выше круга → Minus Front']),
 ('Тёмная основа остаётся',mbg+at(145,105,5,bd(mouth,INK,2)),['Имя: Рот-основа','Fill Контур · Stroke Контур 2','Это нижний фон открытого рта']),
 ('Копия на том же месте',mbg+at(145,105,5,bd(mouth,INK,2))+at(145,105,5,bd(mouth,'none',.7).replace(INK,'#4ab6ef')),['Выбери только Рот-основу','Ctrl+C → Ctrl+F в Draw Normal','Копия: Обрезка-языка']),
 ('Розовый эллипс',mbg+at(145,105,5,bd(mouth,INK)+ell(2,28,36,20,PINK)),['Ellipse (L): 36×20 · X282 Y280','Fill Розовый · Stroke None','Выбор: эллипс + копия рта']),
 ('Только общая часть',mbg+at(145,105,5,bd(mouth,INK,2)+bd(tongue,PINK)),['Pathfinder → Intersect','Результат Розовый / None','Язык выше Рта-основы'])])
feet=ell(205,400,60,100,MINT,3)+ell(335,400,60,100,PINK,3)
poster('ножки-пошагово.svg','Ножки: точные овалы и единый силуэт','Часть 4.2. Внутренние стыки убираем только после проверки положения.',[
 ('Левая ножка',at(175,95,2.4,ell(0,0,60,100,W,2)),['Ellipse (L): 60×100','X205 Y400','Светлый / Контур 5']),
 ('Правая ножка',at(65,95,2.4,ell(0,0,60,100,W,2))+at(285,95,2.4,ell(0,0,60,100,W,2)),['Скопируй готовую ножку','Правая: X335 Y400 · 60×100','Нижний край обеих: Y500']),
 ('Завести в тело',preview(bd([egg],W,5)+feet),['Тело: X170 Y100 · W260 H340','Ножки пересекаются с телом','Не оставляй щель перед Unite']),
 ('Проверить выбор',preview(bd([egg],W,5)+feet)+text(110,375,'V: Тело + 2 ножки',24,'#77cfff',True),['Через Layers выбери 3 объекта','Фон и тень не включаем','Сохрани копии в лаборатории']),
 ('Объединить',preview(body),['Window → Pathfinder → Unite','Одна линия по внешнему краю','Светлый / Контур 5, Round Join']),
 ('Проверить стыки',preview(body,'180 375 240 140'),['Нет овальных швов внутри тела','В Layers один результат, не Group','Общая рамка: W260 H400'])])
poster('соединение-фигур-пошагово.svg','Соединение фигур: Unite, Group и Shape Builder','Часть 4. Один силуэт — два способа. Сначала сохраняем исходные фигуры.',[
 ('Объекты перекрываются',preview(bd([egg],W,5)+feet),['У обеих ножек есть пересечение','С телом нельзя только касаться','V: выбираем 3 нужных предмета']),
 ('Сохрани исходники',text(65,145,'Лаборатория',30,'#77cfff',True)+text(65,210,'Силуэт-исходники',26)+text(85,263,'Тело-основа',25)+text(85,306,'Ножка-левая',25)+text(85,349,'Ножка-правая',25),['Copy → Paste на серое поле','Группа — только для резерва','Рабочий рисунок не перемещаем']),
 ('Основной способ: Unite',preview(body),['Window → Pathfinder','Первая кнопка: Unite','Внутренние границы исчезли']),
 ('Group — другой результат',preview(bd([egg],W,5)+ell(205,400,60,100,W,5)+ell(335,400,60,100,W,5)),['Ctrl+G связывает выбор','Овальные стыки ещё существуют','Группа не заменяет объединение']),
 ('Альтернатива: Shift+M',preview(bd([egg],W,5)+feet)+path('M195 275L245 240 300 275','none',5).replace(INK,'#52bbed'),['Копии трёх фигур, без Group','Shape Builder: короткий жест','Без Alt добавляем область']),
 ('Тот же внешний силуэт',preview(body),['Сравни с результатом Unite','Alt удаляет подсвеченную область','На основной сцене один силуэт'])])
# Exact, approachable construction: two circles and a diamond; no Pen or Rotate.
a=ellipse(31.7,31.7,56.6,56.6);b=ellipse(71.7,31.7,56.6,56.6);diamond=[(80,40),(40,80),(80,120),(120,80)];heart=uni(uni(a,b),diamond);heartArt=bd([heart],PINK,0)
stencil=path(pd(heart),'none',1.2).replace(INK,'#868686')+path('M80 15V133M20 80H140','none',.3).replace(INK,'#c3d6da')
stencil+=text(8,14,'СЕРДЕЧКО · ТРАФАРЕТ',7.5,INK,True)+text(8,148,'Область 160×160 pt · обводка для ориентира',5.5,INK)
(T/'трафарет-сердечко.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">'+stencil+'</svg>',encoding='utf-8')
poster('сердечко-без-пера.svg','Сердечко без Pen: два круга и ромб','Мини-документ 160×160 pt. Все три фигуры после Unite станут одним контуром.',[
 ('Два равных круга',at(65,70,2.2,ell(31.7,31.7,56.6,56.6,PINK)+ell(71.7,31.7,56.6,56.6,MINT)),['Оба Ellipse: 56.6×56.6','Левый X31.7 Y31.7','Правый X71.7 Y31.7']),
 ('Ромб из Polygon',at(65,70,2.2,path(pd(diamond),'#ffe17c',1)),['Polygon: Sides 4, Radius 40','A: вершины 80/40, 40/80,','80/120, 120/80; Pen не нужен']),
 ('Три фигуры вместе',at(65,70,2.2,ell(31.7,31.7,56.6,56.6,PINK)+ell(71.7,31.7,56.6,56.6,MINT)+path(pd(diamond),'#ffe17c')),['Точки ромба задай по одной','Прикрой им низ между кругами','До операции Stroke None']),
 ('Выбрать только фигуры',at(65,70,2.2,ell(31.7,31.7,56.6,56.6,PINK)+ell(71.7,31.7,56.6,56.6,MINT)+path(pd(diamond),'#ffe17c'))+rect(115,120,240,240,'none',2).replace(INK,'#55bbee'),['V + Shift: 2 круга и ромб','Трафарет не входит в выбор','Window → Pathfinder → Unite']),
 ('Единый контур',at(65,70,2.2,heartArt),['Назначь итоговый Fill Розовый','Один внешний контур без стыков','Pen, Reflect и Rotate не нужны']),
 ('Нашивка на шарфике',at(65,70,2.2,heartArt.replace(PINK,W))+text(125,365,'W20 → X290 Y313',24,'#77cfff',True),['В Моти: W20, W/H связаны','Fill Светлый · Контур 1.3','Размести только одно сердечко'])])
# Register SVG namespaces and legacy-compatible references.
N='{http://www.w3.org/2000/svg}';E.register_namespace('',N[1:-1])
for p in list(I.glob('*пошагово.svg'))+[I/'сердечко-без-пера.svg',T/'трафарет-сердечко.svg']:E.parse(p)
print('Five complete step posters and heart stencil created')
