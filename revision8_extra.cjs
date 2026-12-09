const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const root='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1208-852-0_26.1208.852.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/';
const {chromium}=require(root+'playwright');
(async()=>{const{marked}=await import(pathToFileURL(root+'marked/lib/marked.esm.js').href),L=path.resolve('computer literacy/модуль-03-вектор-figma-illustrator/урок-08-illustrator-кавайные-персонажи'),Q='C:/Users/filip/.codex/visualizations/2026/11/19/01a1f248-a63c-7f82-b7d0-0c870c3078c1/lesson8-revision';
const b=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true}),p=await b.newPage({viewport:{width:1600,height:1510}}),cards=[];
for(const name of ['глаза-пошагово.svg','рот-язык-пошагово.svg','ножки-пошагово.svg','соединение-фигур-пошагово.svg','сердечко-без-пера.svg']){
 await p.goto(pathToFileURL(L+'/изображения/'+name).href);
 const errors=await p.evaluate(()=>[...document.querySelectorAll('g')].filter(g=>g.querySelector(':scope > rect[width="490"][height="625"]')).flatMap(g=>{const r=g.querySelector('rect').getBoundingClientRect();return [...g.querySelectorAll('text')].filter(t=>{const a=t.getBoundingClientRect();return a.left<r.left+10||a.right>r.right-10||a.bottom>r.bottom-10||a.top<r.top+8}).map(t=>t.textContent)}));
 cards.push({name,errors});await p.screenshot({path:Q+'/'+name+'.png'});
}
await p.goto(pathToFileURL(L+'/трафареты/трафарет-сердечко.svg').href);await p.screenshot({path:Q+'/heart-stencil.png'});
await p.setViewportSize({width:1280,height:1000});const markdown=[];
for(const name of ['theory.md','практика.md','параметры-элементов.md','преподавателю.md']){
const html='<!doctype html><meta charset="utf-8"><base href="'+pathToFileURL(L+'/').href+'"><style>body{background:#f4f5f8;color:#243444;font:19px/1.65 Segoe UI}main{max-width:1000px;margin:auto;padding:32px;background:white}img{display:block;max-width:100%;margin:25px auto}h2{margin-top:42px}li{margin:8px 0}hr{border:0;border-top:2px solid #d5dce3;margin:32px 0}blockquote{padding:10px 20px;background:#edf6fa}table{display:block;overflow:auto}td,th{padding:8px;border:1px solid #ccc}</style><main>'+marked.parse(fs.readFileSync(L+'/'+name,'utf8'))+'</main>';
const f=Q+'/'+name+'.html';fs.writeFileSync(f,html);await p.goto(pathToFileURL(f).href);await p.locator('img').evaluateAll(a=>Promise.all(a.map(i=>i.decode())));
markdown.push({name,overflow:await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),broken:await p.locator('img').evaluateAll(a=>a.filter(i=>!i.complete||!i.naturalWidth).length)});
if(name==='theory.md'){for(const label of ['11.0.1.','11.0.3.','7.6.']){const el=p.locator('h3,h4').filter({hasText:label}).first();await el.evaluate(e=>e.scrollIntoView());await p.screenshot({path:Q+'/text-'+label+'.png'})}}
}
await b.close();fs.writeFileSync(Q+'/extra-qa.json',JSON.stringify({cards,markdown},null,2));console.log(JSON.stringify({cards,markdown}));})();
