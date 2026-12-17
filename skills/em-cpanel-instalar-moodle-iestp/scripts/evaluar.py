"""Evaluación completa del hosting de un instituto, en una sola pasada.

Lectura: disco, MariaDB, PHP instalados y por dominio, dominios, bases, public_html, SSL, correo y WHM.
Escritura temporal autorizada (15/12/2026): una tarea cron propia que lista las extensiones de
ea-php y alt-php 8.3/8.4/8.5 en $HOME/plataformaiestp-ext.log; se lee y se borran la tarea y el log.
No toca la web, los subdominios ni las bases del instituto. Nunca imprime claves.

Uso: evaluar.py <instituto> [--sin-ext] [--json salida.json]
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comun import Cpanel  # noqa: E402
from requisitos import veredicto  # noqa: E402


def evaluar(inst, con_ext=True):
    c = Cpanel(inst)
    ev = {'instituto': inst, 'fecha': datetime.date.today().isoformat(), 'servidor': c.host}

    def intento(nombre, fn):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            ev.setdefault('errores', []).append(f'{nombre}: {str(e)[:100]}')
            return None

    def disco():
        q = c.uapi('Quota/get_quota_info')['data']
        lim, usado = float(q.get('megabyte_limit') or 0), float(q.get('megabytes_used') or 0)
        if not lim:
            return {'sin_limite': True, 'usado_gb': round(usado / 1024, 1)}
        return {'limite_gb': round(lim / 1024, 1), 'usado_gb': round(usado / 1024, 1), 'libre_gb': round((lim - usado) / 1024, 1)}
    ev['disco'] = intento('disco', disco)

    def bd():
        d = c.uapi('Mysql/get_server_information')['data']
        return f"{d.get('type') or ''} {d.get('version')}".strip()
    ev['base_datos'] = intento('base de datos', bd)
    ev['php_instalados'] = intento('php', lambda: c.uapi('LangPHP/php_get_installed_versions')['data']['versions'])

    def dominios():
        d = c.uapi('DomainInfo/list_domains')['data']
        return {'principal': d.get('main_domain'), 'subdominios': d.get('sub_domains') or [],
                'adicionales': d.get('addon_domains') or []}
    ev['dominios'] = intento('dominios', dominios)
    ev['php_por_dominio'] = intento('php por dominio', lambda: {x['vhost']: x['version'] for x in c.uapi('LangPHP/php_get_vhost_versions')['data']})
    ev['php_fpm_por_dominio'] = intento('php-fpm por dominio', lambda: {x['vhost']: bool(x.get('php_fpm')) for x in c.uapi('LangPHP/php_get_vhost_versions')['data']})
    ev['bases'] = intento('bases', lambda: len(c.uapi('Mysql/list_databases')['data']))
    ev['prefijo_bd'] = intento('prefijo', lambda: c.uapi('Mysql/get_restrictions')['data'].get('prefix'))
    ev['public_html'] = intento('public_html', lambda: sorted(c.listar('public_html')))

    def ssl():
        r = c.uapi('SSL/installed_hosts').get('data') or []
        return {x.get('servername'): datetime.date.fromtimestamp(int((x.get('certificate') or {}).get('not_after') or 0)).isoformat() for x in r}
    ev['ssl'] = intento('ssl', ssl)
    ev['cuentas_correo'] = intento('correo', lambda: len(c.uapi('Email/list_pops').get('data') or []))

    if con_ext:
        home = f'/home/{c.usuario}'
        cuerpo = ('for v in 83 84 85; do echo "== ea$v"; /opt/cpanel/ea-php$v/root/usr/bin/php -m 2>&1; '
                  'test -x /opt/alt/php$v/usr/bin/php && { echo "== alt$v"; /opt/alt/php$v/usr/bin/php -m 2>&1; }; done')
        texto = intento('extensiones', lambda: c.cron_una_vez(home, 'plataformaiestp-ext', cuerpo, espera=300, borrar_log=True)) or ''
        ext = {}
        for bloque in texto.split('== ')[1:]:
            ver, _, cuerpo_b = bloque.partition('\n')
            mods = [x.strip().lower() for x in cuerpo_b.splitlines() if x.strip() and not x.startswith('[') and not x.startswith('FIN')]
            if any(m in mods for m in ('core', 'standard')):
                ext[ver.strip()] = mods
        ev['extensiones'] = ext if texto else None
    else:
        ev['extensiones'] = None
    ev['resultado'] = veredicto(ev)
    return ev


def resumen(ev):
    r = ev['resultado']
    d = ev.get('disco') or {}
    txt_disco = 'sin límite' if d.get('sin_limite') else f"{d.get('limite_gb')} GB, libres {d.get('libre_gb')} GB"
    lineas = [f"== {ev['instituto']} ({ev['fecha']}) — {r['veredicto']}",
              f'disco: {txt_disco}',
              f"base de datos: {ev.get('base_datos')}",
              f"PHP instalados: {', '.join(ev.get('php_instalados') or [])}; elegido: {r.get('php_elegido')}",
              f"dominio principal: {(ev.get('dominios') or {}).get('principal')}; subdominios: {', '.join((ev.get('dominios') or {}).get('subdominios') or []) or 'ninguno'}"]
    lineas += [f'BLOQUEO  {b}' for b in r['bloqueos']]
    lineas += [f'aviso    {a}' for a in r['avisos']]
    lineas += [f'error    {e}' for e in ev.get('errores', [])]
    return '\n'.join(lineas)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('instituto')
    ap.add_argument('--sin-ext', action='store_true', help='omite la prueba de extensiones (evaluación incompleta)')
    ap.add_argument('--json', help='guarda la evaluación en este archivo')
    a = ap.parse_args()
    ev = evaluar(a.instituto, not a.sin_ext)
    if a.json:
        Path(a.json).write_text(json.dumps(ev, ensure_ascii=False, indent=2), encoding='utf-8')
    print(resumen(ev))
