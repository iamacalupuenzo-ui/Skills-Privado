"""Genera la página de estado por instituto (HTML de un solo archivo) a partir del Excel.
Uso: html_estado.py <excel> <salida.html> [--publico]
--publico: versión para el equipo en GitHub Pages: estado y mensajes, sin correos, detalle del hosting, tareas internas, seguridad ni notas.
Se regenera en cada cambio del Excel. Sin claves: solo lee la hoja «Estado por instituto»."""
import sys, html, datetime, re
import openpyxl

X, OUT = sys.argv[1], sys.argv[2]
PUB = '--publico' in sys.argv[3:]
SIN_PERSONAL = lambda v: re.sub(r'\b9\d{2} ?\d{3} ?\d{3}\b', '[teléfono]', re.sub(r'[\w.+-]+@(gmail\.com|hotmail\.com|outlook\.com|yahoo\.\w+|[\w-]+\.onmicrosoft\.com)', '[correo personal]', v))
wb = openpyxl.load_workbook(X, data_only=True)
ws = wb['Estado por instituto']
SIN_CONTACTO = lambda v: re.sub(r'\s*[\(<]?[\w.+-]+@[\w.-]+\.\w+[\)>]?', '', v).strip(' ,;')
MSJ = {}
for r in wb['Comunicaciones'].iter_rows(min_row=6, values_only=True):
    if r[1] and isinstance(r[0], (int, float)) and str(r[5] or '').strip() in ('Por enviar', 'Pospuesto'):
        MSJ.setdefault(str(r[1]).strip(), []).append((SIN_CONTACTO(str(r[2] or '')), str(r[3] or ''), str(r[4] or ''), str(r[5]), str(r[7] or '')))
SEGW = wb['Seguridad por instituto']
CAB = [str(c.value or '') for c in SEGW[5]]
SEGI = {}
for r in SEGW.iter_rows(min_row=6, values_only=True):
    if r[1] and isinstance(r[0], (int, float)):
        SEGI[str(r[1]).strip()] = [(CAB[i], str(r[i] or '')) for i in range(2, len(CAB)) if CAB[i] and CAB[i][0].isdigit()]

def t(v):
    return (v or '').strip() if isinstance(v, str) else ('' if v is None else str(v))

def nivel_acceso(v):
    v = v.lower()
    if 'incorrect' in v and 'correcto (' not in v: return 'mal'
    return 'ok' if v.startswith(('recibido', 'correcto')) else 'falta'

def nivel_servidor(plat, verif):
    p = plat.lower()
    if p.startswith('instalada') or 'lista para instalar' in p or 'requisitos del servidor listos' in p or 'servidor y subdominio listos' in p:
        return 'ok'
    if p.startswith('en espera'): return 'mal'
    return 'falta'

def nivel_sub(v):
    v = v.lower()
    return 'ok' if v.startswith('creado') else ('parcial' if 'confirmar' in v else 'falta')

def nivel_dns(v):
    v = v.lower()
    return 'ok' if v.startswith(('creado y activo', 'activo', 'resuelto')) else 'falta'

def nivel_correo(v, ins):
    v = v.lower()
    if 'recibido completo' in v or ins == 'Lurín': return 'ok'
    if v.startswith(('recibido', 'indicado')): return 'parcial'
    return 'falta'

def nivel_registra(v):
    v = v.lower()
    if v.startswith(('recibido (4', 'no requerido')): return 'ok'
    if v.startswith('recibido'): return 'parcial'
    return 'falta'

def nivel_resp(v):
    v = v.lower()
    if 'solo por ahora' in v: return 'parcial'
    if v.startswith('recibido') or v.startswith('marta'): return 'ok'
    return 'falta'

def fase(plat, n):
    p = plat.lower()
    if p.startswith('instalada'): return ('instalada', 'Instalada')
    if n['Servidor'] == 'mal': return ('proveedor', 'Espera al proveedor')
    if n['Acceso'] != 'ok': return ('acceso', 'Falta el acceso')
    if all(n[k] == 'ok' for k in ('Servidor', 'Subdominio', 'DNS')): return ('lista', 'Lista para instalar')
    return ('instituto', 'Espera al instituto')

