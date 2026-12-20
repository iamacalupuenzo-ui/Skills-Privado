// Pista original de reggaetón / dembow urbano (92 BPM, Dm9 - Bbmaj7 - Gm7 - A7), sin derechos de terceros.
// Uso: node componer_musica_dembow.mjs <salida.wav> [segundos=70] [graves-desde=5.2] [graves-hasta=62.5]
// Sin graves en la entrada ni en el cierre: los primeros segundos entran con acordes suaves y shaker,
// luego entra el dembow completo (bombo 4x4, caja/aro en tresillo 3-6-11-14 y bajo pulsado limpio).
import fs from 'fs'

const [out, segs = '70', desde = '5.2', hasta = '62.5'] = process.argv.slice(2)
if (!out) {
  console.error('Uso: node componer_musica_dembow.mjs <salida.wav> [segundos] [graves-desde] [graves-hasta]')
  process.exit(2)
}

const SR = 44100
const D = +segs
const N = Math.floor(SR * D)
const L = new Float32Array(N)
const R = new Float32Array(N)
const DL = new Float32Array(N)
const DR = new Float32Array(N)

const freq = (m) => 440 * 2 ** ((m - 69) / 12)
const BPM = 92
const BEAT = 60 / BPM
const BAR = BEAT * 4
const S16 = BEAT / 4
const G0 = +desde
const G1 = +hasta

let seed = 26026
const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648) * 2 - 1

const add = (t0, durSec, fn, amp, pan, bufL = L, bufR = R) => {
  const s0 = Math.floor(t0 * SR)
  const n = Math.floor(durSec * SR)
  if (s0 >= N) return
  for (let i = 0; i < n && s0 + i < N; i++) {
    if (s0 + i < 0) continue
    const v = fn(i / SR) * amp
    bufL[s0 + i] += v * (1 - pan)
    bufR[s0 + i] += v * pan
  }
}

// Bombo urbano (punchy, corto, sin retumbe)
const bombo = (t0, amp) => {
  let ph = 0
  add(t0, 0.28, (t) => {
    const fInst = 47 + 115 * Math.exp(-t * 42)
    ph += (2 * Math.PI * fInst) / SR
    const env = Math.min(1, t / 0.002) * Math.exp(-t * 11.5)
    const click = Math.exp(-t * 220) * 0.25 * Math.sin(2 * Math.PI * 1200 * t)
    return Math.sin(ph) * env + click
  }, amp, 0.5)
}

// Caja / aro dembow (cuerpo tonal + ruido filtrado seco)
const dembowSnare = (t0, amp, acento = 1) => {
  let ph = 0
  let lp = 0
  const baseF = acento > 0.9 ? 205 : 235
  add(t0, 0.16, (t) => {
    const fInst = baseF + 90 * Math.exp(-t * 55)
    ph += (2 * Math.PI * fInst) / SR
    const tono = Math.sin(ph) * Math.exp(-t * 24) * 0.65
    const x = rnd()
    lp += 0.35 * (x - lp)
    const ruido = (x - lp) * Math.exp(-t * 28) * 0.55
    return (tono + ruido) * Math.min(1, t / 0.002)
  }, amp * acento, acento > 0.9 ? 0.52 : 0.47)
}

// Shaker / hi-hat urbano suave
const hat = (t0, amp, abierto = false) => {
  let lp = 0
  add(t0, abierto ? 0.16 : 0.055, (t) => {
    const x = rnd()
    lp += 0.82 * (x - lp)
    return (x - lp) * Math.exp(-t * (abierto ? 18 : 65))
  }, amp, 0.62)
}

// Bajo urbano (sub limpio + 2do armónico cálido, articulación corta)
const bajo = (t0, m, amp, dur = 0.24) => {
  add(t0, dur + 0.07, (t) => {
    const w = 2 * Math.PI * freq(m) * t
    const atk = Math.min(1, t / 0.008)
    const rel = t < dur ? Math.exp(-t * 3.5) : Math.exp(-dur * 3.5) * Math.max(0, 1 - (t - dur) / 0.07)
    return atk * rel * (Math.sin(w) + 0.28 * Math.sin(2 * w) * Math.exp(-t * 6) + 0.08 * Math.sin(3 * w) * Math.exp(-t * 10))
  }, amp, 0.5)
}

// Teclado pluck latino / Rhodes cálido
const pluck = (t0, m, amp, pan, caida = 5.2) => {
  add(t0, 0.95, (t) => {
    const w = 2 * Math.PI * freq(m) * t
    const env = Math.min(1, t / 0.004) * Math.exp(-t * caida)
    const mod = 0.7 * Math.sin(w) * Math.exp(-t * 9)
    return env * (Math.sin(w + mod) + 0.22 * Math.sin(2 * w) * Math.exp(-t * 11))
  }, amp, pan)
}

// Motivo melódico suave (marimba/pluck enviado a eco estéreo)
const motivo = (t0, m, amp, pan) => {
  add(t0, 0.75, (t) => {
    const w = 2 * Math.PI * freq(m) * t
    const env = Math.min(1, t / 0.003) * Math.exp(-t * 7.5)
    return env * (Math.sin(w) + 0.18 * Math.sin(3.0 * w) * Math.exp(-t * 16))
  }, amp, pan, DL, DR)
}

