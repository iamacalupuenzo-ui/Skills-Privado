"""Arma index.html y la pista de audio de un short de lanzamiento. uso: generar.py <carpeta-con-contenido.json>"""
import html as h, json, os, shutil, sys
from pathlib import Path
import cv2, numpy as np
B = Path(sys.argv[1]).resolve(); AQUI = Path(__file__).parent; A = B / 'assets'; A.mkdir(exist_ok=True)
T = json.loads((B / 'contenido.json').read_text(encoding='utf-8'))
os.environ['SHORT_SONIDOS'], os.environ['SHORT_CONSULTA'] = T['sonidos'], T['consulta']
sys.dont_write_bytecode = True
import audio  # noqa: E402  (lee las variables de arriba)
N, LOGOS = 260, Path(T['logos'])

def remuestrear(pts):
    """N puntos equidistantes, mismo sentido de giro y empezando arriba, para poder transformar formas."""
    p = np.asarray(pts, float)
    if (p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]).sum() < 0: p = p[::-1]
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[p, p[:1]], axis=0), axis=1))]
    s = np.linspace(0, d[-1], N, endpoint=False); q = np.r_[p, p[:1]]
    r = np.c_[np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])]
    c = r.mean(0); i = np.argmin(np.abs(np.arctan2(r[:, 0] - c[0], -(r[:, 1] - c[1]))) + (r[:, 1] > c[1]) * 9)
    return np.roll(r, -i, axis=0)

def trazar(nombre, ancho):
    """Contornos del PNG centrados en (0,0), con `ancho` px: [(puntos, es_hueco)] de izquierda a derecha."""
    im = cv2.imdecode(np.fromfile(LOGOS / nombre, np.uint8), cv2.IMREAD_UNCHANGED)
    a = im[:, :, 3]; ys, xs = np.where(a > 128); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = a.shape; k = 3000 / w; a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    a = cv2.copyMakeBorder(a, 4, 4, 4, 4, cv2.BORDER_CONSTANT)
    cs, jer = cv2.findContours((a > 128).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    f = ancho / 3000; H = (a.shape[0] - 8) * f
    lista = [(c[:, 0, :] * f - [4 * f + ancho / 2, 4 * f + H / 2], int(j[3] >= 0)) for c, j in zip(cs, jer[0])]
    lista.sort(key=lambda t: (t[0][:, 0].min()))
    return [(np.round(remuestrear(p), 2).tolist(), h) for p, h in lista]

logo, ojos = trazar(T['logo'], 960), trazar(T['ojitos'], 1000)
assert [x for _, x in logo] == [0, 1, 0, 0, 0, 1] and len(ojos) == 2, 'la transformación está hecha para el logotipo y los ojitos de enke'
shutil.copy(T['fuente'], A / 'figtree.ttf')
audio.guardar(A / 'pista.wav')
pagina = (AQUI / 'plantilla.tpl').read_text(encoding='utf-8')
palabras = lambda lista, estilo='': ' '.join(f'<span class="w"{estilo}>{h.escape(p)}</span>' for p in lista)
cambios = {'{{s%d}}' % i: h.escape(s[0]) for i, s in enumerate(T['servicios'])}
cambios.update({'{{frase1}}': palabras(T['frase1']), '{{frase2}}': palabras(T['frase2'], ' style="color:#183eeb"'), '{{web}}': h.escape(T['web']),
                '__TXT__': json.dumps(T, ensure_ascii=False), '__DUR__': f'{audio.DUR:.3f}', '__CONSULTA__': json.dumps(audio.CONSULTA),
                '__TECLAS__': json.dumps(audio.TECLAS), '__LOGO__': json.dumps(logo), '__OJOS__': json.dumps(ojos)})
for k, v in cambios.items():
    pagina = pagina.replace(k, v)
(B / 'index.html').write_text(pagina, encoding='utf-8')
(B / 'meta.json').write_text(json.dumps({'id': B.name, 'name': B.name}))
print('OK', audio.DUR)
