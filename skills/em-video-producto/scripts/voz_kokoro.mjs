// Genera la voz en off de un tutorial con Kokoro (voz ef_dora, local). Enzo la eligió el 2026-12-17:
// Camila (es-PE, Edge) leía la conjunción «y» como «i griega»; Kokoro la lee bien.
// Uso: node voz_kokoro.mjs <frases.txt> <carpeta-salida>
// frases.txt: una frase por línea, con el formato «NN texto» (NN = número de escena; # comenta).
// Salida: <carpeta>/NN.wav y <carpeta>/voz.json con la duración de cada frase, para copiar a video.json.
// Requiere: npx hyperframes tts (pip install kokoro-onnx soundfile la primera vez) y ffprobe. Sin cuentas ni red.
// Escucha cada frase: el motor a veces lee mal una palabra; si pasa, reescríbela y vuelve a generarla.
import { mkdirSync, readFileSync, writeFileSync } from 'fs'
import { spawnSync } from 'child_process'
import path from 'path'

const [entrada, salida] = process.argv.slice(2)
if (!entrada || !salida) { console.error('Uso: node voz.mjs <frases.txt> <carpeta-salida>'); process.exit(2) }
const VOZ = process.env.VOZ || 'ef_dora', RITMO = process.env.RITMO || '1.0'
mkdirSync(salida, { recursive: true })
const frases = readFileSync(entrada, 'utf8').split(/\r?\n/).map(l => l.trim()).filter(l => l && !l.startsWith('#'))
const lista = []
for (const l of frases) {
  const m = l.match(/^(\d+)\s+(.+)$/)
  if (!m) { console.error('Línea sin número de escena:', l); process.exit(1) }
  const archivo = path.join(salida, `${m[1].padStart(2, '0')}.wav`)
  // El texto va por archivo: con shell (necesario para npx en Windows) no se escapan comas ni comillas.
  const txt = path.join(salida, `${m[1].padStart(2, '0')}.txt`)
  writeFileSync(txt, m[2])
  const r = spawnSync('npx', ['hyperframes', 'tts', '--voice', VOZ, '--speed', RITMO, '-o', `"${archivo}"`, `--text-file="${txt}"`], { stdio: ['ignore', 'ignore', 'inherit'], shell: true, env: { ...process.env, DO_NOT_TRACK: '1' } })
  if (r.status) { console.error('Falló la frase', m[1]); process.exit(1) }
  const d = +spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', archivo]).stdout.toString().trim()
  lista.push({ escena: +m[1], archivo: `assets/voz/${path.basename(archivo)}`, dura: Math.round(d * 100) / 100, texto: m[2] })
  console.log(`${m[1]}  ${d.toFixed(2)} s  ${m[2].slice(0, 60)}`)
}
writeFileSync(path.join(salida, 'voz.json'), JSON.stringify(lista, null, 2))
console.log(`Total de voz: ${lista.reduce((s, c) => s + c.dura, 0).toFixed(1)} s`)
