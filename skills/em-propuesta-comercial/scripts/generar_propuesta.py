#!/usr/bin/env python3
"""Genera la propuesta en PDF A4 de 6 páginas y una imagen por página para revisarla.

Uso: py -3 generar_propuesta.py propuesta.json --contacto contacto.json --salida CARPETA
       [--firma firma.png] [--reemplazar]
Requiere pymupdf y Chrome o Edge. Las rutas de imágenes del JSON son relativas al JSON.
"""
import argparse
import base64
import datetime as dt
import html
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from validar_propuesta import numero_visible, validar, vence

PLANTILLAS = Path(__file__).resolve().parent.parent / "templates"
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()


def t(texto):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(str(texto)))


def fecha_larga(d):
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def soles(x):
    return f"S/ {x:,.2f}"


def uri(ruta):
    ruta = Path(ruta)
    tipo = mimetypes.guess_type(ruta.name)[0] or "application/octet-stream"
    return f"data:{tipo};base64,{base64.b64encode(ruta.read_bytes()).decode()}"


def fila(titulo, cuerpo):
    return f'<div class="f"><h3>{t(titulo)}</h3>{cuerpo}</div>'


def lista(items, columnas=False):
    if columnas:
        return '<div class="d">' + "".join(f"<p>{t(i)}</p>" for i in items) + "</div>"
    return '<ul class="l">' + "".join(f"<li>{t(i)}</li>" for i in items) + "</ul>"


def bloque(b, base):
    if "lista" in b:
        cuerpo = lista(b["lista"])
    elif "columnas" in b:
        cuerpo = lista(b["columnas"], True)
    elif "pasos" in b:
        cuerpo = '<div class="pasos">' + "".join(
            f'<p><b>{n}. {t(p["nombre"])}</b>{t(p["texto"])}</p>' for n, p in enumerate(b["pasos"], 1)) + "</div>"
    elif "imagen" in b:
        pie = f'<p class="nota">{t(b["pie"])}</p>' if b.get("pie") else ""
        cuerpo = f'<div><img class="bo" src="{uri(base / b["imagen"])}" alt="">{pie}</div>'
    else:
        cuerpo = f'<p>{t(b.get("texto", ""))}</p>'
    return fila(b["titulo"], cuerpo)


