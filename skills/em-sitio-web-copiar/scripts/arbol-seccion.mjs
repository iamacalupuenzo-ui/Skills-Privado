import {chromium} from 'playwright';
// uso: node scripts/arbol-seccion.mjs <url> <ancho> <selector> [indice]  -> geometría y fuentes de una sección
if(process.argv.length<5){console.log('uso: node arbol-seccion.mjs <url> <ancho> <selector> [indice]');process.exit(2)}
const [url,w,sel,idx='0']=process.argv.slice(2);
const b=await chromium.launch({channel:'chromium'});const p=await b.newPage({viewport:{width:+w,height:900}});
await p.goto(url,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(let y=0;y<12000;y+=600){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(150)}
await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(2500);
const out=await p.evaluate(([sel,idx])=>{const root=document.querySelectorAll(sel)[+idx];const base=root.getBoundingClientRect();const rows=[];
 const walk=(e,d)=>{if(d>7)return;for(const c of e.children){const r=c.getBoundingClientRect();if(r.width<4||r.height<4){continue}
  const cs=getComputedStyle(c);const own=[...c.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim().slice(0,28)).join(' ');
  const isBox=cs.backgroundColor!=='rgba(0, 0, 0, 0)'||cs.borderTopWidth!=='0px'||cs.borderBottomWidth!=='0px'||cs.borderLeftWidth!=='0px'||c.tagName==='IMG'||c.tagName==='svg'||c.tagName==='CANVAS'||c.tagName==='VIDEO';
  if(own||isBox||/^(H1|H2|H3|P|A|BUTTON|LI)$/.test(c.tagName)){rows.push(`${' '.repeat(d)}${c.tagName.toLowerCase()}.${(c.className+'').split(' ')[0].slice(0,22)} x${Math.round(r.x-base.x)} y${Math.round(r.y-base.y)} ${Math.round(r.width)}x${Math.round(r.height)}${own?` fs${parseFloat(cs.fontSize).toFixed(0)}/${cs.fontWeight} "${own}"`:''}${cs.backgroundColor!=='rgba(0, 0, 0, 0)'?' bg'+cs.backgroundColor.replace(/ /g,''):''}${cs.borderTopWidth!=='0px'?' bt':''}${cs.borderLeftWidth!=='0px'?' bl':''}${cs.borderBottomWidth!=='0px'?' bb':''}`)}
  walk(c,d+1)}};walk(root,0);return rows.slice(0,70)},[sel,idx]);
console.log(out.join('\n'));await b.close();
