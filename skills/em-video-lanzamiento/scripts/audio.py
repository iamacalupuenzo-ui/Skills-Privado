"""Música propia a 124 BPM (sintetizada) + efectos, todo en una sola pista alineada a los pulsos."""
import os, subprocess, wave, numpy as np
from pathlib import Path
FS = 48000; BPM = 124; b = 60 / BPM; DUR = 52 * b; N = int(DUR * FS)
SON = Path(os.environ['SHORT_SONIDOS']); rng = np.random.default_rng(7)
mus, fx = np.zeros((N, 2)), np.zeros((N, 2))
def poner(pista, x, t, v=1.0, pan=0.0):
    i = int(t * FS); x = x[:max(0, N - i)]
    pista[i:i + len(x), 0] += x * v * (1 - max(0, pan)); pista[i:i + len(x), 1] += x * v * (1 + min(0, pan))
def tt(d): return np.arange(int(d * FS)) / FS
def nota(m): return 440 * 2 ** ((m - 69) / 12)
def filtro(x, lo=0, hi=FS / 2):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / FS)
    X *= 1 / (1 + (lo / (f + 1)) ** 6) / (1 + (f / hi) ** 6); return np.fft.irfft(X, len(x))
def bombo():
    t = tt(.34); return np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-t * 34)) / FS) * np.exp(-t * 11)
def palma():
    t = tt(.22); e = np.exp(-t * 26) + .7 * np.exp(-np.abs(t - .012) * 400)
    return filtro(rng.standard_normal(len(t)), 900, 6000) * e * .5
def hat(d=.05):
    t = tt(d); return filtro(rng.standard_normal(len(t)), 7500, 15000) * np.exp(-t * 80)
def pad(acorde, d):
    t = tt(d); x = sum(np.sin(2 * np.pi * nota(m) * t * k) for m in acorde for k in (1, 1.004, .996))
    x += sum(.25 * np.sin(2 * np.pi * nota(m + 12) * t) for m in acorde)
    return x / (len(acorde) * 3.5) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .4)
def bajo(m, d):
    t = tt(d); f = nota(m); return (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)) * np.minimum(1, t / .008) * np.exp(-t * 3) * np.minimum(1, (d - t) / .03)
def pluck(m, d=.4):
    t = tt(d); f = nota(m); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 18)) * np.exp(-t * 10) * np.minimum(1, t / .003)
def subida(d):
    t = tt(d); n = rng.standard_normal(len(t)); x = np.zeros(len(t))
    for k, (lo, hi) in enumerate([(300, 1200), (900, 3500), (2500, 9000)]):
        x += filtro(n, lo, hi) * np.clip(t / d * 3 - k, 0, 1)
    return x * (t / d) ** 2.5 * .35
ACORDES = [[57, 60, 64, 71], [53, 57, 60, 64], [48, 55, 59, 64], [55, 59, 62, 69]]   # Am9  Fmaj7  Cmaj7  G
for c in range(13):
    a = ACORDES[c % 4] if c < 12 else ACORDES[2]; t0 = c * 4 * b
    poner(mus, pad(a, min(4 * b + .35, DUR - t0)), t0, .16 if 4 <= c < 9 else .24)
    if c >= 2 and c < 11:   # arpegio
        for k in range(8): poner(mus, pluck(a[[0, 2, 1, 3, 2, 3, 1, 2][k]] + 12), t0 + k * b / 2, .09, .5 if k % 2 else -.5)
for n in range(4, 16): poner(mus, bombo(), n * b, .22 if n < 12 else .34)        # latido suave al teclear
for n in range(8, 16):
    poner(mus, hat(), (n + .5) * b, .10)
