"""Requisitos de Moodle 5.3 y veredicto de una evaluación (sin red; lo prueban los tests).

Entrada: el dict que produce evaluar.py --json.
Salida: {'veredicto': 'LISTO' | 'BLOQUEADO' | 'INCOMPLETO', 'bloqueos': [...], 'avisos': [...]}
"""
import re

OBLIGATORIAS = ['ctype', 'curl', 'dom', 'fileinfo', 'gd', 'hash', 'iconv', 'intl', 'json', 'mbstring',
                'openssl', 'pcre', 'simplexml', 'sodium', 'spl', 'xml', 'xmlreader', 'zip', 'zlib']
OPCIONALES = ['zend opcache', 'exif', 'soap']
PHP_VALIDOS = ('83', '84')          # Moodle 5.3: PHP 8.3 u 8.4 (8.4 es el que se usa)
MARIADB_MIN = (11, 4)               # MariaDB 11.4 o superior
DISCO_MIN_GB = 20                   # mínimo libre acordado en el proyecto (mensajes del 15/12/2026)
DISCO_AVISO_GB = 30


def version_mariadb(texto):
    """'11.4.14-MariaDB' -> (11, 4). None si no es MariaDB o no se entiende."""
    if not texto:
        return None
    m = re.search(r'(\d+)\.(\d+)', str(texto))
    if not m:
        return None
    if 'mysql' in str(texto).lower() and 'mariadb' not in str(texto).lower():
        return None
    return int(m.group(1)), int(m.group(2))


def faltantes(modulos, lista):
    mods = {m.strip().lower() for m in modulos}
    return [x for x in lista if x not in mods]


def mejor_php(extensiones):
    """Elige el PHP a usar. Prefiere ea-php84 (completo en CloudLinux) sobre alt-php."""
    candidatos = []
    for ver, mods in (extensiones or {}).items():
        if not mods:
            continue
        num = re.sub(r'\D', '', ver)
        if num not in PHP_VALIDOS:
            continue
        falta = faltantes(mods, OBLIGATORIAS)
        candidatos.append((len(falta), 0 if num == '84' else 1, 0 if ver.startswith('ea') else 1, ver, falta))
    if not candidatos:
        return None, None
    candidatos.sort()
    _, _, _, ver, falta = candidatos[0]
    return ver, falta


def veredicto(ev):
    bloqueos, avisos = [], []

    disco = ev.get('disco') or {}
    libre = disco.get('libre_gb')
    if disco.get('sin_limite'):
        pass
    elif libre is None:
        avisos.append('disco: no se pudo leer la cuota')
    elif libre < DISCO_MIN_GB:
        bloqueos.append(f'disco: {libre:.1f} GB libres; se necesitan al menos {DISCO_MIN_GB} GB')
    elif libre < DISCO_AVISO_GB:
        avisos.append(f'disco: {libre:.1f} GB libres; alcanza, pero conviene ampliar')

    mdb = version_mariadb(ev.get('base_datos'))
    if mdb is None:
        bloqueos.append(f"base de datos: «{ev.get('base_datos')}» no es MariaDB legible; se necesita MariaDB 11.4 o superior")
    elif mdb < MARIADB_MIN:
        bloqueos.append(f'base de datos: MariaDB {mdb[0]}.{mdb[1]}; se necesita 11.4 o superior')

    instalados = [re.sub(r'\D', '', v) for v in ev.get('php_instalados') or []]
    if not any(v in PHP_VALIDOS for v in instalados):
        bloqueos.append('PHP: no hay 8.3 ni 8.4 instalado')

    ext = ev.get('extensiones')
    if ext is None:
        return {'veredicto': 'INCOMPLETO', 'bloqueos': bloqueos,
                'avisos': avisos + ['extensiones: no se probaron; la evaluación completa exige la prueba']}
    ver, falta = mejor_php(ext)
    if ver is None:
        bloqueos.append('extensiones: ningún PHP 8.3 u 8.4 respondió a la prueba')
    else:
        if falta:
            bloqueos.append(f"extensiones: en {ver} faltan {', '.join(falta)}")
        opc = faltantes(ext[ver], OPCIONALES)
        if opc:
            avisos.append(f"extensiones opcionales que faltan en {ver}: {', '.join(opc)}")
        if not ver.startswith('ea'):
            avisos.append(f'se usaría {ver} (selector de CloudLinux); revisar que el vhost lo tome')

    fpm = ev.get('php_fpm_por_dominio')
    if fpm:
        ver_dom = ev.get('php_por_dominio') or {}
        validos = [d for d, v in ver_dom.items() if re.sub(r'\D', '', v or '') in PHP_VALIDOS]
        if any(fpm.values()) and validos and not any(fpm.get(d) for d in validos):
            avisos.append('PHP-FPM: la cuenta usa FPM, pero ningún sitio con PHP 8.3 u 8.4 lo tiene; '
                          'si al crear el subdominio queda sin FPM, pedir al proveedor PHP-FPM para 8.4 (WHM)')
    return {'veredicto': 'BLOQUEADO' if bloqueos else 'LISTO', 'php_elegido': ver,
            'bloqueos': bloqueos, 'avisos': avisos}
