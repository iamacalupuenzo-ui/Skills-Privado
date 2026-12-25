import {chromium} from 'playwright';
// uso: node scripts/medir-secciones.mjs <url> [ancho]  -> alto y posición de cada sección
if(!process.argv[2]){console.log('uso: node medir-secciones.mjs <url> [ancho]');process.exit(2)}
const [url,w='1440']=process.argv.slice(2);
const b=await chromium.launch({channel:'chromium'});const p=await b.newPage({viewport:{width:+w,height:900}});
await p.goto(url,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
const r=await p.evaluate(()=>{const f=e=>{const r=e.getBoundingClientRect();return [Math.round(r.x),Math.round(r.y+scrollY),Math.round(r.width),Math.round(r.height)]};
 const secs=[...document.querySelectorAll('main > section, main > div > section, section, footer')].filter((e,i,a)=>!a.some(x=>x!==e&&x.contains(e)));
 return {total:document.documentElement.scrollHeight,secs:secs.map(e=>({n:(e.className||e.id||e.tagName).toString().slice(0,32),r:f(e)}))}});
console.log(w,'total',r.total);r.secs.forEach(s=>console.log(' ',s.n.padEnd(34),'y',s.r[1],'h',s.r[3]));await b.close();
