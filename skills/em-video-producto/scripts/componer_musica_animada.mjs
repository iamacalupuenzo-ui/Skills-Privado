// Pista animada y profesional, sin derechos de terceros y sin zumbido de fondo.
// Uso: node componer_musica_animada.mjs <salida.wav> [segundos=70] [graves-desde=4.8] [graves-hasta=62.4]
// 100 BPM, Am - F - C - G. Piano eléctrico corto en contratiempo, bajo pulsado, bombo suave,
// palmas, platillos cortos y un arpegio de campana con eco. Nada sostenido en graves:
// los primeros segundos van sin bajo ni bombo para que la entrada sea limpia.
import fs from 'fs'
const [out, segs = '70', desde = '4.8', hasta = '62.4'] = process.argv.slice(2)
if (!out) { console.error('Uso: node componer_musica_animada.mjs <salida.wav> [segundos]'); process.exit(2) }
const SR = 44100, D = +segs, N = Math.floor(SR * D)
const L = new Float32Array(N), R = new Float32Array(N)
const LL = new Float32Array(N), LR = new Float32Array(N) // envío al eco (arpegio)
const f = (m) => 440 * 2 ** ((m - 69) / 12)
const BEAT = 60 / 100, BAR = BEAT * 4, S16 = BEAT / 4
const G0 = +desde, G1 = +hasta
let seed = 7
const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648) * 2 - 1

const add = (t0, n, fn, amp, pan, bufL = L, bufR = R) => {
  const s0 = Math.floor(t0 * SR)
  for (let i = 0; i < n && s0 + i < N; i++) { const v = fn(i / SR) * amp; bufL[s0 + i] += v * (1 - pan); bufR[s0 + i] += v * pan }
}
// Piano eléctrico: ataque rápido y caída corta, armónicos suaves
const ep = (t0, m, amp, pan, caida = 5) => add(t0, SR * 1.2, (t) => {
  const w = 2 * Math.PI * f(m) * t, e = Math.min(1, t / 0.004) * Math.exp(-t * caida)
  return e * (Math.sin(w + 0.6 * Math.sin(w) * Math.exp(-t * 8)) + 0.25 * Math.sin(2 * w) * Math.exp(-t * 10))
}, amp, pan)
// Bajo pulsado: cuerpo corto, sin cola larga
const bajo = (t0, m, amp, dur = 0.22) => add(t0, SR * (dur + 0.08), (t) => {
  const w = 2 * Math.PI * f(m) * t, e = Math.min(1, t / 0.006) * (t < dur ? Math.exp(-t * 4) : Math.exp(-dur * 4) * Math.max(0, 1 - (t - dur) / 0.08))
  return e * (Math.sin(w) + 0.35 * Math.sin(2 * w) + 0.1 * Math.sin(3 * w))
}, amp, 0.5)
// Bombo suave
const bombo = (t0, amp) => { let ph = 0; add(t0, SR * 0.35, (t) => { ph += (2 * Math.PI * (48 + 90 * Math.exp(-t * 35))) / SR; return Math.sin(ph) * Math.exp(-t * 10) }, amp, 0.5) }
// Ruido filtrado para palmas y platillos
const ruido = (t0, dur, amp, pan, caida, brillo) => { let lp = 0; add(t0, SR * dur, (t) => { const x = rnd(); lp += brillo * (x - lp); return (x - lp) * Math.exp(-t * caida) }, amp, pan) }
const palma = (t0, amp) => { for (const d of [0, 0.011, 0.022]) ruido(t0 + d, 0.18, amp, 0.55, 22, 0.25) }
// Campana del arpegio, enviada al eco
const campana = (t0, m, amp, pan) => add(t0, SR * 1.0, (t) => {
  const w = 2 * Math.PI * f(m) * t, e = Math.min(1, t / 0.003) * Math.exp(-t * 7)
  return e * (Math.sin(w) + 0.3 * Math.sin(3.01 * w) * Math.exp(-t * 14))
}, amp, pan, LL, LR)