filas = []
for r in ws.iter_rows(min_row=6, values_only=True):
    ins = t(r[1])
    if not ins or not isinstance(r[0], (int, float)): continue
    plat, verif = t(r[14]), t(r[3])
    n = {'Acceso': nivel_acceso(t(r[7])), 'Servidor': nivel_servidor(plat, verif), 'Subdominio': nivel_sub(t(r[8])),
         'DNS': nivel_dns(t(r[9])), 'Correo': nivel_correo(t(r[12]), ins), 'REGISTRA': nivel_registra(t(r[10])),
         'Responsable': nivel_resp(t(r[13]))}
    det = {'Acceso': t(r[7]), 'Servidor': plat + ('. ' + verif if verif else ''), 'Subdominio': t(r[8]), 'DNS': t(r[9]),
           'Correo': t(r[12]), 'REGISTRA': t(r[10]), 'Responsable': re.sub(r'\([^)]*@[^)]*\)', '', t(r[13])).strip()}
    filas.append((ins, fase(plat, n), n, det, t(r[16]), t(r[2]), plat))

ORDEN = ['lista', 'instalada', 'instituto', 'proveedor', 'acceso']
filas.sort(key=lambda f: (ORDEN.index(f[1][0]), f[0]))
cuenta = {k: sum(1 for f in filas if f[1][0] == k) for k in ORDEN}
NOM = {'lista': 'Listas para instalar', 'instalada': 'Instaladas', 'instituto': 'Esperan al instituto',
       'proveedor': 'Esperan al proveedor', 'acceso': 'Falta el acceso'}
ICON = {'ok': '✓', 'parcial': '~', 'falta': '·', 'mal': '✕'}
TXT = {'ok': 'listo', 'parcial': 'incompleto', 'falta': 'falta', 'mal': 'bloqueado'}

def nivel_seg(v):
    v = v.lower()
    if v.startswith('verificado'): return 'ok'
    if v.startswith(('programado', 'en elaboración')): return 'parcial'
    return 'falta'

def tarjeta(f):
    ins, (fk, fn), n, det, tareas, hosting, plat = f
    chips = ''.join(
        f'<li class="chip {v}" title="{html.escape(k)}: {html.escape(TXT[v] if PUB else (det[k] or TXT[v]))}"><span aria-hidden="true">{ICON[v]}</span>{html.escape(k)}<span class="sr"> ({TXT[v]})</span></li>'
        for k, v in n.items())
    faltan = [k for k, v in n.items() if v != 'ok']
    resumen = 'Todo listo' if not faltan else 'Falta: ' + ', '.join(faltan)
    filas_det = ''.join(f'<dt>{html.escape(k)}</dt><dd>{html.escape(v or "—")}</dd>' for k, v in det.items())
    tar = html.escape(tareas).replace('\n', '<br>')
    msjs = MSJ.get(ins, [])
    seg = SEGI.get(ins, [])
    nver = sum(1 for _, v in seg if nivel_seg(v) == 'ok')
    marcas = ''
    if msjs: marcas += f'<span class="marca msj">✉ {len(msjs)} por enviar</span>'
    prov = ''
    if fk == 'proveedor':
        pide = re.sub(r'^en espera:\s*', '', plat, flags=re.I)
        prov = f'<p class="prov"><b>Espera al proveedor{"" if PUB else " (" + html.escape(hosting or "hosting") + ")"}:</b> {html.escape(pide)}</p>'
    elif PUB and plat:
        prov = f'<p class="nota">{html.escape(plat)}</p>'
    bloque_msj = ''
    if msjs:
        it = ''
        for k, (dest, asunto, cuerpo, est, nota) in enumerate(msjs):
            mid = f'm-{abs(hash(ins)) % 99999}-{k}'
            it += (f'<div class="msj-item"><p class="msj-meta"><b>Para:</b> {html.escape(dest or "—")}<br><b>Asunto:</b> {html.escape(asunto)}'
                   + (f' <span class="estado-m">{html.escape(est)}</span>' if est != 'Por enviar' else '') + '</p>'
                   f'<pre id="{mid}">{html.escape(SIN_PERSONAL(cuerpo) if PUB else cuerpo)}</pre><button class="copiar" data-c="{mid}">Copiar mensaje</button>'
                   + (f'<p class="nota">{html.escape(nota)}</p>' if nota and not PUB else '') + '</div>')
        bloque_msj = f'<details><summary>Mensajes por enviar ({len(msjs)})</summary>{it}</details>'
    bloque_seg = ''
    if seg and not PUB:
        li = ''.join(f'<li class="chip {nivel_seg(v)}" title="{html.escape(v)}">{html.escape(re.sub(r"^\d+\.\s*", "", m))}</li>' for m, v in seg)
        bloque_seg = (f'<details><summary>Seguridad y pruebas ({nver} de {len(seg)} verificadas)</summary>'
                      f'<ul class="chips">{li}</ul><p class="nota">Verde: verificado. Amarillo: programado o en elaboración. Gris: se verifica tras la instalación.</p></details>')
    return (f'<article class="card" data-fase="{fk}" data-msj="{1 if msjs else 0}" data-nombre="{html.escape(ins.lower())}">'
            f'<header><h3>{html.escape(ins)}</h3><span class="fase {fk}">{fn}</span></header>'
            f'<ul class="chips">{chips}</ul><p class="resumen">{html.escape(resumen)} {marcas}</p>{prov}'
            + ('' if PUB else f'<details><summary>Ver detalle</summary><dl>{filas_det}</dl><h4>Tareas</h4><p class="tareas">{tar}</p></details>')
            + f'{bloque_msj}{bloque_seg}</article>')

