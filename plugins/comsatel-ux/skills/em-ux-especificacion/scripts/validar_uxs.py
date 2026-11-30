#!/usr/bin/env python3
"""Valida la forma de una o más UXS (UX Design Specification) de la KB.

Uso: python validar_uxs.py <UXS-NNN-*.md> [...]

Errores (código 1): frontmatter ilegible, id distinto del archivo, `type` distinto, sin etiqueta
dsp-NNN, status `approved` o `verified`, `accepted` sin validación humana registrada, secciones
1 a 8 que faltan, sección 2 sin pantallas, sección 6 sin Desarrollo o QA, o un veredicto que no es
READY, CONDITIONAL ni NOT READY.
Avisos: sin la fila de la exploración en la sección 6 (UXS antiguas), un CONDITIONAL sin razón, una
decisión llamada DD y `generated.by` de otro generador.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Falta PyYAML: pip install pyyaml")

SECCIONES = {
    1: r"Alcance",
    2: r"Artefactos",
    3: r"(Resultado de la )?auditor[ií]a",
    4: r"Matriz",
    5: r"Preguntas abiertas",
    6: r"Preparaci[oó]n por consumidor",
    7: r"Registro de orquestaci[oó]n",
    8: r"Validaci[oó]n humana",
}
VEREDICTO = re.compile(r"\*{0,2}(READY|CONDITIONAL|NOT READY)\b")
EXPLORACION = re.compile(r"^(Claude Design \(exploraci[oó]n visual\)|Exploraci[oó]n en baja fidelidad)", re.I)


def leer(texto: str):
    texto = texto.replace("\r\n", "\n")
    if not texto.startswith("---\n"):
        return None
    fin = texto.find("\n---", 4)
    if fin < 0:
        return None
    try:
        datos = yaml.safe_load(texto[4:fin])
    except yaml.YAMLError:
        return None
    return (datos, texto[fin + 4:]) if isinstance(datos, dict) else None


def secciones(cuerpo: str) -> dict[int, str]:
    partes: dict[int, str] = {}
    marcas = list(re.finditer(r"^## +(\d)\. +(.+)$", cuerpo, flags=re.M))
    for i, m in enumerate(marcas):
        fin = marcas[i + 1].start() if i + 1 < len(marcas) else len(cuerpo)
        numero = int(m.group(1))
        if numero in SECCIONES and re.search(SECCIONES[numero], m.group(2), flags=re.I):
            partes[numero] = cuerpo[m.end():fin]
    return partes


def filas(texto: str) -> list[list[str]]:
    """Filas de la primera tabla del texto, sin el encabezado."""
    resultado: list[list[str]] = []
    en_tabla = False
    for linea in texto.splitlines():
        if linea.startswith("|"):
            en_tabla = True
            if not re.match(r"^\|\s*:?-", linea):
                resultado.append([c.strip() for c in linea.strip().strip("|").split("|")])
        elif en_tabla:
            break
    return resultado[1:]


def validar(ruta: Path) -> tuple[list[str], list[str]]:
    errores: list[str] = []
    avisos: list[str] = []
    leido = leer(ruta.read_text(encoding="utf-8"))
    if leido is None:
        return ["sin frontmatter legible"], []
    datos, cuerpo = leido

    m = re.match(r"^(UXS-\d{3})(?:-|$)", ruta.stem)
    esperado = m.group(1) if m else ruta.stem
    if str(datos.get("id") or "") != esperado:
        errores.append(f"id `{datos.get('id')}` no coincide con el archivo ({esperado})")
    if datos.get("type") != "UX Design Specification":
        errores.append("`type` debe ser `UX Design Specification`")
    tags = [str(t) for t in (datos.get("tags") or [])]
    if not any(re.fullmatch(r"dsp-\d{3}", t) for t in tags):
        errores.append("falta la etiqueta `dsp-NNN` en tags (B7)")
    estado = str(datos.get("status") or "")
    if estado in ("approved", "verified"):
        errores.append(f"`status: {estado}`: la UXS nace en draft; la validación se registra en la sección 8 (B6)")
    gen = datos.get("generated") or {}
    if isinstance(gen, dict) and gen.get("by") and not str(gen["by"]).startswith(("em-ux-especificacion", "ux-context-builder", "ux-ui-orchestrator", "em-orquestador-ux")):
        avisos.append(f"`generated.by` de otro generador: {gen['by']}")

    partes = secciones(cuerpo)
    for numero, patron in SECCIONES.items():
        if numero not in partes:
            errores.append(f"falta la sección `## {numero}.` ({patron.replace('[oó]', 'o').replace('[ií]', 'i')})")

    if 2 in partes and not re.search(r"SCR-\d{3}", partes[2]):
        errores.append("la sección 2 no lista ninguna pantalla (Screen) (B2)")

    if 6 in partes:
        consumidores = {f[0]: f for f in filas(partes[6]) if f}
        for nombre in ("Desarrollo", "QA"):
            if nombre not in consumidores:
                errores.append(f"la sección 6 no tiene la fila de {nombre}")
        if not any(EXPLORACION.match(c) for c in consumidores):
            avisos.append("la sección 6 no tiene la fila de la exploración en baja fidelidad")
        for nombre, f in consumidores.items():
            if len(f) < 3 or not VEREDICTO.search(f[1]):
                errores.append(f"veredicto de «{nombre}» no es READY, CONDITIONAL ni NOT READY (B8)")
            elif "CONDITIONAL" in f[1] and len(f[2]) < 30:
                avisos.append(f"CONDITIONAL de «{nombre}» sin razón suficiente (B8)")

    if estado == "accepted" and 8 in partes:
        val = partes[8]
        if re.search(r"Estado:\*\*\s*Pendiente", val) or re.search(r"Fecha:\*\*\s*—", val):
            errores.append("`accepted` con la validación humana pendiente en la sección 8 (B6)")

    if re.search(r"\bDD-\d{3}\b|\(DD\)", cuerpo):
        avisos.append("decisión llamada DD: en la KB es DEC")
    return errores, avisos


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    total = 0
    for arg in argv:
        ruta = Path(arg)
        errores, avisos = validar(ruta)
        print(f"[{'ERROR' if errores else 'AVISO' if avisos else 'OK'}] {ruta.name}")
        for e in errores:
            print(f"  error: {e}")
        for a in avisos:
            print(f"  aviso: {a}")
        total += len(errores)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