const prog = [
  { raiz: 45, ac: [57, 60, 64, 67] }, // Am7
  { raiz: 41, ac: [57, 60, 64, 65] }, // Fmaj7
  { raiz: 48, ac: [55, 60, 64, 67] }, // C
  { raiz: 43, ac: [55, 59, 62, 67] }, // G
]
const chordHits = [2, 6, 10, 13]          // dieciseisavos del compás
const bassHits = [[0, 0], [3, 0], [6, 12], [8, 0], [11, 0], [14, 12]]
const arp = [0, 2, 1, 3, 2, 1, 3, 2]

const nBar = Math.ceil(D / BAR)
for (let b = 0; b < nBar; b++) {
  const t = b * BAR, c = prog[b % 4], conGraves = t >= G0 - 0.01 && t < G1
  const final = t >= G1
  // Acordes
  chordHits.forEach((h, j) => c.ac.forEach((m, k) => ep(t + h * S16, m, final ? 0.03 : 0.035, 0.3 + 0.13 * k, j === 3 ? 3.5 : 5.5)))
  // Platillos: desde el inicio, más suaves en la entrada
  for (let s = 0; s < 16; s++) {
    if (s % 2 === 0 && !conGraves) continue
    const abierto = s % 4 === 2
    ruido(t + s * S16, abierto ? 0.25 : 0.06, (conGraves ? 0.028 : 0.016) * (abierto ? 1.2 : 1), 0.65, abierto ? 14 : 70, 0.85)
  }
  if (conGraves) {
    for (let k = 0; k < 4; k++) bombo(t + k * BEAT, 0.42)
    palma(t + BEAT, 0.09); palma(t + 3 * BEAT, 0.09)
    bassHits.forEach(([h, oct]) => bajo(t + h * S16, c.raiz + oct, 0.16))
  }
  // Arpegio desde el tercer compás con graves, sigue en el cierre
  if (t >= G0 + 2 * BAR) for (let s = 0; s < 16; s++) {
    if ((s * 5 + b) % 7 === 3) continue
    campana(t + s * S16, c.ac[arp[s % 8]] + 12, 0.028, s % 2 ? 0.25 : 0.75)
  }
}
// Acorde final que respira sobre el cierre
const tf = Math.ceil(G1 / BAR) * BAR + 2 * BAR
if (tf < D) prog[2].ac.concat([72, 76]).forEach((m, k) => ep(tf, m, 0.03, 0.3 + 0.08 * k, 1.2))

// Eco de corchea con puntillo para la campana, cruzado entre canales
const dly = Math.floor(BEAT * 0.75 * SR)
for (let i = 0; i < N; i++) {
  const a = i >= dly ? LR[i - dly] * 0.38 : 0, b = i >= dly ? LL[i - dly] * 0.38 : 0
  LL[i] += a; LR[i] += b; L[i] += LL[i]; R[i] += LR[i]
}
// Sala corta
const oL = Float32Array.from(L), oR = Float32Array.from(R)
for (const [d, g] of [[0.029, 0.22], [0.047, 0.18], [0.071, 0.14], [0.113, 0.1]]) { const s = Math.floor(d * SR); for (let i = s; i < N; i++) { oL[i] += g * R[i - s]; oR[i] += g * L[i - s] } }
// Pasa-altos a 30 Hz (sin continua ni retumbe) y normalización
let hl = 0, hr = 0, pl = 0, pr = 0, mx = 0
const k = Math.exp((-2 * Math.PI * 30) / SR)
for (let i = 0; i < N; i++) {
  const yl = k * (hl + oL[i] - pl), yr = k * (hr + oR[i] - pr)
  pl = oL[i]; pr = oR[i]; hl = yl; hr = yr; oL[i] = yl; oR[i] = yr
  mx = Math.max(mx, Math.abs(yl), Math.abs(yr))
}
const fade = (i) => Math.min(1, i / (SR * 0.3), (N - i) / (SR * 3))
const buf = Buffer.alloc(44 + N * 4)
buf.write('RIFF', 0); buf.writeUInt32LE(36 + N * 4, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(N * 4, 40)
for (let i = 0; i < N; i++) { const g = (0.85 / mx) * fade(i); buf.writeInt16LE(Math.round(Math.tanh(oL[i] * g) * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(Math.tanh(oR[i] * g) * 32767), 46 + i * 4) }
fs.writeFileSync(out, buf)
console.log(`${out}: ${D} s, ${100} BPM`)
