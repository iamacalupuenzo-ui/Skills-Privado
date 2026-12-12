"""Valida la composición HyperFrames de un video de antes y después.

Uso: python validar_composicion.py <index.html> [--sin-musica]
Cada hallazgo dice archivo, línea, regla y cómo corregirlo. Sale con 1 si hay errores.

Reglas:
  V1 estructura   raíz data-composition-id="main" y su línea de tiempo registrada
  V2 tipografía   frase de entrada (.grande) <= 56 px; títulos de sección (.titulo) <= 36 px
  V3 cierre       #outro solo lleva el logo: sin textos
  V4 música       una pista <audio class="clip"> con src (salvo --sin-musica)
  V5 recursos     todo src local existe; nada se carga desde internet
  V6 marcadores   no quedan {{MARCADORES}} de la plantilla
"""
import re
import sys
from dataclasses import dataclass
from pathlib import Path

LIMITES = {"grande": 56, "titulo": 36}


@dataclass
class Hallazgo:
    regla: str
    linea: int
    mensaje: str
    nivel: str = "ERROR"


def _linea(texto, pos):
    return texto.count("\n", 0, pos) + 1


def validar(ruta, sin_musica=False):
    ruta = Path(ruta)
    html = ruta.read_text(encoding="utf-8")
    h = []
    if 'data-composition-id="main"' not in html or 'window.__timelines["main"]' not in html:
        h.append(Hallazgo("V1", 1, 'Falta la raíz data-composition-id="main" o window.__timelines["main"] = tl. Parte de templates/composicion.html.'))
    for clase, tope in LIMITES.items():
        m = re.search(r"\." + clase + r"\s*\{[^}]*?font-size:\s*(\d+)px", html)
        if not m:
            h.append(Hallazgo("V2", 1, f"No encuentro el tamaño de .{clase}. Define font-size en px (máximo {tope})."))
        elif int(m.group(1)) > tope:
            h.append(Hallazgo("V2", _linea(html, m.start(1)), f".{clase} mide {m.group(1)} px; el máximo es {tope} px. Se ve como cartel, no como video profesional."))
    m = re.search(r'<div id="outro"[^>]*>(.*?)</div>', html, re.S)
    if not m:
        h.append(Hallazgo("V3", 1, 'Falta el cierre <div id="outro"> con el logo.'))
    else:
        interior = m.group(1)
        if re.search(r"<(p|h[1-6]|span)\b", interior) or re.sub(r"<[^>]+>", "", interior).strip():
            h.append(Hallazgo("V3", _linea(html, m.start(1)), "El cierre tiene texto. Se cierra solo con el logo de la empresa."))
        if "<img" not in interior:
            h.append(Hallazgo("V3", _linea(html, m.start(1)), "El cierre no tiene el logo."))
    if not sin_musica:
        audio = re.search(r'<audio\b[^>]*class="clip"[^>]*src="[^"]+"', html) or re.search(r'<audio\b[^>]*src="[^"]+"[^>]*class="clip"', html)
        if not audio:
            h.append(Hallazgo("V4", 1, 'Falta la música: <audio id="musica" class="clip" data-start="0" data-duration="..." src="assets/audio/musica.m4a">. Usa scripts/componer_musica.mjs o pasa --sin-musica si el usuario la descartó.'))
    for m in re.finditer(r'\bsrc="([^"]+)"', html):
        src = m.group(1)
        if src.startswith(("http://", "https://", "//")):
            h.append(Hallazgo("V5", _linea(html, m.start()), f"{src} se carga desde internet. Descárgalo a assets/ para que el render no dependa de la red."))
        elif "{{" not in src and not (ruta.parent / src).exists():
            h.append(Hallazgo("V5", _linea(html, m.start()), f"No existe {src}. Copia el archivo a esa ruta o corrige el src."))
    for m in re.finditer(r"\{\{[A-Z0-9_]+\}\}", html):
        h.append(Hallazgo("V6", _linea(html, m.start()), f"Queda el marcador {m.group(0)} de la plantilla. Reemplázalo por el texto o dato real."))
    return h


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    argv = list(sys.argv[1:] if argv is None else argv)
    sin_musica = "--sin-musica" in argv
    argv = [a for a in argv if a != "--sin-musica"]
    if len(argv) != 1:
        print("Uso: python validar_composicion.py <index.html> [--sin-musica]")
        return 2
    ruta = Path(argv[0])
    if not ruta.exists():
        print(f"No existe {ruta}")
        return 2
    hallazgos = validar(ruta, sin_musica)
    for x in hallazgos:
        print(f"{ruta}:{x.linea} [{x.regla}] {x.nivel}: {x.mensaje}")
    errores = sum(1 for x in hallazgos if x.nivel == "ERROR")
    print(f"Resultado: {'RECHAZADO' if errores else 'APROBADO'} ({errores} errores)")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
