#!/usr/bin/env python3
"""Valida uno o más PRT (Prototype Build Plan) de la KB: el encargo de construcción y su verificación.

Uso: python validar_prt.py <PRT-NNN-*.md> [...] [--kb <raíz de la KB>]

Errores (código 1):
  - frontmatter ilegible, id distinto del archivo, `type` distinto de `Prototype Build Plan`;
  - `status` fuera de draft, active o closed; sin etiqueta `dsp-NNN` de `prototype.package`;
  - `prototype.screens` que no es una lista de SCR-NNN; `prototype.uxs` que no es UXS-NNN;
  - faltan las secciones obligatorias; una pantalla sin su `### SCR-NNN` en «Qué construir» o sin
    su fila en «Verificación»; una fila con un estado fuera de la lista;
  - una ruta absoluta del equipo; una URL de DEV o QA; una instrucción de pintar «PENDIENTE» en la UI (B3).
Con --kb, además: la UXS existe; cada SCR existe; cada estado requerido de la SCR (sin `-no-aplica`)
aparece en su subsección (B5); una fila en Validado exige `status: validated` en la SCR (B8).
Avisos: `generated.by` de otro generador; una pantalla Por validar sin un ARP citado en su fila;
`closed` con pantallas que no están en Validado.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Falta PyYAML: pip install pyyaml")

SCR_ID = re.compile(r"^SCR-\d{3}$")
ESTADOS = ["Por construir", "En construcción", "Por validar", "Validado", "Devuelta"]
SECCIONES = {
    "En 30 segundos": r"^## +En 30 segundos",
    "Qué construir": r"^## +Qu[eé] construir\s*$",
    "Datos simulados": r"^## +Datos simulados",
    "Decisiones y preguntas abiertas": r"^## +Decisiones y preguntas abiertas",
    "Verificación": r"^## +Verificaci[oó]n\s*$",
    "Cambios devueltos a la documentación": r"^## +Cambios devueltos a la documentaci[oó]n",
}
RUTA_ABSOLUTA = re.compile(r"(?<![\w/])([A-Za-z]:[\\/]|/Users/|/home/)[^\s`)]*")
URL_AMBIENTE = re.compile(r"https?://[^\s)]*\b(dev|qa)[.-][^\s)]*", re.I)
PINTAR_PENDIENTE = re.compile(r"r[oó]tulo visible|(muestra|pinta|pon)[a-z]*\s+(el\s+)?(r[oó]tulo\s+)?[«\"`]?PENDIENTE", re.I)
VALIDADO = {"validated", "validado"}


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


def seccion(cuerpo: str, patron: str) -> str:
    """Texto de una sección `## ` hasta la siguiente del mismo nivel."""
    m = re.search(patron, cuerpo, re.M)
    if not m:
        return ""
    resto = cuerpo[m.end():]
    fin = re.search(r"^## ", resto, re.M)
    return resto[: fin.start()] if fin else resto


def subsecciones(texto: str) -> dict[str, str]:
    """`### SCR-NNN …` → su texto."""
    partes = re.split(r"^### +", texto, flags=re.M)[1:]
    salida = {}
    for p in partes:
        m = re.match(r"(SCR-\d{3})", p)
        if m:
            salida[m.group(1)] = p
    return salida


def filas_de_verificacion(texto: str) -> dict[str, list[str]]:
    filas = {}
    for linea in texto.splitlines():
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if not linea.strip().startswith("|") or len(celdas) < 3 or set(celdas[0]) <= set("-: "):
            continue
        for sid in re.findall(r"SCR-\d{3}", celdas[0]):
            filas[sid] = celdas
    return filas


def pantallas_de_la_kb(kb: Path) -> dict[str, tuple[dict, dict]]:
    """SCR-NNN → (entrada de `screens`, frontmatter del archivo)."""
    salida = {}
    for ruta in sorted((kb / "design" / "screens").glob("SCR-*.md")):
        leido = leer(ruta.read_text(encoding="utf-8", errors="replace"))
        if not leido:
            continue
        datos = leido[0]
        for entrada in datos.get("screens") or []:
            if isinstance(entrada, dict) and entrada.get("id"):
                salida[str(entrada["id"])] = (entrada, datos)
    return salida


def estado_mencionado(estado: str, texto: str) -> bool:
    return re.search(rf"(?<![\w-]){re.escape(estado)}(?![\w-])", texto) is not None


def validar(ruta: Path, kb: Path | None = None):
    errores, avisos = [], []
    leido = leer(ruta.read_text(encoding="utf-8", errors="replace"))
    if not leido:
        return [f"{ruta.name}: frontmatter ilegible"], []
    datos, cuerpo = leido
    pid = str(datos.get("id", ""))
    if not re.match(r"^PRT-\d{3}$", pid) or not ruta.name.startswith(pid + "-"):
        errores.append(f"id «{pid}» no es PRT-NNN o no coincide con el archivo {ruta.name}")
    if datos.get("type") != "Prototype Build Plan":
        errores.append("type debe ser «Prototype Build Plan»")
    status = datos.get("status")
    if status not in ("draft", "active", "closed"):
        errores.append(f"status «{status}» fuera de draft, active o closed")
    por = str((datos.get("generated") or {}).get("by", ""))
    if not por.startswith("ux-a-desarrollo"):
        avisos.append(f"generated.by «{por}» no es ux-a-desarrollo")

    proto = datos.get("prototype") or {}
    paquete = str(proto.get("package", ""))
    if not re.match(r"^DSP-\d{3}$", paquete):
        errores.append("prototype.package debe ser DSP-NNN")
    elif paquete.lower() not in [str(t).lower() for t in datos.get("tags") or []]:
        errores.append(f"falta la etiqueta {paquete.lower()} en tags")
    uxs = str(proto.get("uxs", ""))
    if not re.match(r"^UXS-\d{3}$", uxs):
        errores.append("prototype.uxs debe ser UXS-NNN")
    pantallas = proto.get("screens")
    if not isinstance(pantallas, list) or not pantallas or not all(SCR_ID.match(str(s)) for s in pantallas):
        errores.append("prototype.screens debe ser una lista de SCR-NNN, no texto")
        pantallas = []
    pantallas = [str(s) for s in pantallas]

    for nombre, patron in SECCIONES.items():
        if not re.search(patron, cuerpo, re.M):
            errores.append(f"falta la sección «{nombre}»")
    construir = subsecciones(seccion(cuerpo, SECCIONES["Qué construir"]))
    filas = filas_de_verificacion(seccion(cuerpo, SECCIONES["Verificación"]))
    for sid in pantallas:
        if sid not in construir:
            errores.append(f"{sid}: falta su «### {sid}» en «Qué construir»")
        if sid not in filas:
            errores.append(f"{sid}: falta su fila en «Verificación»")
    for sid, celdas in filas.items():
        estado = next((e for e in ESTADOS if celdas[2].startswith(e)), None)
        if estado is None:
            errores.append(f"{sid}: el estado «{celdas[2][:30]}» no es uno de {', '.join(ESTADOS)}")
        elif estado == "Por validar" and "ARP-" not in " ".join(celdas):
            avisos.append(f"{sid}: Por validar sin un ARP citado en su fila")
        if status == "closed" and estado != "Validado":
            avisos.append(f"{sid}: el PRT está closed y la pantalla no está en Validado")

    for m in RUTA_ABSOLUTA.finditer(cuerpo):
        errores.append(f"ruta absoluta del equipo: {m.group(0)}")
    for m in URL_AMBIENTE.finditer(cuerpo):
        errores.append(f"URL de DEV o QA (UX verifica en local con datos simulados): {m.group(0)}")
    if PINTAR_PENDIENTE.search(cuerpo):
        errores.append("instruye pintar «PENDIENTE» en la interfaz; lo pendiente va al documento (B3)")

    if kb:
        if uxs and not list((kb / "design" / "specs").glob(f"{uxs}-*.md")):
            errores.append(f"{uxs} no existe en design/specs")
        kb_scr = pantallas_de_la_kb(kb)
        for sid in pantallas:
            if sid not in kb_scr:
                errores.append(f"{sid} no existe en design/screens")
                continue
            entrada, archivo = kb_scr[sid]
            texto = construir.get(sid, "")
            for est in entrada.get("required_states") or []:
                est = str(est)
                if est.endswith("-no-aplica"):
                    continue
                if texto and not estado_mencionado(est, texto):
                    errores.append(f"{sid}: el estado «{est}» de la SCR no está en el encargo (B5)")
            celdas = filas.get(sid)
            if celdas and celdas[2].startswith("Validado") and str(archivo.get("status", "")).lower() not in VALIDADO:
                errores.append(f"{sid}: está en Validado y su SCR sigue en «{archivo.get('status')}» (B8)")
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
    for nombre in argv:
        errores, avisos = validar(Path(nombre), kb)
        for e in errores:
            print(f"ERROR {Path(nombre).name}: {e}")
        for a in avisos:
            print(f"AVISO {Path(nombre).name}: {a}")
        if not errores:
            print(f"OK {Path(nombre).name}" + (f" ({len(avisos)} avisos)" if avisos else ""))
        total += len(errores)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
