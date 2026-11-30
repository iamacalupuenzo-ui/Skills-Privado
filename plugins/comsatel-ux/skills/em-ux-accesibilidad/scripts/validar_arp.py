#!/usr/bin/env python3
"""Valida la forma de uno o más ARP (Accessibility Report) de la KB.

Uso: python validar_arp.py <ARP-NNN-*.md> [...] [--kb <raíz de la KB>]

Errores (código 1):
  - frontmatter ilegible, id distinto del archivo, `type` distinto de `Accessibility Report`;
  - sin etiquetas `accessibility` y `dsp-NNN`; `status` fuera de draft o in_review;
  - `a11y_review.screen` que no es un SCR-NNN o una lista de SCR-NNN (los consumidores no leen texto);
  - `target` fuera de implemented, spec o figma-node; `result` fuera de pass,
    pass-with-observations, fail o inconclusive;
  - un diagnóstico preliminar (spec o figma-node) con pass: no prueba lo construido (B3);
  - implemented sin `version` o sin `blocking`; fail sin bloqueantes; pass con bloqueantes;
  - un bloqueante que no aparece en la tabla de Hallazgos;
  - faltan las secciones Alcance y método, Hallazgos o Criterios evaluados;
  - una ruta absoluta del equipo (la evidencia vive en la KB, B7).
Con --kb, además: la pantalla existe; la SCR que enlaza el informe en validation.accessibility
tiene la misma versión y un estado que corresponde al resultado; los enlaces relativos existen.
Avisos: valores antiguos (`html`, `pass_with_observations`), sin «No evaluado», ninguna SCR que
enlace el informe y `generated.by` de otro generador.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Falta PyYAML: pip install pyyaml")

TARGETS = {"implemented", "spec", "figma-node"}
RESULTADOS = {"pass", "pass-with-observations", "fail", "inconclusive"}
ANTIGUOS = {"pass_with_observations": "pass-with-observations"}
SCR_ID = re.compile(r"^SCR-\d{3}$")
SECCIONES = {
    "Alcance y método": r"^## +Alcance y m[eé]todo",
    "Hallazgos": r"^## +Hallazgos",
    "Criterios evaluados": r"^## +Criterios (evaluados|revisados)",
}
RUTA_ABSOLUTA = re.compile(r"(?<![\w/])([A-Za-z]:[\\/]|/Users/|/home/)[^\s`)]*")
ENLACE = re.compile(r"\]\(((?:\.\./|\./)[^)#\s]+)")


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


def pantallas(valor) -> list[str] | None:
    """Lista de SCR del informe, o None si no es un SCR-NNN ni una lista de ellos."""
    lista = valor if isinstance(valor, list) else [valor]
    lista = [str(v).strip() for v in lista]
    return lista if lista and all(SCR_ID.match(v) for v in lista) else None


def seccion(cuerpo: str, patron: str) -> str:
    m = re.search(patron, cuerpo, flags=re.M)
    if not m:
        return ""
    sig = re.search(r"^#{1,2} ", cuerpo[m.end():], flags=re.M)
    return cuerpo[m.end(): m.end() + sig.start()] if sig else cuerpo[m.end():]


def en_hallazgos(ident: str, texto: str) -> bool:
    corto = re.sub(r"^ARP-\d{3}-", "", ident)
    return any(re.search(rf"^\|\s*\**{re.escape(i)}\**\s*\|", texto, flags=re.M) for i in {ident, corto})


def estado_de(resultado: str) -> str:
    return "pass" if resultado in ("pass", "pass-with-observations") else resultado


def scr_de_la_kb(kb: Path) -> tuple[set[str], list[tuple[str, dict]]]:
    """Identificadores de pantalla y cada validation.accessibility con la SCR que lo declara."""
    ids: set[str] = set()
    enlaces: list[tuple[str, dict]] = []
    for p in sorted((kb / "design" / "screens").glob("SCR-*.md")):
        leido = leer(p.read_text(encoding="utf-8"))
        if not leido:
            continue
        fm = leido[0]
        raiz = [str(s.get("id")) for s in (fm.get("screens") or []) if isinstance(s, dict) and s.get("id")]
        ids.update(raiz or [str(fm.get("id") or "")])
        bloques = [(", ".join(raiz) or str(fm.get("id")), fm)] + [
            (str(s.get("id")), s) for s in (fm.get("screens") or []) if isinstance(s, dict)]
        for nombre, bloque in bloques:
            val = bloque.get("validation") if isinstance(bloque, dict) else None
            a11y = val.get("accessibility") if isinstance(val, dict) else None
            if isinstance(a11y, dict) and a11y.get("report"):
                enlaces.append((nombre, a11y))
    return ids, enlaces


def validar(ruta: Path, kb: Path | None = None) -> tuple[list[str], list[str]]:
    errores: list[str] = []
    avisos: list[str] = []
    leido = leer(ruta.read_text(encoding="utf-8"))
    if leido is None:
        return ["sin frontmatter legible"], []
    datos, cuerpo = leido

    m = re.match(r"^(ARP-\d{3})(?:-|$)", ruta.stem)
    esperado = m.group(1) if m else ruta.stem
    if str(datos.get("id") or "") != esperado:
        errores.append(f"id `{datos.get('id')}` no coincide con el archivo ({esperado})")
    if datos.get("type") != "Accessibility Report":
        errores.append("`type` debe ser `Accessibility Report`")
    tags = [str(t) for t in (datos.get("tags") or [])]
    if "accessibility" not in tags:
        errores.append("falta la etiqueta `accessibility` en tags")
    if not any(re.fullmatch(r"dsp-\d{3}", t) for t in tags):
        errores.append("falta la etiqueta `dsp-NNN` en tags")
    estado = str(datos.get("status") or "")
    if estado not in ("draft", "in_review"):
        errores.append(f"`status: {estado}`: el informe queda en draft o in_review; la aprobación es de una persona (B6)")
    gen = datos.get("generated") or {}
    if isinstance(gen, dict) and gen.get("by") and not str(gen["by"]).startswith(("em-ux-accesibilidad", "accessibility-reviewer")):
        avisos.append(f"`generated.by` de otro generador: {gen['by']}")

    rev = datos.get("a11y_review")
    if not isinstance(rev, dict):
        return errores + ["falta `a11y_review`"], avisos
    scr = pantallas(rev.get("screen"))
    if scr is None:
        errores.append(f"`a11y_review.screen` debe ser SCR-NNN o una lista de SCR-NNN, no `{rev.get('screen')}`")
    target = str(rev.get("target") or "")
    if target == "html":
        avisos.append("`target: html` es el valor antiguo de lo construido: usa `implemented`")
        target = "implemented"
    elif target not in TARGETS:
        errores.append(f"`target` debe ser implemented, spec o figma-node, no `{target}`")
    resultado = str(rev.get("result") or "")
    if resultado in ANTIGUOS:
        avisos.append(f"`result: {resultado}` es antiguo: usa `{ANTIGUOS[resultado]}`")
        resultado = ANTIGUOS[resultado]
    elif resultado not in RESULTADOS:
        errores.append(f"`result` debe ser pass, pass-with-observations, fail o inconclusive, no `{resultado}`")
    if "WCAG-2.2-AA" not in [str(r) for r in (rev.get("requirements_checked") or [])]:
        errores.append("`requirements_checked` debe incluir WCAG-2.2-AA")
    if target in ("spec", "figma-node") and resultado in ("pass", "pass-with-observations"):
        errores.append(f"un diagnóstico sobre `{target}` no puede dar pass: no prueba lo construido (B3)")

    bloqueantes = rev.get("blocking")
    if target == "implemented":
        if not rev.get("version"):
            errores.append("`implemented` sin `version`: di qué commits y versión del DS se evaluaron (B4)")
        if not isinstance(bloqueantes, list):
            errores.append("`implemented` sin `blocking`: usa una lista, vacía si no hay")
    bloqueantes = [str(b) for b in bloqueantes] if isinstance(bloqueantes, list) else []
    if resultado == "fail" and not bloqueantes:
        errores.append("`fail` sin bloqueantes: nombra qué hallazgo hace fallar")
    if resultado in ("pass", "pass-with-observations") and bloqueantes:
        errores.append(f"`{resultado}` con bloqueantes {bloqueantes}: un bloqueante abierto es fail")

    for nombre, patron in SECCIONES.items():
        if not re.search(patron, cuerpo, flags=re.M):
            errores.append(f"falta la sección `## {nombre}`")
    hallazgos = seccion(cuerpo, SECCIONES["Hallazgos"])
    for b in bloqueantes:
        if not en_hallazgos(b, hallazgos):
            errores.append(f"el bloqueante {b} no está en la tabla de Hallazgos")
    if target == "implemented" and not re.search(r"no evaluad|pendiente de evaluar|no se pudo", cuerpo, flags=re.I):
        avisos.append("no dice qué quedó sin evaluar (lector de pantalla, zoom, táctil…) (B5)")
    for absoluta in sorted({a.group(0) for a in RUTA_ABSOLUTA.finditer(cuerpo)}):
        errores.append(f"ruta absoluta del equipo `{absoluta}`: la evidencia va en la KB (B7)")

    if kb is not None and scr:
        ids, enlaces = scr_de_la_kb(kb)
        for s in scr:
            if s not in ids:
                errores.append(f"{s} no existe en design/screens")
        rel = ruta.resolve().relative_to(kb.resolve()).as_posix() if ruta.resolve().is_relative_to(kb.resolve()) else None
        mios = [(n, a) for n, a in enlaces if rel and str(a.get("report")).lstrip("/") == rel]
        if target == "implemented" and not mios:
            avisos.append("ninguna SCR enlaza este informe en validation.accessibility (la compuerta G5 lo busca ahí)")
        for nombre, a11y in mios:
            if str(a11y.get("version") or "") != str(rev.get("version") or ""):
                errores.append(f"{nombre}: validation.accessibility.version «{a11y.get('version')}» ≠ versión del informe «{rev.get('version')}»")
            if resultado in RESULTADOS and str(a11y.get("status") or "") != estado_de(resultado):
                errores.append(f"{nombre}: validation.accessibility.status «{a11y.get('status')}» no corresponde a `result: {resultado}`")
        for enlace in sorted(set(ENLACE.findall(cuerpo))):
            if not (ruta.parent / enlace).resolve().exists():
                errores.append(f"enlace roto: {enlace}")
    return errores, avisos


def main(argv: list[str]) -> int:
    kb = None
    if "--kb" in argv:
        i = argv.index("--kb")
        kb = Path(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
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
