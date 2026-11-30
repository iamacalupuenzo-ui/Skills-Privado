#!/usr/bin/env python3
"""Valida uno o más HOF (UX Development Handoff) de la KB y calcula la preparación de cada pantalla.

Uso: python validar_hof.py <HOF-NNN-*.md> [...] [--kb <raíz de la KB>]

Errores (código 1):
  - frontmatter ilegible, id distinto del archivo, `type` distinto de `UX Development Handoff`;
  - sin etiquetas `handoff` y `dsp-NNN`, o la etiqueta no corresponde a `handoff.package`;
  - `status` fuera de draft o in_review;
  - `handoff.screens` que no es una lista de SCR-NNN; `handoff.uxs` que no es UXS-NNN;
  - `result` fuera de READY, CONDITIONAL o NOT_READY;
  - NOT_READY sin bloqueos; READY o CONDITIONAL con bloqueos; CONDITIONAL sin condiciones;
    READY con condiciones; un bloqueo o condición que no está en su tabla;
  - `human_review.status: approved` sin `reviewer` ni `date` (aprobar es de una persona, B6);
  - faltan las secciones obligatorias; una pantalla que no aparece en «Prototipo aprobado»;
  - una ruta absoluta del equipo.
Con --kb, además: la UXS existe; cada pantalla existe; la preparación declarada no es mejor que la
calculada desde la SCR (prototipo en código validado o `validation.figma` aprobado, ver
references/prototipo-aprobado.md); los enlaces relativos existen.
Avisos: una preparación declarada peor que la calculada y `generated.by` de otro generador.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Falta PyYAML: pip install pyyaml")

RESULTADOS = ["NOT_READY", "CONDITIONAL", "READY"]  # de peor a mejor
SCR_ID = re.compile(r"^SCR-\d{3}$")
SECCIONES = {
    "En 30 segundos": r"^## +En 30 segundos",
    "Prototipo aprobado": r"^## +Prototipo aprobado",
    "Qué construir o conectar": r"^## +Qu[eé] construir o conectar",
    "Bloqueos y condiciones": r"^## +Bloqueos y condiciones",
    "Revisión humana": r"^## +Revisi[oó]n humana",
}
RUTA_ABSOLUTA = re.compile(r"(?<![\w/])([A-Za-z]:[\\/]|/Users/|/home/)[^\s`)]*")
ENLACE = re.compile(r"\]\(((?:\.\./|\./)[^)#\s]+)")
VALIDADO = {"validated", "validado"}
A11Y_PASS = {"pass", "pass-with-observations", "pass_with_observations"}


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


def lista(valor) -> list:
    if valor is None:
        return []
    return valor if isinstance(valor, list) else [valor]


def seccion(cuerpo: str, patron: str) -> str:
    m = re.search(patron, cuerpo, flags=re.M)
    if not m:
        return ""
    sig = re.search(r"^#{1,2} ", cuerpo[m.end():], flags=re.M)
    return cuerpo[m.end(): m.end() + sig.start()] if sig else cuerpo[m.end():]


def filas(texto: str, prefijo: str) -> set[str]:
    """IDs de la primera columna de una tabla que empiezan con el prefijo (B1, C2…)."""
    return set(re.findall(rf"^\|\s*\**({prefijo}\d+)\**\s*\|", texto, flags=re.M))


# --- Lectura de la KB ------------------------------------------------------------------------

def pantallas_de_la_kb(kb: Path) -> dict[str, tuple[Path, dict, dict]]:
    """SCR-NNN → (archivo, frontmatter raíz, bloque de la pantalla)."""
    res: dict[str, tuple[Path, dict, dict]] = {}
    for p in sorted((kb / "design" / "screens").glob("SCR-*.md")):
        leido = leer(p.read_text(encoding="utf-8"))
        if not leido:
            continue
        fm = leido[0]
        bloques = [s for s in lista(fm.get("screens")) if isinstance(s, dict) and s.get("id")]
        if bloques:
            for b in bloques:
                res[str(b["id"])] = (p, fm, b)
        elif fm.get("id"):
            res[str(fm["id"])] = (p, fm, fm)
    return res


def campo(nombre: str, bloque: dict, raiz: dict):
    """El valor de la pantalla si lo declara; si no, el de la SCR que la agrupa."""
    valor = bloque.get(nombre) if isinstance(bloque, dict) else None
    return valor if valor not in (None, {}, []) else raiz.get(nombre)


def existe(kb: Path, ruta) -> bool:
    return bool(ruta) and (kb / str(ruta).lstrip("/")).is_file()


def preparacion(sid: str, kb: Path, scr: dict) -> tuple[str, str]:
    """Preparación calculada de una pantalla y su razón (references/prototipo-aprobado.md, sección 4)."""
    if sid not in scr:
        return "NOT_READY", "no existe en design/screens"
    _, raiz, bloque = scr[sid]
    val = campo("validation", bloque, raiz) or {}
    val = val if isinstance(val, dict) else {}
    figma = val.get("figma")
    if isinstance(figma, dict) and all(figma.get(k) for k in ("file", "node", "version", "approved_by", "approved_at")):
        requeridos = [str(s) for s in lista(campo("required_states", bloque, raiz)) if not str(s).endswith("-no-aplica")]
        faltan = [s for s in requeridos if s not in [str(c) for c in lista(figma.get("states_covered"))]]
        if faltan:
            return "CONDITIONAL", f"Figma {figma['version']} aprobado sin los estados {', '.join(faltan)}"
        return "READY", f"Figma {figma['version']} aprobado por {figma['approved_by']}"

    estado = str(campo("status", bloque, raiz) or "").lower()
    if estado not in VALIDADO:
        return "NOT_READY", f"sin prototipo aprobado: la SCR está en `{estado or 'sin estado'}` y no tiene validation.figma"
    version = str((campo("iteration", bloque, raiz) or {}).get("version") or "")
    if not ("enzo" in str(val.get("by", "")).lower() and val.get("date") and val.get("browser")
            and existe(kb, val.get("screenshot")) and version and str(val.get("version")) == version):
        return "NOT_READY", "validada sin la prueba de Enzo en el navegador, su captura o la misma versión"
    a11y = val.get("accessibility") or {}
    informe = leer((kb / str(a11y.get("report", "")).lstrip("/")).read_text(encoding="utf-8")) if existe(kb, a11y.get("report")) else None
    rev = (informe[0].get("a11y_review") or {}) if informe else {}
    if not (a11y.get("target") == "implemented" and a11y.get("status") == "pass" and str(a11y.get("version")) == version
            and rev.get("result") in A11Y_PASS and sid in [str(s) for s in lista(rev.get("screen"))]
            and str(rev.get("version")) == version):
        return "NOT_READY", "sin ARP implementado que pase con la misma versión"
    return "READY", f"código {version}"


# --- Validación ------------------------------------------------------------------------------

def validar(ruta: Path, kb: Path | None = None) -> tuple[list[str], list[str]]:
    errores: list[str] = []
    avisos: list[str] = []
    leido = leer(ruta.read_text(encoding="utf-8"))
    if leido is None:
        return ["sin frontmatter legible"], []
    datos, cuerpo = leido

    m = re.match(r"^(HOF-\d{3})(?:-|$)", ruta.stem)
    esperado = m.group(1) if m else ruta.stem
    if str(datos.get("id") or "") != esperado:
        errores.append(f"id `{datos.get('id')}` no coincide con el archivo ({esperado})")
    if datos.get("type") != "UX Development Handoff":
        errores.append("`type` debe ser `UX Development Handoff`")
    if str(datos.get("status") or "") not in ("draft", "in_review"):
        errores.append(f"`status: {datos.get('status')}`: el HOF queda en draft o in_review; aprobar es de una persona (B6)")
    gen = datos.get("generated") or {}
    if isinstance(gen, dict) and gen.get("by") and not str(gen["by"]).startswith(("em-ux-entrega-a-desarrollo", "ux-development-handoff")):
        avisos.append(f"`generated.by` de otro generador: {gen['by']}")

    hof = datos.get("handoff")
    if not isinstance(hof, dict):
        return errores + ["falta `handoff`"], avisos
    tags = [str(t) for t in lista(datos.get("tags"))]
    paquete = str(hof.get("package") or "")
    if "handoff" not in tags:
        errores.append("falta la etiqueta `handoff` en tags")
    if not re.fullmatch(r"DSP-\d{3}", paquete):
        errores.append(f"`handoff.package` debe ser DSP-NNN, no `{paquete}`")
    elif paquete.lower() not in tags:
        errores.append(f"falta la etiqueta `{paquete.lower()}` en tags")
    if not re.fullmatch(r"UXS-\d{3}", str(hof.get("uxs") or "")):
        errores.append(f"`handoff.uxs` debe ser UXS-NNN, no `{hof.get('uxs')}`: el HOF parte de la UXS del paquete")
    pantallas = [str(s).strip() for s in lista(hof.get("screens"))]
    if not pantallas or not all(SCR_ID.match(s) for s in pantallas):
        errores.append(f"`handoff.screens` debe ser una lista de SCR-NNN, no `{hof.get('screens')}`")
        pantallas = [s for s in pantallas if SCR_ID.match(s)]

    resultado = str(hof.get("result") or "")
    if resultado not in RESULTADOS:
        errores.append(f"`result` debe ser READY, CONDITIONAL o NOT_READY, no `{resultado}`")
    bloqueos = [str(b) for b in lista(hof.get("blocking"))]
    condiciones = [str(c) for c in lista(hof.get("conditions"))]
    if resultado == "NOT_READY" and not bloqueos:
        errores.append("`NOT_READY` sin bloqueos: nombra qué impide el pase")
    if resultado in ("READY", "CONDITIONAL") and bloqueos:
        errores.append(f"`{resultado}` con bloqueos {bloqueos}: un bloqueo abierto es NOT_READY (B4)")
    if resultado == "CONDITIONAL" and not condiciones:
        errores.append("`CONDITIONAL` sin condiciones: nombra qué queda para Desarrollo")
    if resultado == "READY" and condiciones:
        errores.append(f"`READY` con condiciones {condiciones}: es CONDITIONAL")

    revision = hof.get("human_review") or {}
    if not isinstance(revision, dict) or not revision.get("status"):
        errores.append("falta `handoff.human_review.status` (pending mientras Enzo no revise)")
    elif revision.get("status") == "approved" and not (revision.get("reviewer") and revision.get("date")):
        errores.append("`human_review.status: approved` sin `reviewer` y `date`: la aprobación la transcribe una persona (B6)")

    for nombre, patron in SECCIONES.items():
        if not re.search(patron, cuerpo, flags=re.M):
            errores.append(f"falta la sección `## {nombre}`")
    tabla = seccion(cuerpo, SECCIONES["Bloqueos y condiciones"])
    for b in bloqueos:
        if b not in filas(tabla, "B"):
            errores.append(f"el bloqueo {b} no está en la tabla de Bloqueos y condiciones")
    for c in condiciones:
        if c not in filas(tabla, "C"):
            errores.append(f"la condición {c} no está en la tabla de Bloqueos y condiciones")
    prototipos = seccion(cuerpo, SECCIONES["Prototipo aprobado"])
    for s in pantallas:
        if s not in prototipos:
            errores.append(f"{s} no aparece en «Prototipo aprobado»")
    for absoluta in sorted({a.group(0) for a in RUTA_ABSOLUTA.finditer(cuerpo)}):
        errores.append(f"ruta absoluta del equipo `{absoluta}`: la evidencia va en la KB")

    if kb is not None:
        uxs = str(hof.get("uxs") or "")
        if uxs and not list((kb / "design" / "specs").glob(f"{uxs}-*.md")):
            errores.append(f"{uxs} no existe en design/specs: primero em-ux-especificacion")
        scr = pantallas_de_la_kb(kb)
        calculadas = []
        for s in pantallas:
            prep, razon = preparacion(s, kb, scr)
            calculadas.append(prep)
            if prep == "NOT_READY" and s not in scr:
                errores.append(f"{s} no existe en design/screens")
            avisos.append(f"{s}: {prep} ({razon})")
        if calculadas and resultado in RESULTADOS:
            peor = min(calculadas, key=RESULTADOS.index)
            if RESULTADOS.index(resultado) > RESULTADOS.index(peor):
                errores.append(f"`result: {resultado}` es mejor que lo que muestran las SCR ({peor}): el pase no se adelanta (B3)")
            elif RESULTADOS.index(resultado) < RESULTADOS.index(peor):
                avisos.append(f"`result: {resultado}` es más estricto que lo calculado ({peor}); confirma que hay un bloqueo fuera de las SCR")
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
        print(f"[{'ERROR' if errores else 'OK'}] {ruta.name}")
        for e in errores:
            print(f"  error: {e}")
        for a in avisos:
            print(f"  aviso: {a}")
        total += len(errores)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
