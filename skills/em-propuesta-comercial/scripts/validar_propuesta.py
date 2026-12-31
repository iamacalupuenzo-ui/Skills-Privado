#!/usr/bin/env python3
"""Valida los datos de una propuesta comercial (JSON) antes de generar el PDF.

Uso: py -3 validar_propuesta.py propuesta.json
Sale con 1 si hay errores; los avisos no detienen.
"""
import datetime as dt
import json
import re
import sys

PAGINAS_TEXTO = ("propuesta", "alcance", "etapas", "inversion", "condiciones")
PROHIBIDO = re.compile(r"\bIGV\b|emit(imos|iré|iremos|o) (una )?factura", re.I)
MENOSPRECIO = re.compile(r"\b(es (muy )?(fácil|sencillo|simple)|solo es cuestión|no toma nada)\b", re.I)


def pascua(anio):
    a, b, c = anio % 19, anio // 100, anio % 100
    d, e = divmod(b, 4)
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 19 * l) // 433
    mes = (h + l - 7 * m + 90) // 25
    return dt.date(anio, mes, (h + l - 7 * m + 33 * mes + 19) % 32)


def feriados_peru(anio):
    fijos = [(1, 1), (5, 1), (6, 7), (6, 29), (7, 23), (7, 28), (7, 29), (8, 6),
             (8, 30), (10, 8), (11, 1), (12, 8), (12, 9), (12, 25)]
    dias = {dt.date(anio, m, d) for m, d in fijos}
    p = pascua(anio)
    return dias | {p - dt.timedelta(days=3), p - dt.timedelta(days=2)}


def vence(fecha, habiles=3, extra=()):
    d, n = fecha, 0
    extra = {dt.date.fromisoformat(x) for x in extra}
    while n < habiles:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d not in feriados_peru(d.year) and d not in extra:
            n += 1
    return d


def numero_visible(datos):
    v = datos.get("version", 1)
    return datos["numero"] if v == 1 else f"{datos['numero']}-{v}"


def textos(valor):
    if isinstance(valor, str):
        yield valor
    elif isinstance(valor, dict):
        for x in valor.values():
            yield from textos(x)
    elif isinstance(valor, list):
        for x in valor:
            yield from textos(x)


def validar(datos):
    errores, avisos = [], []
    falta = errores.append
    for clave in ("numero", "fecha", "cliente", "portada", "investigacion", *PAGINAS_TEXTO):
        if not datos.get(clave):
            falta(f"falta «{clave}»")
    if errores:
        return errores, avisos
    if not re.fullmatch(r"\d{3}", str(datos["numero"])):
        falta("«numero» debe tener tres dígitos, como \"001\"")
    version = datos.get("version", 1)
    if not isinstance(version, int) or version < 1:
        falta("«version» debe ser un entero desde 1")
        version = 1
    try:
        dt.date.fromisoformat(datos["fecha"])
    except (TypeError, ValueError):
        falta("«fecha» debe ser AAAA-MM-DD")
    if not datos["cliente"].get("nombre"):
        falta("falta «cliente.nombre»")
    for clave in ("titulo", "subtitulo"):
        if not datos["portada"].get(clave):
            falta(f"falta «portada.{clave}»")
    for clave in ("web", "terminos", "revisado"):
        if not datos["investigacion"].get(clave):
            falta(f"falta «investigacion.{clave}»: lee la web y los términos del cliente antes de cotizar")
    if not datos["alcance"].get("no_incluye"):
        falta("falta «alcance.no_incluye»")
    if not datos["etapas"].get("lista"):
        falta("falta «etapas.lista»")
    if not datos["etapas"].get("plazo"):
        falta("falta «etapas.plazo»")

    inv = datos["inversion"]
    total = inv.get("total")
    if not isinstance(total, (int, float)) or isinstance(total, bool) or total <= 0:
        falta("«inversion.total» debe ser un número mayor que 0; si no hay tarifa, pídela a Enzo")
    if not inv.get("fuente_precio"):
        falta("falta «inversion.fuente_precio»: quién dio el precio y cuándo (no se inventan tarifas)")
    conceptos = inv.get("conceptos") or []
    if not conceptos:
        falta("falta «inversion.conceptos»")
    for c in conceptos:
        if not isinstance(c, str):
            falta("cada concepto es un texto, sin precio propio")
        elif re.search(r"S/|US\$|\bPEN\b|\d+\.\d{2}\b", c):
            falta(f"un solo total: quita el precio del concepto «{c}»")

    condiciones = datos["condiciones"]
    if not isinstance(condiciones.get("ajustes"), int) or condiciones["ajustes"] < 1:
        falta("«condiciones.ajustes» debe ser el número de rondas incluidas")

    if version > 1:
        anterior = datos.get("anterior") or {}
        if not isinstance(anterior.get("total"), (int, float)):
            falta("una versión nueva necesita «anterior.total»")
        elif isinstance(total, (int, float)) and total < anterior["total"] and not anterior.get("cambios"):
            falta("rebaja sin cambios: reduce alcance o soporte y anótalo en «anterior.cambios»")

    aprobacion = datos.get("aprobacion")
    if aprobacion:
        if aprobacion.get("monto") != total:
            falta("«aprobacion.monto» no coincide con el total: Enzo debe aprobar este monto")
        if not aprobacion.get("fecha"):
            falta("falta «aprobacion.fecha»")

    visibles = [t for k in ("portada", *PAGINAS_TEXTO) for t in textos(
        {a: b for a, b in datos[k].items() if a != "fuente_precio"})]
    for t in visibles:
        if PROHIBIDO.search(t):
            falta(f"sin IGV ni facturas (se emite recibo por honorarios): «{t[:60]}»")
        if re.search(r"PENDIENTE|TODO\b|<[^>]+>|\?\?", t):
            falta(f"texto sin completar: «{t[:60]}»")
        if MENOSPRECIO.search(t):
            avisos.append(f"no le digas al cliente que algo es fácil: «{t[:60]}»")
    return errores, avisos


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        datos = json.loads(open(argv[1], encoding="utf-8").read())
    except (OSError, ValueError) as e:
        print(f"ERROR {argv[1]}: {e}")
        return 1
    errores, avisos = validar(datos)
    for a in avisos:
        print(f"AVISO {argv[1]}: {a}")
    for e in errores:
        print(f"ERROR {argv[1]}: {e}")
    print(f"{len(errores)} errores, {len(avisos)} avisos")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
