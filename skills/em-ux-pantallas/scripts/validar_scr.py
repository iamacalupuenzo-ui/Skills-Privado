#!/usr/bin/env python3
"""Valida la forma de una o más especificaciones de pantalla (SCR) de la KB.

Uso: python validar_scr.py <SCR-NNN-*.md> [...]

Errores (código 1): frontmatter ilegible, id distinto del archivo, `type` distinto de Screen,
status aprobado por su cuenta, sin etiqueta dsp-NNN, pantalla sin id, flow, requirements o
accesibilidad WCAG-2.2-AA, estados base que faltan (ni presentes ni `-no-aplica`), valores sueltos
en `tokens` (hex, rgb, px), referencias a herramientas externas, `research` incoherente, pantalla sin su
sección en el cuerpo, `[PENDIENTE]` sin el ID de su pregunta y colores hex sueltos.
Avisos: lo que las SCR antiguas no tienen (responsive, components, keyboard-nav, research,
En 30 segundos, Inventario del Design System, Historial) y valores en px.

Lo que cruza archivos (el FLW lista la pantalla, la INV y la DEC existen y la citan) lo revisa
`audit_ux.py --compuerta G3` de em-orquestador-ux.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Falta PyYAML: pip install pyyaml")

ID_ARCHIVO = re.compile(r"^(SCR-\d{3}(?:-\d{3})?)(?:-|$)")
ID_PANTALLA = re.compile(r"^SCR-\d{3}$")
ID_FLUJO = re.compile(r"^FLW-\d{3}$")
ESTADOS_BASE = ("default", "loading", "empty", "error", "disabled")
SIEMPRE = ("default", "error")
STATUS_HUMANOS = {"approved", "verified", "aprobado", "validado"}
EXTERNAS = {"project_ref", "artifact_ref", "stitch", "stitch_ref", "figma", "figma_ref", "figma_node", "node_id"}
CAMPOS_PANTALLA = ("flow", "requirements", "required_states", "responsive", "a11y_requirements", "components", "tokens")
# Tres dígitos solo con alguna letra: «#272» es un issue, no un color.
HEX = re.compile(r"(?<![\w&/-])#[0-9A-Fa-f]{6}\b|(?<![\w&/-])#(?=[0-9]*[A-Fa-f])[0-9A-Fa-f]{3}\b")
TOKEN_ID = re.compile(r"^TKN-[A-Z]+-\d{3}$")
VALOR_SUELTO = re.compile(r"^#|rgba?\(|hsla?\(|^\d|px$|rem$")
PX = re.compile(r"\b\d+(?:\.\d+)?\s?px\b")
PENDIENTE_SIN_ID = re.compile(r"\[PENDIENTE\]")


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
    if not isinstance(datos, dict):
        return None
    return datos, texto[fin + 4:]


def sin_codigo(cuerpo: str) -> str:
    cuerpo = re.sub(r"```.*?```", "", cuerpo, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", cuerpo)


def lista(valor) -> list[str]:
    if valor is None:
        return []
    if isinstance(valor, (list, tuple)):
        return [str(x).strip() for x in valor if x is not None]
    return [str(valor).strip()]


def pantallas(datos: dict) -> list[dict]:
    if isinstance(datos.get("screens"), list):
        return [p for p in datos["screens"] if isinstance(p, dict)]
    # Una sola pantalla con sus campos en la raíz.
    return [{"id": datos.get("id"), **{k: datos.get(k) for k in CAMPOS_PANTALLA}}]


def revisar_pantalla(p: dict, errores: list[str], avisos: list[str]) -> None:
    pid = str(p.get("id") or "").strip()
    nombre = pid or "pantalla sin id"
    if not ID_PANTALLA.match(pid):
        errores.append(f"{nombre}: `id` debe ser SCR-NNN")
    flujos = lista(p.get("flow"))
    if not flujos or not all(ID_FLUJO.match(f) for f in flujos):
        errores.append(f"{nombre}: `flow` debe ser FLW-NNN (B2)")
    if not lista(p.get("requirements")):
        errores.append(f"{nombre}: `requirements` vacío")

    estados = lista(p.get("required_states"))
    if not estados:
        errores.append(f"{nombre}: `required_states` vacío (B3)")
    else:
        for base in ESTADOS_BASE:
            presente = base in estados or any(e.startswith(base + "-") or e.startswith(base + " ") for e in estados)
            if base in SIEMPRE and base not in estados and not any(e.startswith(base) for e in estados):
                errores.append(f"{nombre}: falta el estado `{base}` (B3)")
            elif not presente:
                errores.append(f"{nombre}: falta `{base}` o `{base}-no-aplica` (B3)")

    a11y = lista(p.get("a11y_requirements"))
    if not any(x.upper().replace(" ", "-") in ("WCAG-2.2-AA", "WCAG-22-AA") for x in a11y):
        errores.append(f"{nombre}: `a11y_requirements` sin WCAG-2.2-AA (B4)")
    elif "keyboard-nav" not in a11y:
        avisos.append(f"{nombre}: `a11y_requirements` sin keyboard-nav (B4)")

    tokens = lista(p.get("tokens"))
    sueltos = [t for t in tokens if VALOR_SUELTO.search(t)]
    if sueltos:
        errores.append(f"{nombre}: valores sueltos en `tokens`: {', '.join(sueltos)} (B5)")
    otros = [t for t in tokens if t not in sueltos and not t.startswith("--") and not TOKEN_ID.match(t)]
    if otros:
        avisos.append(f"{nombre}: tokens sin nombre del sistema (`--…` o TKN-…): {', '.join(otros)}")
    if not lista(p.get("responsive")):
        avisos.append(f"{nombre}: sin `responsive`")
    if not lista(p.get("components")):
        avisos.append(f"{nombre}: sin `components`")


def revisar_research(datos: dict, errores: list[str], avisos: list[str]) -> None:
    r = datos.get("research")
    if not isinstance(r, dict):
        avisos.append("sin `research` (la compuerta G3 lo exige; B8)")
        return
    motivo = str(r.get("motivo") or "").strip()
    inv = str(r.get("investigation") or "").strip()
    dec = str(r.get("decision") or "").strip()
    if not inv:
        errores.append("`research.investigation` vacío: INV-NNN o no-aplica con motivo (B8)")
    elif inv == "no-aplica" and len(motivo) < 20:
        errores.append("`research.investigation: no-aplica` sin `motivo` de una frase (B8)")
    elif inv != "no-aplica" and not re.match(r"^INV-\d{3}", inv):
        errores.append(f"`research.investigation` no es INV-NNN: {inv}")
    if not dec or dec == "no-aplica":
        errores.append("`research.decision` debe ser DEC-NNN; no admite no-aplica (B8)")
    elif not re.match(r"^DEC-\d{3}", dec):
        errores.append(f"`research.decision` no es DEC-NNN: {dec}")
    if r.get("decision_reused") is True and len(motivo) < 20:
        errores.append("`decision_reused: true` sin `motivo` (B8)")


# El prototipo aprobado en Figma vive en validation.figma, en la raíz o dentro de screens[i]
# (em-ux-entrega-a-desarrollo/references/prototipo-aprobado.md): es la única excepción a B7.
RUTAS_FIGMA = ("validation.", "screens.validation.")


def externas(valor, ruta: str = "") -> list[str]:
    encontradas: list[str] = []
    if isinstance(valor, dict):
        for k, v in valor.items():
            if str(k).lower() == "figma" and ruta in RUTAS_FIGMA:
                continue
            if str(k).lower() in EXTERNAS:
                encontradas.append(f"{ruta}{k}")
            encontradas += externas(v, f"{ruta}{k}.")
    elif isinstance(valor, list):
        for v in valor:
            encontradas += externas(v, ruta)
    return encontradas


def validar(ruta: Path) -> tuple[list[str], list[str]]:
    errores: list[str] = []
    avisos: list[str] = []
    leido = leer(ruta.read_text(encoding="utf-8"))
    if leido is None:
        return ["sin frontmatter legible"], []
    datos, cuerpo = leido

    m = ID_ARCHIVO.match(ruta.stem)
    esperado = m.group(1) if m else ruta.stem
    sid = str(datos.get("id") or "").strip()
    if not sid and isinstance(datos.get("screens"), list):
        avisos.append(f"sin `id` en la raíz (se espera `{esperado}`)")
    elif sid != esperado:
        errores.append(f"id `{sid}` no coincide con el archivo ({esperado})")
    if datos.get("type") != "Screen":
        errores.append("`type` debe ser `Screen`")
    if str(datos.get("status", "")).lower() in STATUS_HUMANOS:
        errores.append("`status` aprobado sin la prueba de Enzo: debe quedar en draft (B10)")
    if not any(re.fullmatch(r"dsp-\d{3}", t) for t in lista(datos.get("tags"))):
        errores.append("falta la etiqueta `dsp-NNN` en tags (B10)")
    for ext in externas(datos):
        errores.append(f"referencia externa en el frontmatter: `{ext}` (solo se admite en validation.figma; B7)")

    lista_pantallas = pantallas(datos)
    for p in lista_pantallas:
        revisar_pantalla(p, errores, avisos)
    revisar_research(datos, errores, avisos)

    titulos = re.findall(r"^#{1,4} +(.+)$", cuerpo, flags=re.M)
    for p in lista_pantallas:
        pid = str(p.get("id") or "")
        if pid and not any(t.strip().startswith(pid) for t in titulos):
            errores.append(f"{pid}: sin su sección en el cuerpo (un encabezado con su ID)")
    for nombre, patron in {
        "En 30 segundos": r"En 30 segundos",
        "Inventario del Design System": r"Inventario del Design System|Inventario del DS",
        "Historial": r"Historial",
    }.items():
        if not any(re.search(patron, t, flags=re.I) for t in titulos):
            avisos.append(f"falta la sección «{nombre}»")

    limpio = sin_codigo(cuerpo)
    if PENDIENTE_SIN_ID.search(limpio):
        errores.append("`[PENDIENTE]` sin el ID de su pregunta: usar `[PENDIENTE: UXR-NNN-Qn]` (B9)")
    hexes = sorted(set(HEX.findall(limpio)))
    if hexes:
        errores.append(f"colores hex sueltos: {', '.join(hexes)} (B5)")
    if PX.search(limpio):
        avisos.append("valores en px en el cuerpo: preferir el token o la descripción (B5)")
    return errores, avisos


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    total = 0
    for arg in argv:
        ruta = Path(arg)
        errores, avisos = validar(ruta)
        estado = "ERROR" if errores else ("AVISO" if avisos else "OK")
        print(f"[{estado}] {ruta.name}")
        for e in errores:
            print(f"  error: {e}")
        for a in avisos:
            print(f"  aviso: {a}")
        total += len(errores)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
