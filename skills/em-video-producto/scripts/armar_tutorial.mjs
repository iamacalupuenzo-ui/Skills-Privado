// Arma el index.html de un tutorial (modo TUTORIAL) a partir de la plantilla y de <carpeta>/video.json.
// Uso: node armar_tutorial.mjs <carpeta-del-video> [carpeta-de-la-plantilla]
// La carpeta de la plantilla es la del proyecto (por omisión, la de este script): tiene
// composicion-tutorial.html y assets/ con gsap.min.js, emblema.svg, marca.svg y las fuentes
// (fonts/PublicSans-500.woff2, fonts/PublicSans-600.woff2 y su licencia). La marca es del cliente.
// La carpeta del video debe tener assets/toma.mp4 (montada, 30 fps, GOP 15), assets/toma-0.jpg y
// assets/audio/musica.m4a. Este script copia gsap, fuentes, emblema y marca desde la plantilla.
// video.json (tiempos en segundos de la toma montada, no del video final):
// {
//   "codigo": "E1", "rol": "Estudiante", "titulo": "Entrar a la plataforma",
//   "dominio": "aula.ejemplo.edu.pe", "toma_duracion": 150.2,
//   "pasos": [ { "inicio": 0.5, "fin": 22.0, "texto": "Busca tu usuario y tu contraseña" } ],
//   "resaltados": [ { "inicio": 3.0, "fin": 6.0, "caja": [830, 300, 400, 34], "n": 1 } ],
//   "acercamientos": [ { "inicio": 8.0, "fin": 12.5, "x": 1060, "y": 330, "escala": 1.5 } ],
//   "voz": [ { "inicio": 0.6, "archivo": "assets/voz/01.mp3", "dura": 7.4 } ]
// }
// caja, x, y: px de la vista grabada (1424 × 744), tal como las anota grabar_tutorial.mjs en el
// registro («caja X Y ANCHO ALTO»); armar_tutorial.mjs las pasa al lienzo de 1824 × 953. «n» es el número del
// resaltado (como los de la guía); omítelo para un recuadro sin número.
// voz: cada frase de la voz en off, con su duración (ffprobe); no debe pisar la siguiente.
import { cpSync, mkdirSync, readFileSync, writeFileSync } from 'fs'
import path from 'path'
import { fileURLToPath } from 'url'

const dir = process.argv[2]
const aqui = process.argv[3] || path.dirname(fileURLToPath(import.meta.url))
if (!dir) { console.error('Uso: node armar_tutorial.mjs <carpeta-del-video> [carpeta-de-la-plantilla]'); process.exit(2) }
const v = JSON.parse(readFileSync(path.join(dir, 'video.json'), 'utf8'))
const INICIO = 6.2, F = 1824 / 1424, r2 = n => Math.round(n * 100) / 100
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')
const errores = []
if (!v.dominio) errores.push('falta «dominio» (el dominio que se ve en la píldora del candado)')
v.pasos.forEach((p, i) => {
  if (p.fin <= p.inicio) errores.push(`paso ${i + 1}: fin antes del inicio`)
  if (i && p.inicio < v.pasos[i - 1].fin + 0.4) errores.push(`paso ${i + 1}: entra antes de que salga el anterior (deja 0,4 s)`)
  if (p.texto.length > 70) errores.push(`paso ${i + 1}: título de ${p.texto.length} caracteres (máx. 70: que entre en una línea)`)
})
for (const [i, r] of (v.resaltados || []).entries()) if (r.fin - r.inicio < 1.2) errores.push(`resaltado ${i + 1}: dura menos de 1,2 s`)
;(v.voz || []).forEach((c, i, l) => { if (l[i + 1] && c.inicio + c.dura > l[i + 1].inicio - 0.2) errores.push(`voz ${i + 1}: pisa la frase siguiente`) })
const ultimaVoz = (v.voz || []).at(-1); if (ultimaVoz && ultimaVoz.inicio + ultimaVoz.dura > v.toma_duracion + 3.5) errores.push('la última frase de la voz pasa del cierre')
for (const [i, a] of (v.acercamientos || []).entries()) {
  if (a.escala > 2 || a.escala < 1.1) errores.push(`acercamiento ${i + 1}: escala ${a.escala} (usa 1,3–2)`)
  if (a.fin - a.inicio < 2.2) errores.push(`acercamiento ${i + 1}: dura menos de 2,2 s (entrar y salir toman 2,1 s)`)
}
if (v.pasos.at(-1).fin > v.toma_duracion - 0.9) errores.push('el último paso sale después del cierre')
if (errores.length) { console.error(errores.join('\n')); process.exit(1) }

