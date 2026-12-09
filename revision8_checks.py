from pathlib import Path
import re, json, hashlib, urllib.parse, xml.etree.ElementTree as ET
Q=Path('C:/Users/filip/.codex/visualizations/2026/11/19/01a1f248-a63c-7f82-b7d0-0c870c3078c1')
C=Path('computer literacy'); M=C/'модуль-03-вектор-figma-illustrator'; L=M/'урок-08-illustrator-кавайные-персонажи'
s=(Q/'lesson8-review/authoring/lesson8_qa.cjs').read_text(encoding='utf-8').replace("/lesson8-review'","/lesson8-revision'")
Path('revision8_qa.cjs').write_text(s,encoding='utf-8')
files=list(L.rglob('*.md'))+[M/n for n in ['README.md','ПЛАН-ILLUSTRATOR.md','КАРТА-ИНСТРУМЕНТОВ.md','ПРАВИЛА-УРОКОВ.md','ДОП-ЗАДАНИЯ-illustrator.md']]+[C/n for n in ['ПЛАН-КУРСА.md','ПЛАН-младшие-5-7.md','ПЛАН-старшие-9-11.md']]
missing=[]
for p in files:
 for url in re.findall(r'\]\((<[^>]+>|[^)]+)\)',p.read_text(encoding='utf-8')):
  url=urllib.parse.unquote(url.strip('<>').split('#')[0])
  if url and not re.match(r'^[a-zA-Z]+:',url) and not (p.parent/url).exists():missing.append([str(p),url])
svgs=list(L.rglob('*.svg'))
for p in svgs:ET.parse(p)
content='\n'.join(p.read_text(encoding='utf-8') for p in L.rglob('*.md') if p.name!='изображения.md')
unused=[p.name for p in (L/'изображения').iterdir() if p.name not in content]
catalog=(M/'ДОП-ЗАДАНИЯ-illustrator.md').read_text(encoding='utf-8')
docx=list((M/'доп-практика-illustrator').rglob('*.docx'))
absent=[str(p) for p in docx if urllib.parse.quote(p.relative_to(M).as_posix(),safe='/') not in catalog and p.relative_to(M).as_posix() not in catalog]
data={'markdownCount':len(files),'svgCount':len(svgs),'missing':missing,'unusedImages':unused,'docxCount':len(docx),'uncataloguedDocx':absent,'yetiSHA256':hashlib.sha256((M/'доп-практика-illustrator/Кавайный йети/Кавайный йети.docx').read_bytes()).hexdigest()}
(Q/'lesson8-revision/static-qa.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(data,ensure_ascii=False))