def construir(datos, contacto, base, firma=None):
    cliente = datos["cliente"]["nombre"]
    numero = numero_visible(datos)
    fecha = dt.date.fromisoformat(datos["fecha"])
    logo_enke = uri(PLANTILLAS / "enke-logo.png")
    paginas = []

    portada = datos["portada"]
    marca = (f'<img src="{uri(base / datos["cliente"]["logo"])}" alt="{t(cliente)}" style="height:12mm">'
             if datos["cliente"].get("logo") else f'<span class="cliente">{t(cliente)}</span>')
    foto = (f'<div class="foto" style="background-image:url({uri(base / portada["foto"])});'
            f'background-position:{html.escape(portada.get("foto_posicion", "center"))}"></div>'
            if portada.get("foto") else '<div class="foto sinfoto"></div>')
    corta = f"{fecha.day} {MESES[fecha.month - 1][:3]}. {fecha.year}"
    meta = "".join(f"<p><span>{a}</span><strong>{t(b)}</strong></p>" for a, b in
                   (("Propuesta", f"N.º {numero}"), ("Fecha", corta), ("Preparada para", cliente), ("Preparada por", "enke")))
    paginas.append(f'<section class="h pt"><div class="cab" style="height:12mm;top:14mm">'
                   f'<img src="{logo_enke}" alt="enke" style="height:9mm">{marca}</div>{foto}'
                   f'<div class="az"><h1>{t(portada["titulo"])}</h1><p class="s">{t(portada["subtitulo"])}</p>'
                   f'<div class="m">{meta}</div></div></section>')

    def pagina(n, etiqueta, titulo, intro, cuerpo):
        paginas.append(f'<section class="h"><div class="cab"><img src="{logo_enke}" alt="enke"><span>{etiqueta}</span></div>'
                       f'<div class="c"><h2>{t(titulo)}</h2><p class="in">{t(intro)}</p>{cuerpo}</div>'
                       f'<div class="pie"><span>Propuesta N.º {numero} para {t(cliente)}</span><span>{n} de 6</span></div></section>')

    p = datos["propuesta"]
    pagina(2, "La propuesta", p["titulo"], p["intro"], "".join(bloque(b, base) for b in p["bloques"]))

    a = datos["alcance"]
    pagina(3, "Alcance", a.get("titulo", "Qué incluye el proyecto"), a["intro"],
           "".join(bloque(b, base) for b in a["bloques"]) + fila("No incluye", lista(a["no_incluye"], True)))

    e = datos["etapas"]
    filas = "".join(
        fila(f'{n}. {x["nombre"]}', f'<div class="d"><p>{t(x["actividad"])}</p><p><b>Resultado</b><br>{t(x["resultado"])}</p></div>')
        for n, x in enumerate(e["lista"], 1))
    filas += fila("Plazo", f"<p>{t(e['plazo'])} desde que recibimos el adelanto, los accesos, el contenido "
                           "y las cuentas necesarias activas.</p>")
    if e.get("necesitamos"):
        filas += fila("Qué necesitamos", lista(e["necesitamos"], True))
    pagina(4, "Etapas", e.get("titulo", "Cómo trabajaremos"), e["intro"], filas)

    inv = datos["inversion"]
    total = round(float(inv["total"]), 2)
    mitad = round(total / 2, 2)
    tabla = "<table><tr><th>Concepto</th><th>Detalle</th></tr>" + "".join(
        f"<tr><td>{t(c)}</td><td>Incluido</td></tr>" for c in inv["conceptos"]) + "</table>"
    cuerpo = tabla + f'<div class="tot"><span>Total</span><strong>{soles(total)}</strong></div>'
    cuerpo += fila("Forma de pago", f'<div class="d"><p><b>50 % al iniciar</b><br>{soles(mitad)}</p>'
                                    f'<p><b>50 % al entregar</b><br>{soles(total - mitad)}</p></div>')
    cuerpo += fila("Comprobante", "<p>Recibo por honorarios electrónico por cada pago.</p>")
    cuerpo += "".join(bloque(b, base) for b in inv.get("bloques", []))
    pagina(5, "Inversión", "Inversión", inv.get("intro", "Un precio cerrado por todo el alcance descrito en esta propuesta."), cuerpo)

    c = datos["condiciones"]
    rondas = "una ronda" if c["ajustes"] == 1 else f"{c['ajustes']} rondas"
    limite = vence(fecha, 3, c.get("feriados_extra", []))
    cuerpo = fila("Ajustes", f"<p>El precio incluye {rondas} de ajustes. Los pedidos fuera del alcance se cotizan "
                             "aparte y se hacen solo con aprobación previa.</p>")
    cuerpo += fila("Cuentas y accesos", "<p>" + t(c.get("cuentas",
                   f"Las cuentas del proyecto y lo que se cobre en ellas pertenecen a {cliente}. Los accesos se usan "
                   "solo para este proyecto y se retiran al terminar el soporte.")) + "</p>")
    cuerpo += fila("Propiedad", "<p>" + t(c.get("propiedad",
                   f"Con el pago final, las páginas y los diseños creados para el proyecto pasan a ser de {cliente}.")) + "</p>")
    cuerpo += "".join(bloque(b, base) for b in c.get("bloques", []))
    cuerpo += fila("Validez", f"<p>Esta propuesta es válida por 3 días hábiles, hasta el {fecha_larga(limite)}.</p>")
    cuerpo += fila("Contacto", f"<p><b>{t(contacto['nombre'])}</b>, {t(contacto['cargo'])}<br>"
                               f"WhatsApp: {t(contacto['whatsapp'])}<br>Correo: {t(contacto['correo'])}</p>")
    if firma:
        ap = datos["aprobacion"]
        firma_img = f'<img class="fm" src="{uri(firma)}" alt="Firma">'
        nombre = f"<i>{t(contacto['nombre'])}, {t(contacto['cargo'])}</i>"
        cuando = f"<i>{fecha_larga(dt.date.fromisoformat(ap['fecha']))}</i>"
    else:
        firma_img = nombre = cuando = ""
    cuerpo += (f'<div class="f" style="display:block"><p>Con la firma de ambas partes, se aprueba la propuesta N.º {numero} '
               f'por <b>{soles(total)}</b>.</p><div class="fi"><div><h3>Por {t(cliente)}</h3><p>Firma</p>'
               '<p>Nombre y cargo</p><p style="padding-bottom:0">Fecha</p></div>'
               f'<div><h3>Por enke</h3><p>{firma_img}Firma</p><p>{nombre}Nombre y cargo</p>'
               f'<p style="padding-bottom:0">{cuando}Fecha</p></div></div></div>')
    pagina(6, "Aprobación", "Condiciones y aprobación", "Lo que ambas partes acordamos antes de empezar.", cuerpo)

    doc = (PLANTILLAS / "propuesta.html").read_text(encoding="utf-8")
    valores = {"TITULO_DOC": t(f"Propuesta {numero} para {cliente} | enke"),
               "FUENTE": base64.b64encode((PLANTILLAS / "instrument-sans.ttf").read_bytes()).decode(),
               "OJITOS": uri(PLANTILLAS / "enke-ojitos-blancos.png"), "PAGINAS": "\n".join(paginas)}
    return re.sub(r"@@([A-Z_]+)@@", lambda m: valores[m.group(1)], doc)


