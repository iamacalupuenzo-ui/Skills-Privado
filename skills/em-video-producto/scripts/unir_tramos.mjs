// Une los tramos PREFIJO-NN-Y.png en una sola imagen larga de la página.
// Uso: node unir_tramos.mjs <carpeta> <prefijo> <salida.jpg> [cabecera=0]
// cabecera: alto en px del menú fijo; se recorta de cada tramo salvo el primero para que no se repita.
import fs from 'fs'
import { execFileSync as x } from 'child_process'
const [dir, pre, out, cab = '0'] = process.argv.slice(2)
if (!dir || !pre || !out) { console.error('Uso: node unir_tramos.mjs <carpeta> <prefijo> <salida.jpg> [cabecera]'); process.exit(2) }
const f = fs.readdirSync(dir).filter((n) => new RegExp(`^${pre}-\\d\\d-\\d+\\.png$`).test(n)).sort()
if (!f.length) { console.error(`No hay tramos ${pre}-NN-Y.png en ${dir}`); process.exit(1) }
const dim = x('ffprobe', ['-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', `${dir}/${f[0]}`]).toString().trim().split(',').map(Number)
const [W, H] = dim, c = +cab
const total = +f.at(-1).match(/-(\d+)\.png$/)[1] + H
const a = ['-v', 'error', '-y']
f.forEach((n) => a.push('-i', `${dir}/${n}`))
let g = `color=white:s=${W}x${total}:d=1[b];`, prev = 'b'
f.forEach((n, i) => {
  const y = +n.match(/-(\d+)\.png$/)[1], top = i ? c : 0
  g += `[${i}]crop=${W}:${H - top}:0:${top}[c${i}];[${prev}][c${i}]overlay=0:${y + top}[o${i}];`
  prev = 'o' + i
})
a.push('-filter_complex', g.slice(0, -1), '-map', `[${prev}]`, '-frames:v', '1', '-q:v', '2', out)
x('ffmpeg', a)
console.log(`${out}: ${W}x${total} (${f.length} tramos)`)