const prog = [
  { raiz: 38, ac: [50, 53, 57, 60, 64], mel: [69, 65, 64, 62] }, // Dm9
  { raiz: 34, ac: [46, 53, 57, 58, 62], mel: [69, 65, 62, 65] }, // Bbmaj7
  { raiz: 43, ac: [50, 55, 58, 62, 65], mel: [67, 65, 62, 58] }, // Gm7
  { raiz: 45, ac: [49, 55, 57, 61, 64], mel: [64, 67, 65, 64] }, // A7
]

const chordSteps = [[0, 0.9], [3, 0.75], [6, 0.85], [10, 0.8], [14, 0.7]]
const dembowSteps = [[3, 0.78], [6, 1.0], [11, 0.82], [14, 1.0]]
const bassSteps = [[0, 0, 0.28], [3, 0, 0.18], [6, 12, 0.2], [8, 0, 0.28], [11, 0, 0.18], [14, 7, 0.16]]
const melSteps = [0, 3, 6, 10]

const nBar = Math.ceil(D / BAR)
for (let b = 0; b < nBar; b++) {
  const t = b * BAR
  const c = prog[b % 4]
  const conGraves = t >= G0 - 0.01 && t < G1
  const esCierre = t >= G1

  for (const [s, vel] of chordSteps) {
    const tHit = t + s * S16
    if (tHit >= D) break
    c.ac.forEach((m, k) => {
      pluck(tHit, m, (esCierre ? 0.026 : 0.032) * vel, 0.28 + 0.11 * k, s === 14 ? 4.2 : 6.0)
    })
  }

  for (let s = 0; s < 16; s++) {
    const tHit = t + s * S16
    if (tHit >= D) break
    if (!conGraves && s % 2 === 1) continue
    const abierto = conGraves && s === 14
    const vel = s % 4 === 2 ? 1.15 : (s % 2 === 0 ? 0.85 : 0.55)
    hat(tHit, (conGraves ? 0.024 : 0.014) * vel, abierto)
  }

  if (conGraves) {
    for (let k = 0; k < 4; k++) {
      if (t + k * BEAT < D) bombo(t + k * BEAT, 0.38)
    }
    for (const [s, acento] of dembowSteps) {
      if (t + s * S16 < D) dembowSnare(t + s * S16, 0.145, acento)
    }
    for (const [s, oct, dur] of bassSteps) {
      if (t + s * S16 < D) bajo(t + s * S16, c.raiz + oct, 0.165, dur)
    }
  }

  if (t >= G0 + BAR && !esCierre) {
    melSteps.forEach((s, idx) => {
      const tHit = t + s * S16
      if (tHit < D) motivo(tHit, c.mel[idx % c.mel.length], 0.028, idx % 2 ? 0.28 : 0.72)
    })
  }
}

const tf = Math.ceil(G1 / BAR) * BAR
if (tf < D - 1.5) {
  prog[0].ac.concat([74]).forEach((m, k) => pluck(tf, m, 0.028, 0.28 + 0.09 * k, 1.3))
}

const dly = Math.floor(BEAT * 0.75 * SR)
for (let i = 0; i < N; i++) {
  const a = i >= dly ? DR[i - dly] * 0.36 : 0
  const b = i >= dly ? DL[i - dly] * 0.36 : 0
  DL[i] += a
  DR[i] += b
  L[i] += DL[i]
  R[i] += DR[i]
}

const oL = Float32Array.from(L)
const oR = Float32Array.from(R)
for (const [d, g] of [[0.027, 0.18], [0.043, 0.14], [0.067, 0.1], [0.099, 0.07]]) {
  const s = Math.floor(d * SR)
  for (let i = s; i < N; i++) {
    oL[i] += g * R[i - s]
    oR[i] += g * L[i - s]
  }
}

let hl = 0, hr = 0, pl = 0, pr = 0, mx = 0
const kHp = Math.exp((-2 * Math.PI * 30) / SR)
for (let i = 0; i < N; i++) {
  const yl = kHp * (hl + oL[i] - pl)
  const yr = kHp * (hr + oR[i] - pr)
  pl = oL[i]; pr = oR[i]; hl = yl; hr = yr
  oL[i] = yl; oR[i] = yr
  mx = Math.max(mx, Math.abs(yl), Math.abs(yr))
}

const fade = (i) => Math.min(1, i / (SR * 0.3), (N - i) / (SR * 3.0))
const buf = Buffer.alloc(44 + N * 4)
buf.write('RIFF', 0)
buf.writeUInt32LE(36 + N * 4, 4)
buf.write('WAVEfmt ', 8)
buf.writeUInt32LE(16, 16)
buf.writeUInt16LE(1, 20)
buf.writeUInt16LE(2, 22)
buf.writeUInt32LE(SR, 24)
buf.writeUInt32LE(SR * 4, 28)
buf.writeUInt16LE(4, 32)
buf.writeUInt16LE(16, 34)
buf.write('data', 36)
buf.writeUInt32LE(N * 4, 40)

for (let i = 0; i < N; i++) {
  const g = (0.86 / (mx || 1)) * fade(i)
  buf.writeInt16LE(Math.round(Math.tanh(oL[i] * g) * 32767), 44 + i * 4)
  buf.writeInt16LE(Math.round(Math.tanh(oR[i] * g) * 32767), 46 + i * 4)
}

fs.writeFileSync(out, buf)
console.log(`${out}: ${D} s, ${BPM} BPM (dembow, graves ${G0}-${G1} s)`)