def navegador():
    rutas = [os.environ.get("CHROME"), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    rutas += [shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser")]
    for r in rutas:
        if r and Path(r).exists():
            return r
    raise SystemExit("ERROR no se encontró Chrome ni Edge; define la variable CHROME")


def exportar(fuente_html, pdf):
    """Imprime con Chrome y devuelve las páginas cuyo contenido no entra."""
    import pymupdf
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        base = [navegador(), "--headless=new", "--disable-gpu", f"--user-data-dir={perfil}",
                "--virtual-time-budget=5000"]
        url = fuente_html.resolve().as_uri()
        dom = subprocess.run(base + ["--dump-dom", url], capture_output=True, timeout=90).stdout.decode("utf-8", "replace")
        m = re.search(r'data-desborde="\[([\d,]*)\]"', dom)
        if not m:
            raise SystemExit("ERROR no se pudo medir el desborde de las páginas")
        subprocess.run(base + ["--no-pdf-header-footer", f"--print-to-pdf={pdf.resolve()}", url],
                       capture_output=True, timeout=90)
    if not pdf.exists():
        raise SystemExit("ERROR Chrome no generó el PDF")
    with pymupdf.open(pdf) as doc:
        if len(doc) != 6:
            raise SystemExit(f"ERROR el PDF tiene {len(doc)} páginas; deben ser 6")
    return [int(x) for x in m.group(1).split(",") if x]


def vistas(pdf, carpeta):
    import pymupdf
    carpeta.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(pdf) as doc:
        for i, pagina in enumerate(doc, 1):
            pagina.get_pixmap(dpi=110).save(str(carpeta / f"pagina-{i}.png"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("datos", type=Path)
    ap.add_argument("--contacto", type=Path, required=True)
    ap.add_argument("--salida", type=Path, required=True)
    ap.add_argument("--firma", type=Path)
    ap.add_argument("--reemplazar", action="store_true", help="solo para borradores que no se enviaron")
    args = ap.parse_args(argv)

    datos = json.loads(args.datos.read_text(encoding="utf-8"))
    errores, avisos = validar(datos)
    contacto = json.loads(args.contacto.read_text(encoding="utf-8"))
    errores += [f"contacto: falta «{k}»" for k in ("nombre", "cargo", "whatsapp", "correo") if not contacto.get(k)]
    if args.firma and not datos.get("aprobacion"):
        errores.append("no se firma sin «aprobacion»: Enzo debe aprobar el monto primero")
    if args.firma and not args.firma.is_file():
        errores.append(f"no existe la firma {args.firma}")
    for a in avisos:
        print("AVISO", a)
    if errores:
        for e in errores:
            print("ERROR", e)
        return 1

    cliente = re.sub(r'[<>:"/\\|?*]', "", datos["cliente"]["nombre"]).strip()
    numero = numero_visible(datos)
    nombre = f"Propuesta enke para {cliente} - {numero}" + (" - firmada" if args.firma else "")
    args.salida.mkdir(parents=True, exist_ok=True)
    pdf = args.salida / f"{nombre}.pdf"
    if pdf.exists() and not args.reemplazar:
        print(f"ERROR ya existe {pdf}; sube «version» (o usa --reemplazar si nunca se envió)")
        return 1
    fuente = args.salida / f"{nombre}.html"
    fuente.write_text(construir(datos, contacto, args.datos.resolve().parent, args.firma), encoding="utf-8")
    desborde = exportar(fuente, pdf)
    revision = args.salida / f"revision-{numero}{'-firmada' if args.firma else ''}"
    vistas(pdf, revision)
    print(f"PDF {pdf}\nRevisa cada imagen en {revision}")
    if desborde:
        print(f"ERROR el contenido no entra en las páginas {desborde}: acorta el texto y vuelve a generar")
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