secciones = ''
for k in ORDEN:
    grupo = [f for f in filas if f[1][0] == k]
    if grupo:
        secciones += f'<section data-grupo="{k}"><h2>{NOM[k]} <span class="n">{len(grupo)}</span></h2>' + ''.join(tarjeta(f) for f in grupo) + '</section>'

ahora = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
botones = '<button class="on" data-f="todas">Todas <b>%d</b></button>' % len(filas) + ''.join(
    f'<button data-f="{k}">{NOM[k]} <b>{cuenta[k]}</b></button>' for k in ORDEN if cuenta[k]) + f'<button data-f="msj">✉ Con mensajes por enviar <b>{sum(1 for f in filas if MSJ.get(f[0]))}</b></button>'
kpis = ''.join(f'<div class="kpi {k}"><b>{cuenta[k]}</b><span>{NOM[k]}</span></div>' for k in ORDEN if cuenta[k])

page = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">{'<meta name="robots" content="noindex, nofollow">' if PUB else ''}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Plataforma IESTP · Estado por instituto</title>
<style>
:root{{--bg:#f6f7f9;--card:#fff;--tx:#1c2430;--mu:#5b6675;--bd:#e3e6eb;--ok:#1a7f4b;--okb:#e6f4ec;--pa:#8a5a00;--pab:#fff4dc;--fa:#5b6675;--fab:#eef0f3;--ma:#b42318;--mab:#fdecea;--ac:#1f4fbf}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:var(--bg);color:var(--tx)}}
main{{max-width:1100px;margin:0 auto;padding:20px 16px 60px}}
h1{{font-size:22px;margin:0 0 4px}}.sub{{color:var(--mu);margin:0 0 16px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:16px}}
.kpi{{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:10px 12px}}.kpi b{{display:block;font-size:26px}}.kpi span{{color:var(--mu);font-size:13px}}
.kpi.lista b,.fase.lista{{color:var(--ok)}}.kpi.instalada b{{color:var(--ac)}}.kpi.proveedor b,.fase.proveedor{{color:var(--ma)}}.kpi.instituto b,.fase.instituto{{color:var(--pa)}}
.barra{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px;position:sticky;top:0;background:var(--bg);padding:8px 0;z-index:2}}
.barra button{{border:1px solid var(--bd);background:var(--card);border-radius:999px;padding:6px 12px;font:inherit;font-size:13px;cursor:pointer;color:var(--tx)}}
.barra button.on{{background:var(--tx);color:#fff;border-color:var(--tx)}}
.barra input{{flex:1 1 180px;min-width:0;border:1px solid var(--bd);border-radius:999px;padding:6px 12px;font:inherit;font-size:14px}}
h2{{font-size:16px;margin:22px 0 10px}}h2 .n{{color:var(--mu);font-weight:400}}
section{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:10px}}section h2{{grid-column:1/-1}}
.card{{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:12px 14px}}
.card header{{display:flex;justify-content:space-between;gap:8px;align-items:baseline}}.card h3{{font-size:15px;margin:0}}
.fase{{font-size:12px;font-weight:600;white-space:nowrap}}.fase.instalada{{color:var(--ac)}}.fase.acceso{{color:var(--ma)}}
.chips{{list-style:none;padding:0;margin:10px 0 6px;display:flex;flex-wrap:wrap;gap:6px}}
.chip{{font-size:12px;border-radius:6px;padding:3px 8px;display:inline-flex;gap:5px;align-items:center}}
.chip.ok{{background:var(--okb);color:var(--ok)}}.chip.parcial{{background:var(--pab);color:var(--pa)}}.chip.falta{{background:var(--fab);color:var(--fa)}}.chip.mal{{background:var(--mab);color:var(--ma)}}
.resumen{{margin:0;color:var(--mu);font-size:13px}}
details{{margin-top:8px}}summary{{cursor:pointer;color:var(--ac);font-size:13px}}
dl{{display:grid;grid-template-columns:96px 1fr;gap:4px 10px;font-size:13px;margin:8px 0}}dt{{color:var(--mu)}}dd{{margin:0}}
h4{{font-size:13px;margin:8px 0 4px}}.tareas{{font-size:13px;margin:0;color:var(--tx)}}
.leyenda{{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 6px;padding:0;list-style:none}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
.oculto{{display:none}}
.marca{{display:inline-block;font-size:12px;border-radius:6px;padding:1px 7px;margin-left:4px}}.marca.msj{{background:#e8eefc;color:var(--ac)}}
.prov{{font-size:13px;margin:6px 0 0;background:var(--mab);color:var(--ma);border-radius:8px;padding:6px 9px}}
.msj-item{{border-top:1px solid var(--bd);padding-top:8px;margin-top:8px}}.msj-meta{{font-size:13px;margin:0 0 6px}}
pre{{white-space:pre-wrap;font:13px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:var(--bg);border:1px solid var(--bd);border-radius:8px;padding:8px 10px;margin:0 0 6px;max-height:320px;overflow:auto}}
.copiar{{border:1px solid var(--ac);color:var(--ac);background:#fff;border-radius:999px;padding:4px 12px;font:inherit;font-size:13px;cursor:pointer}}
.nota{{font-size:12px;color:var(--mu);margin:6px 0 0}}.estado-m{{font-size:12px;color:var(--pa)}}
</style></head><body><main>
<h1>Plataforma IESTP · Estado por instituto</h1>
<p class="sub">Actualizado el {ahora}. {'Uso interno del equipo: estado de cada instituto y mensajes por enviar.' if PUB else 'Se genera desde el Excel en cada cambio.'}</p>
<div class="kpis">{kpis}</div>
<ul class="leyenda"><li class="chip ok">✓ listo</li><li class="chip parcial">~ incompleto</li><li class="chip falta">· falta</li><li class="chip mal">✕ bloqueado</li></ul>
<div class="barra" role="toolbar" aria-label="Filtrar">{botones}<input type="search" placeholder="Buscar instituto" aria-label="Buscar instituto"></div>
{secciones}
</main>
<script>
const bs=[...document.querySelectorAll('.barra button')],q=document.querySelector('.barra input');let f='todas';
function aplicar(){{const s=q.value.trim().toLowerCase();document.querySelectorAll('.card').forEach(c=>{{c.classList.toggle('oculto',!((f==='todas'||c.dataset.fase===f||(f==='msj'&&c.dataset.msj==='1'))&&(!s||c.dataset.nombre.includes(s))))}});
document.querySelectorAll('section').forEach(x=>x.classList.toggle('oculto',!x.querySelector('.card:not(.oculto)')))}}
bs.forEach(b=>b.onclick=()=>{{bs.forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;aplicar()}});q.oninput=aplicar;
document.querySelectorAll('.copiar').forEach(b=>b.onclick=()=>{{navigator.clipboard.writeText(document.getElementById(b.dataset.c).textContent).then(()=>{{b.textContent='Copiado ✓';setTimeout(()=>b.textContent='Copiar mensaje',1500)}})}});
</script></body></html>'''
open(OUT, 'w', encoding='utf-8').write(page)
print('ok', len(filas), {k: v for k, v in cuenta.items()})
