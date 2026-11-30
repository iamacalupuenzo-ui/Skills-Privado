#!/usr/bin/env python3
"""Valida la forma de una o más exploraciones (Intent Brief, IB) de la KB.

Uso: python validar_ib.py [--kb <raíz de la KB>] <IB-NNN-*.md> [...]

Sin --kb, la raíz es la carpeta que contiene `design/` por encima del archivo; si no se encuentra,
no se comprueba que las capturas existan (aviso).

Errores (código 1): frontmatter ilegible, id distinto del archivo, `type` distinto de Intent
Brief, sin etiqueta dsp-NNN, `flow` o `screens` ausentes o mal formados, estado desconocido,
`accepted` sin `approved_by`, `approved_on` o capturas, capturas que no existen, `[PENDIENTE]`
sin ID y colores hex sueltos.
Avisos: sin `captures` antes de aceptar (la compuerta G4 lo exigirá), sin `tool`, secciones que
faltan, una decisión llamada DD y valores en px.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Falta PyYAML: pip install pyyaml")

ID_ARCHIVO = re.compile(r"^(IB-\d{3})(?:-|$)")
ESTADOS = {"draft", "in_review", "in_construction", "accepted", "validated"}
ACEPTADOS = {"accepted", "validated"}
SECCIONES = {
    "En 30 segundos": r"En 30 segundos",
    "Intención": r"Intenci[oó]n|Para qu[eé] sirve",
    "Lo que validó": r"Lo que valid[oó]",
    "Brechas": r"Brechas",
    "Capturas": r"Capturas",
    "Validación humana": r"Validaci[oó]n humana",
}
HEX = re.compile(r"(?<![\w&/-])#[0-9A-Fa-f]{6}\b|(?<![\w&/-])#(?=[0-9]*[A-Fa-f])[0-9A-Fa-f]{3}\b")
PX = re.compile(r"\b\d+(?:\.\d+)?\s?px\b")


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


def lista(valor) -> list[str]:
    if valor is None:
        return []
    if isinstance(valor, (list, tuple)):
        return [str(x).strip() for x in valor if x is not None]
    return [str(valor).strip()]


def sin_codigo(cuerpo: str) -> str:
    cuerpo = re.sub(r"```.*?```", "", cuerpo, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", cuerpo)


def raiz_kb(ruta: Path) -> Path | None:
    for padre in ruta.resolve().parents:
        if (padre / "design").is_dir():
            return padre
    return None


def validar(ruta: Path, kb: Path | None = None) -> tuple[list[str], list[str]]:
    errores: list[str] = []
    avisos: list[str] = []
    leido = leer(ruta.read_text(encoding="utf-8"))
    if leido is None:
        return ["sin frontmatter legible"], []
    datos, cuerpo = leido

    m = ID_ARCHIVO.match(ruta.stem)
    esperado = m.group(1) if m else ruta.stem
    if str(datos.get("id") or "") != esperado:
        errores.append(f"id `{datos.get('id')}` no coincide con el archivo ({esperado})")
    if datos.get("type") != "Intent Brief":
        errores.append("`type` debe ser `Intent Brief`")
    if not any(re.fullmatch(r"dsp-\d{3}", t) for t in lista(datos.get("tags"))):
        errores.append("falta la etiqueta `dsp-NNN` en tags (B10)")

    flujos = lista(datos.get("flow")) + lista(datos.get("flows"))
    if not flujos or not all(re.fullmatch(r"FLW-\d{3}", f) for f in flujos):
        errores.append("`flow` debe ser FLW-NNN (B2)")
    pantallas = lista(datos.get("screens"))
    if not pantallas or not all(re.fullmatch(r"SCR-\d{3}", s) for s in pantallas):
        errores.append("`screens` debe listar SCR-NNN (B2)")
    if not datos.get("tool"):
        avisos.append("sin `tool` (Claude Design, código u otra)")

    estado = str(datos.get("status") or "")
    if estado not in ESTADOS:
        errores.append(f"`status` desconocido: `{estado}` ({', '.join(sorted(ESTADOS))})")
    capturas = lista(datos.get("captures"))
    if estado in ACEPTADOS:
        if not datos.get("approved_by") or not datos.get("approved_on"):
            errores.append("`accepted` sin `approved_by` y `approved_on` de Enzo (B8)")
        if not capturas:
            errores.append("`accepted` sin `captures` (compuerta G4; B7)")
    elif not capturas:
        avisos.append("sin `captures`: la compuerta G4 lo exige (B7)")

    raiz = kb or raiz_kb(ruta)
    if capturas:
        if raiz is None:
            avisos.append("no se encontró la raíz de la KB: no se comprobó que las capturas existan")
        else:
            for c in capturas:
                if not (raiz / c).is_file():
                    errores.append(f"captura que no existe en la KB: {c} (B7)")

    titulos = re.findall(r"^#{1,4} +(.+)$", cuerpo, flags=re.M)
    for nombre, patron in SECCIONES.items():
        if not any(re.search(patron, t, flags=re.I) for t in titulos):
            avisos.append(f"falta la sección «{nombre}»")

    limpio = sin_codigo(cuerpo)
    if re.search(r"\[PENDIENTE\]", limpio):
        errores.append("`[PENDIENTE]` sin el ID de su pregunta (B5)")
    hexes = sorted(set(HEX.findall(limpio)))
    if hexes:
        errores.append(f"colores hex sueltos: {', '.join(hexes)} (B4)")
    if re.search(r"\bDD-\d{3}", limpio):
        avisos.append("decisión llamada DD: en la KB es DEC")
    if PX.search(limpio):
        avisos.append("valores en px en el cuerpo")
    return errores, avisos


def main(argv: list[str]) -> int:
    kb = None
    if argv[:1] == ["--kb"] and len(argv) > 1:
        kb, argv = Path(argv[1]), argv[2:]
    if not argv:
        print(__doc__)
        return 2
    total = 0
    for arg in argv:
        ruta = Path(arg)
        errores, avisos = validar(ruta, kb)
        print(f"[{'ERROR' if errores else 'AVISO' if avisos else 'OK'}] {ruta.name}")
        for e in errores:
            print(f"  error: {e}")
        for a in avisos:
            print(f"  aviso: {a}")
        total += len(errores)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