for n in range(16, 36):
    poner(mus, bombo(), n * b, .75); poner(mus, hat(), (n + .5) * b, .2, .25)
    if n % 2: poner(mus, palma(), n * b, .45)
    for k in (.25, .75): poner(mus, hat(.03), (n + k) * b, .07, -.3)
    raiz = ACORDES[(n // 4) % 4][0] - 24
    poner(mus, bajo(raiz, b * .45), (n + .5) * b, .38)
for n in range(36, 44):
    poner(mus, hat(), (n + .5) * b, .08)
    poner(mus, bombo(), n * b, .5 - (n - 36) * .035); poner(mus, bajo(ACORDES[(n // 4) % 4][0] - 24, b * .45), (n + .5) * b, .2)
for n in range(44, 47):
    poner(mus, bombo(), n * b, .6); poner(mus, palma(), (n + .5) * b, .3)
poner(mus, subida(3 * b), 13 * b, .7); poner(mus, subida(2 * b), 22 * b, .4); poner(mus, subida(3 * b), 33 * b, .4); poner(mus, subida(3 * b), 44 * b, .7)
poner(mus, bombo(), 16 * b, .5); poner(mus, bombo(), 47 * b, .9)
for k, m in enumerate([72, 76, 79, 83, 88]): poner(mus, pluck(m, 2.0) , 47 * b + k * .045, .11, (k - 2) * .2)

def leer(nombre):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(SON / nombre), '-ac', '1', '-ar', str(FS), '-f', 's16le', '-'],
                                     capture_output=True, check=True).stdout, np.int16).astype(float) / 32768
    i = int(np.argmax(np.abs(x) > .04 * np.abs(x).max())); x = x[i:i + int(1.2 * FS)]
    x = x / (np.abs(x).max() + 1e-9); x[-2000:] *= np.linspace(1, 0, min(2000, len(x))); return x
S = {k: leer(v) for k, v in {'pop': 'soft-subtle-ui-pop-sfx-348820.mp3', 'clic': 'minimal-pop-click-ui-11-198311.mp3', 'raton': 'mouse-click-290204.mp3',
     'swoosh': 'universfield-swoosh-023-454830.mp3', 'barrido': 'simple-whoosh-02-433006.mp3', 'brillo': 'benkirb-shine-1-268902.mp3', 'burbuja': 'bubble-254777.mp3'}.items()}
def golpe(nombre, pulso, v, pan=0.0): poner(fx, S[nombre], pulso * b, v, pan)
for k in ('clic', 'raton'): S[k] = filtro(S[k], 0, 6500)
for n, p, v in [('brillo', .4, .10), ('swoosh', 1.7, .25), ('pop', 3.9, .3), ('raton', 12.0, .6), ('swoosh', 13.2, .25), ('barrido', 15.2, .4),
                ('pop', 16.0, .35), ('clic', 18.0, .25), ('swoosh', 19.0, .25), ('pop', 20.0, .3), ('burbuja', 22.3, .3),
                ('pop', 24.0, .35), ('swoosh', 25.0, .2), ('clic', 25.3, .25), ('clic', 25.7, .25), ('clic', 26.1, .25),
                ('pop', 27.0, .35), ('swoosh', 28.0, .2), ('pop', 30.0, .35), ('swoosh', 31.0, .2), ('raton', 32.3, .5),
                ('swoosh', 33.0, .3), ('clic', 33.4, .25), ('clic', 33.9, .25), ('clic', 34.4, .25), ('barrido', 35.5, .25),
                ('pop', 39.0, .25), ('clic', 44.0, .35), ('clic', 44.5, .35), ('clic', 45.0, .35), ('clic', 45.5, .35), ('clic', 46.0, .35), ('pop', 46.5, .4), ('brillo', 47.0, .22)]:
    golpe(n, p, v)
# teclas: transitorios de la grabación de teclado, una por letra
CONSULTA = os.environ['SHORT_CONSULTA']
assert len(CONSULTA) <= 24, 'la consulta no alcanza a teclearse antes del clic: máximo 24 caracteres'
TECLAS, t = [], 5.6 * b
for i, c in enumerate(CONSULTA):
    t += [.095, .08, .115, .085, .105][i % 5] + (.07 if c == ' ' else 0); TECLAS.append(round(t, 3))
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(SON / 'keyboard-typing-fast-371229.mp3'), '-ac', '1', '-ar', str(FS), '-f', 's16le', '-'],
                                 capture_output=True, check=True).stdout, np.int16).astype(float) / 32768
picos = []
for i in np.argsort(np.abs(x))[::-1]:
    if all(abs(i - j) > FS * .12 for j in picos) and 480 < i < len(x) - 4000: picos.append(int(i))
    if len(picos) == 6: break
for n, t in enumerate(TECLAS):
    i = picos[n % 6]; g = x[i - 240:i + 3600].copy(); g *= np.r_[np.linspace(0, 1, 120), np.ones(len(g) - 1320), np.linspace(1, 0, 1200)]
    poner(fx, filtro(g / np.abs(g).max(), 0, 5200), t, .30)

def guardar(ruta):
    m = mus + fx; m /= max(1, np.abs(m).max() / .95)
    f = int(.9 * FS); m[-f:] *= np.linspace(1, 0, f)[:, None]
    with wave.open(str(ruta), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(FS); w.writeframes((m * 32767).astype(np.int16).tobytes())
