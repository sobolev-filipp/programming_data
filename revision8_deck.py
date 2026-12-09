from pathlib import Path
src=Path('C:/Users/filip/.codex/visualizations/2026/11/19/01a1f248-a63c-7f82-b7d0-0c870c3078c1/lesson8-review/authoring/lesson8_kawaii_deck.py').read_text(encoding='utf-8')
anchor="slide('Моти с пончиком'"
fn='''def poster_row(n,title,captions,row=0,sub=''):
 slide(title,sub,'<div class="media strip">'+img(n,(25,145+row*655,1550,380))+'</div><div class="trip">'+ps(captions)+'</div>')
'''
src=src.replace(anchor,fn+anchor,1)
lines=[]
for line in src.splitlines():
 if line.startswith("split('глаза-и-рот.svg'"):
  lines.append("poster_row('глаза-пошагово.svg','Глаз: эллипсы и первое вычитание',['Наружный26×34, X238 Y234.','Резак18×26, X242 Y238, выше.','Minus Front: настоящее пустое место.'],0,'Сначала выполняем один глаз целиком')")
  lines.append("poster_row('глаза-пошагово.svg','Глаз: обрезка низа и готовая копия',['Rectangle50×30, X230 Y251.','Второй Minus Front оставляет арку.','Правый глаз — копия, X336 Y234.'],1,'Контур / Stroke None · размеры арки не меняем')")
 elif line.startswith("slide('Язычок должен"):
  lines.append("poster_row('рот-язык-пошагово.svg','Рот: вычитаем верхнюю половину',['Ellipse40×40, X280 Y252.','Резак48×24, X276 Y248.','Тёмный полукруг сохраняем ниже.'],0,'Выбор: круг и прямоугольник, без лица')")
  lines.append("poster_row('рот-язык-пошагово.svg','Язычок: Intersect на копии рта',['Copy → Paste in Front только рта.','Ellipse36×20, X282 Y280.','Intersect копии и эллипса; Розовый.'],1,'Рот-основа не входит в эту операцию')")
 elif line.startswith("diagram('shape-builder-сравнение.svg'"):
  lines.append("poster_row('соединение-фигур-пошагово.svg','Соединение: пересечение, резерв, Unite',['Фигуры должны перекрываться.','Сохраняем исходники в лаборатории.','Unite создаёт один внешний контур.'],0)")
  lines.append("poster_row('соединение-фигур-пошагово.svg','Group и Shape Builder решают разные задачи',['Ctrl+G не убирает внутренние швы.','Shift+M: короткий жест без Alt.','Сравниваем с Unite на копии.'],1)")
 elif line.startswith("slide('Дополнительное продолжение: йети'"):continue
 else:lines.append(line)
 if line.startswith("diagram('тело-и-ножки.svg'"):
  lines.append("poster_row('ножки-пошагово.svg','Ножки: точные размеры и положение',['Левая60×100, X205 Y400.','Правая60×100, X335 Y400.','Ножки заходят в нижнюю часть тела.'],0)")
  lines.append("poster_row('ножки-пошагово.svg','Ножки: выбор, Unite и проверка стыков',['V: тело и обе ножки, без фона.','Unite; Светлый / Контур5.','Нет овальных швов, W260 H400.'],1)")
 if line.startswith("split('пончик-составной-контур.svg','Глазурь"):
  lines.append("diagram('../../урок-06-illustrator-робот-выделение/изображения/пончик-форма-и-заливки.svg','Пончик из орбитальной закусочной',['Вырез отдельно в тесте и глазури.','Тесто Radial, глазурь Linear.','Проверь прозрачность цветной подложкой.'],'На схеме180/64; у Моти132/44. Полные параметры — в памятке пончика.')")
 if line.startswith("slide('Сердечко: начнём"):
  # Put construction before the separate raster experiment, as in part11.0 of theory.
  lines.pop()
  lines.append("poster_row('сердечко-без-пера.svg','Сердечко без Pen: круги и ромб',['Два круга56.6×56.6 в файле160×160.','Polygon4; вершины задаём инструментом A.','Круги и ромб перекрываются.'],0,'Можно открыть трафарет из практики и рисовать на верхнем слое')")
  lines.append("poster_row('сердечко-без-пера.svg','Unite превращает три фигуры в сердце',['Выбор: два круга и ромб, без шаблона.','Unite; остаётся один внешний контур.','Для нашивки W20, X290 Y313.'],1,'Pen изучим в10–11. Здесь используем Ellipse, Polygon, Direct Selection.')")
  lines.append(line)
src='\n'.join(lines)+'\n'
src=src.replace('Растровое сердечко для трассировки','Растровое сердечко для отдельного опыта трассировки').replace('Не заменяй файл картинкой из презентации.','Для нашивки выбираем один результат: из фигур или после Trace.')
Path('revision8_deck_build.py').write_text(src,encoding='utf-8')
exec(compile(src,'revision8_deck_build.py','exec'))