const cierre = r2(INICIO + v.toma_duracion - 0.9), duracion = r2(cierre + 4.5)
const pasosHtml = v.pasos.map((p, i) => `      <div class="paso" id="p${i + 1}"><span class="n">Paso ${i + 1}</span><p class="titulo palabras">${esc(p.texto)}</p></div>`).join('\n')
const pasosJs = v.pasos.map((p, i) => `      paso("#p${i + 1}", ${r2(INICIO + p.inicio)}, ${r2(INICIO + p.fin)});`).join('\n')
const acercaJs = (v.acercamientos || []).map(a => `      acerca(${r2(INICIO + a.inicio)}, ${r2(INICIO + a.fin - 1)}, ${Math.round(a.x * F)}, ${Math.round(a.y * F)}, ${a.escala});`).join('\n')
const M = 8 // margen del recuadro alrededor del elemento, en px del lienzo
const resaltaHtml = (v.resaltados || []).map((r, i) => { const [x, y, w, h] = r.caja.map(n => n * F)
  return `          <div class="resalta" id="r${i + 1}" style="left: ${Math.round(x - M)}px; top: ${Math.round(y - M)}px; width: ${Math.round(w + 2 * M)}px; height: ${Math.round(h + 2 * M)}px">${r.n ? `<b>${r.n}</b>` : ''}</div>` }).join('\n')
const resaltaJs = (v.resaltados || []).map((r, i) => `      resalta("#r${i + 1}", ${r2(INICIO + r.inicio)}, ${r2(INICIO + r.fin)});`).join('\n')
// La voz se adelanta a la acción que nombra (pedido de Enzo, 18/12): cada frase empieza
// ADELANTO_VOZ s antes de su marca, sin pisar la anterior (deja 0,15 s) ni salir antes del título.
const ADELANTO_VOZ = v.adelanto_voz ?? 0.5
let finPrevio = -Infinity
const vozInicio = (v.voz || []).map(c => { const t = Math.max(c.inicio - ADELANTO_VOZ, finPrevio + 0.15, -0.4); finPrevio = t + c.dura; return t })
const vozHtml = (v.voz || []).map((c, i) => `      <audio id="voz${i + 1}" class="clip" data-start="${r2(INICIO + vozInicio[i])}" data-duration="${r2(c.dura)}" data-track-index="${3 + (i % 2)}" data-volume="1" src="${c.archivo}"></audio>`).join('\n')
const html = readFileSync(path.join(aqui, 'composicion-tutorial.html'), 'utf8')
  .replace(/\{\{CODIGO\}\}/g, esc(v.codigo)).replace(/\{\{ROL\}\}/g, esc(v.rol)).replace(/\{\{TITULO\}\}/g, esc(v.titulo))
  .replace(/\{\{DOMINIO\}\}/g, esc(v.dominio))
  .replace(/\{\{INICIO_TOMA\}\}/g, INICIO).replace(/\{\{TOMA_DURACION\}\}/g, r2(v.toma_duracion))
  .replace(/\{\{DURACION\}\}/g, duracion).replace(/\{\{CIERRE\}\}/g, cierre)
  .replace('{{PASOS_HTML}}', pasosHtml).replace('{{PASOS_JS}}', pasosJs).replace('{{ACERCA_JS}}', acercaJs)
  .replace('{{RESALTA_HTML}}', resaltaHtml).replace('{{RESALTA_JS}}', resaltaJs).replace('{{VOZ_HTML}}', vozHtml)
if (/\{\{/.test(html)) { console.error('Quedó un marcador sin reemplazar'); process.exit(1) }
mkdirSync(path.join(dir, 'assets', 'fonts'), { recursive: true })
for (const f of ['gsap.min.js', 'emblema.svg', 'marca.svg', 'fonts/PublicSans-500.woff2', 'fonts/PublicSans-600.woff2', 'fonts/LICENCIA-PublicSans.txt'])
  cpSync(path.join(aqui, 'assets', f), path.join(dir, 'assets', f))
writeFileSync(path.join(dir, 'index.html'), html)
console.log(`index.html listo: ${v.pasos.length} pasos, toma ${v.toma_duracion} s, video ${duracion} s (${Math.floor(duracion / 60)}:${String(Math.round(duracion % 60)).padStart(2, '0')}), cierre en ${cierre} s`)
