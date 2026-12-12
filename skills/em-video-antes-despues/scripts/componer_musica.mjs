// Compone una pista suave de piano y fondo ambiental, sin derechos de terceros.
// Uso: node componer_musica.mjs <salida.wav> [segundos=60]
// Después: ffmpeg -i salida.wav -af loudnorm=I=-20:TP=-2 -c:a aac -b:a 192k assets/audio/musica.m4a
// Progresión Cmaj9 - Am9 - Fmaj7 - Gadd9 a 72 BPM; arpegio en las notas altas; entrada de 2 s y salida de 4 s.
import fs from 'fs'
const [out, segs = '60'] = process.argv.slice(2)
if (!out) { console.error('Uso: node componer_musica.mjs <salida.wav> [segundos]'); process.exit(2) }
const SR = 44100, D = +segs, N = SR * D, L = new Float32Array(N), R = new Float32Array(N)
const f = (m) => 440 * 2 ** ((m - 69) / 12)
const prog = [[48, 55, 64, 71, 74], [45, 52, 60, 67, 71], [41, 48, 57, 64, 67], [43, 50, 59, 62, 69]]
const bar = (60 / 72) * 4, largo = bar * 2
const nota = (t0, dur, fr, amp, att, rel, pan, golpe) => {
  const s0 = Math.floor(t0 * SR), n = Math.floor((dur + rel) * SR)
  for (let i = 0; i < n && s0 + i < N; i++) {
    const t = i / SR, w = 2 * Math.PI * fr * t
    let e = t < att ? t / att : t < dur ? 1 : Math.max(0, 1 - (t - dur) / rel)
    if (golpe) e *= Math.exp(-t * golpe)
    const v = (Math.sin(w) + (golpe ? 0.35 * Math.sin(2 * w) * Math.exp(-t * 3) + 0.12 * Math.sin(3 * w) * Math.exp(-t * 5) : 0.18 * Math.sin(2 * w + 0.3 * Math.sin(0.4 * t)))) * e * amp
    L[s0 + i] += v * (1 - pan); R[s0 + i] += v * pan
  }
}
let k = 0
for (let t = 0; t < D; t += largo, k++) {
  const c = prog[k % 4]
  c.slice(0, 4).forEach((m, j) => nota(t, largo, f(m), 0.05, 1.8, 2.5, 0.35 + 0.1 * j, 0))
  nota(t, largo, f(c[0] - 12), 0.05, 1.2, 2.5, 0.5, 0)
  const arp = [c[1], c[2], c[3], c[4], c[3], c[2]].map((m) => m + 12)
  if (t > 1.5 && t < D - 6) for (let b = 0; b < 16; b++) { if (b % 2 && Math.sin(b * 7 + k) > 0.2) continue; nota(t + (b * bar) / 8, 0.2, f(arp[b % 6]), 0.07, 0.004, 1.6, 0.3 + 0.4 * ((b * 0.37) % 1), 2.2) }
}
const oL = Float32Array.from(L), oR = Float32Array.from(R)
for (const [d, g] of [[0.083, 0.35], [0.137, 0.3], [0.211, 0.25], [0.317, 0.2], [0.43, 0.15]]) { const s = Math.floor(d * SR); for (let i = s; i < N; i++) { oL[i] += g * oR[i - s] * 0.9; oR[i] += g * oL[i - s] * 0.9 } }
let a = 0, b2 = 0, mx = 0
for (let i = 0; i < N; i++) { a += 0.35 * (oL[i] - a); b2 += 0.35 * (oR[i] - b2); oL[i] = a; oR[i] = b2; mx = Math.max(mx, Math.abs(a), Math.abs(b2)) }
const fade = (i) => Math.min(1, i / (SR * 2), (N - i) / (SR * 4))
const buf = Buffer.alloc(44 + N * 4)
buf.write('RIFF', 0); buf.writeUInt32LE(36 + N * 4, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(N * 4, 40)
for (let i = 0; i < N; i++) { const g = (0.8 / mx) * fade(i); buf.writeInt16LE(Math.round(Math.tanh(oL[i] * g) * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(Math.tanh(oR[i] * g) * 32767), 46 + i * 4) }
fs.writeFileSync(out, buf)
console.log(`${out}: ${D} s`)
