"""Valida la lista de trabajo de un sitio de Framer.

Uso: python validar_lista.py <lista-de-trabajo.md>
Cada hallazgo dice archivo, línea, regla y cómo corregirlo. Sale con 1 si hay errores.

Reglas:
  L1 título        empieza con «# Lista de trabajo: <sitio>»
  L2 publicación   dice que nada se publica sin pedido del responsable
  L3 alcance       tiene la sección «## Alcance acordado» con al menos un punto
  L4 tareas        hay al menos una tarea «- [ ]» o «- [x]»
  L5 fechas        las fechas van como AAAA-MM-DD, no DD/MM/AAAA
  L6 marcadores    no quedan {{MARCADORES}} de la plantilla
  L7 viñetas       aviso: viñeta sin casilla fuera de Alcance y Observaciones
"""
import re
import sys
from dataclasses import dataclass
from pathlib import Path

LIBRES = ("alcance acordado", "observaciones")


@dataclass
class Hallazgo:
    regla: str
    linea: int
    mensaje: str
    nivel: str = "ERROR"


def validar(ruta):
    lineas = Path(ruta).read_text(encoding="utf-8").splitlines()
    h = []
    if not lineas or not re.match(r"^# Lista de trabajo: \S", lineas[0]):
        h.append(Hallazgo("L1", 1, "La primera línea debe ser «# Lista de trabajo: <sitio>»."))
    if not any(re.search(r"nada se publica", l, re.I) for l in lineas):
        h.append(Hallazgo("L2", 1, "Falta la línea «Nada se publica sin que <responsable> lo pida». Publicar en Framer va directo a producción."))
    seccion, alcance, inicio_alcance, tareas, libre = "", 0, None, 0, False
    for i, l in enumerate(lineas, 1):
        if l.startswith("## "):
            seccion = l[3:].strip().lower()
            if seccion.startswith("alcance acordado"):
                inicio_alcance = i
            continue
        if seccion.startswith("alcance acordado") and l.startswith("- "):
            alcance += 1
        if re.match(r"^- \[[ xX]\] \S", l):
            tareas += 1
            libre = False
        elif l.startswith("- "):
            # Viñetas sin casilla permitidas: en Alcance/Observaciones o bajo una línea que termina en «:».
            if not (seccion.startswith(LIBRES) or libre):
                h.append(Hallazgo("L7", i, "Viñeta sin casilla: si es una tarea, escríbela «- [ ] …».", "AVISO"))
        else:
            libre = l.rstrip().endswith(":") or (libre and not l.strip())
        for m in re.finditer(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b", l):
            h.append(Hallazgo("L5", i, f"Fecha «{m.group(0)}»: escríbela como AAAA-MM-DD."))
        for m in re.finditer(r"\{\{[^}]+\}\}", l):
            h.append(Hallazgo("L6", i, f"Queda el marcador {m.group(0)} de la plantilla."))
    if inicio_alcance is None:
        h.append(Hallazgo("L3", 1, "Falta «## Alcance acordado»: qué se rediseña y qué solo se corrige o traduce."))
    elif alcance == 0:
        h.append(Hallazgo("L3", inicio_alcance, "La sección «Alcance acordado» está vacía."))
    if tareas == 0:
        h.append(Hallazgo("L4", 1, "No hay tareas con casilla «- [ ]» o «- [x]»."))
    return h


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) != 1:
        print("Uso: python validar_lista.py <lista-de-trabajo.md>")
        return 2
    ruta = Path(argv[0])
    if not ruta.exists():
        print(f"No existe {ruta}")
        return 2
    hallazgos = validar(ruta)
    for x in hallazgos:
        print(f"{ruta}:{x.linea} [{x.regla}] {x.nivel}: {x.mensaje}")
    errores = sum(1 for x in hallazgos if x.nivel == "ERROR")
    print(f"Resultado: {'RECHAZADO' if errores else 'APROBADO'} ({errores} errores)")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
