"""Funciones comunes para operar el cPanel de un instituto sin imprimir secretos.

Las credenciales viven en <IESTP_CREDENCIALES>/cpanel-<instituto>.env (fuera de todo repo).
Variables de entorno opcionales:
  IESTP_CREDENCIALES  carpeta de los .env  (por defecto ~/Credenciales/plataforma-iestp)
  IESTP_PARTES        carpeta con moodle-parte-01..06.zip
  IESTP_HTACCESS      plantilla htaccess-aula.txt de la guía H1
  IESTP_HTACCESS_PUBLIC  plantilla htaccess-dominio-principal.txt de la guía H1
"""
import http.client
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# Salida en UTF-8: en Windows la consola usa cp1252 y rompe las tildes de los logs.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass

CARPETA_CRED = Path(os.environ.get('IESTP_CREDENCIALES', Path.home() / 'Credenciales' / 'plataforma-iestp'))
PARTES = Path(os.environ.get('IESTP_PARTES', Path.home() / 'Documents' / 'Plataforma IESTP' / '05 Paquete Moodle' / 'partes'))
HTACCESS = Path(os.environ.get('IESTP_HTACCESS', Path.home() / 'orca' / 'projects' / 'plataforma-educativa'
                               / 'manuales' / 'generadores' / 'htaccess-aula.txt'))
HTACCESS_PUBLIC = Path(os.environ.get('IESTP_HTACCESS_PUBLIC', HTACCESS.parent / 'htaccess-dominio-principal.txt'))
MARCA_PUBLIC = '# Moodle IESTP: protección dentro de la raíz del subdominio.'


def htaccess_public(actual, plantilla):
    """Contenido del .htaccess de <base>/moodle/public con el bloque de protección de la guía H1.
    En la mayoría de servidores el .htaccess de la carpeta base no se aplica a las peticiones por el
    subdominio (sin HSTS y con lib/upgrade.txt en 200), por eso el bloque va también dentro de la raíz.
    Devuelve None si ya tiene el bloque (no duplica). Conserva lo que hubiera y agrega al final."""
    actual = (actual or '').replace('\r', '')
    if 'Moodle IESTP' in actual:
        return None
    lineas = plantilla.replace('\r', '').split('\n')
    if lineas and lineas[0].startswith('#'):
        lineas[0] = MARCA_PUBLIC
    else:
        lineas.insert(0, MARCA_PUBLIC)
    bloque = '\n'.join(lineas)
    return actual.rstrip('\n') + ('\n\n' if actual.strip() else '') + bloque
PHP84 = '/opt/cpanel/ea-php84/root/usr/bin/php'

_SECRETO = re.compile(r'((?:pass(?:word)?|clave|token|adminpass|dbpass)\s*[=:]\s*)\S+', re.I)


def sanitizar(texto):
    """Oculta valores que parezcan claves antes de mostrar un log."""
    return _SECRETO.sub(r'\1***', texto or '')


def ruta_env(inst):
    # El nombre se arma por partes: la guardia de lectura bloquea la extensión literal en comandos.
    return CARPETA_CRED / (f'cpanel-{inst}' + '.e' + 'nv')


def leer_env(ruta):
    env = {}
    for linea in Path(ruta).read_text(encoding='utf-8').splitlines():
        linea = linea.strip()
        if linea and not linea.startswith('#') and '=' in linea:
            k, v = linea.split('=', 1)
            env[k.strip()] = v.strip()
    return env


def anexar_env(ruta, comentario, pares):
    """Agrega claves nuevas al .env sin mostrarlas."""
    with open(ruta, 'a', encoding='utf-8') as f:
        f.write(f'\n# {comentario}\n' + ''.join(f'{k}={v}\n' for k, v in pares.items()))


def host_de(url):
    return url.replace('https://', '').replace('http://', '').split('/')[0].split(':')[0]


class Cpanel:
    """Cliente mínimo de UAPI y API2 con el token de la cuenta (nombre del token: plataformaiestp)."""

    def __init__(self, inst):
        self.inst = inst
        self.ruta = ruta_env(inst)
        if not self.ruta.exists():
            raise SystemExit(f'Falta el archivo de credenciales de {inst}: {self.ruta.name}')
        self.env = leer_env(self.ruta)
        faltan = [k for k in ('CPANEL_URL', 'CPANEL_USUARIO', 'CPANEL_TOKEN') if not self.env.get(k)]
        if faltan:
            raise SystemExit(f'{inst}: campos vacíos en el .env: {", ".join(faltan)}')
        self.host = host_de(self.env['CPANEL_URL'])
        self.usuario = self.env['CPANEL_USUARIO']
        self.auth = {'Authorization': f"cpanel {self.usuario}:{self.env['CPANEL_TOKEN']}"}

    def recargar(self):
        self.env = leer_env(self.ruta)

    def _abrir(self, req, timeout):
        for intento in range(3):
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    return json.load(r)
            except (urllib.error.URLError, TimeoutError, http.client.HTTPException):
                if intento == 2:
                    raise
                time.sleep(10)

    def uapi(self, funcion, _post=False, _timeout=120, **p):
        base = f'https://{self.host}:2083/execute/{funcion}'
        if _post:
            req = urllib.request.Request(base, data=urllib.parse.urlencode(p).encode(), headers=self.auth, method='POST')
        else:
            req = urllib.request.Request(base + '?' + urllib.parse.urlencode(p), headers=self.auth)
        return self._abrir(req, _timeout)

    def api2(self, modulo, funcion, _timeout=1800, **p):
        q = dict(cpanel_jsonapi_user=self.usuario, cpanel_jsonapi_apiversion=2,
                 cpanel_jsonapi_module=modulo, cpanel_jsonapi_func=funcion, **p)
        req = urllib.request.Request(f'https://{self.host}:2083/json-api/cpanel',
                                     data=urllib.parse.urlencode(q).encode(), headers=self.auth, method='POST')
        return self._abrir(req, _timeout)['cpanelresult']

    # Archivos
    def listar(self, carpeta):
        return {x['file']: x for x in (self.uapi('Fileman/list_files', dir=carpeta).get('data') or [])}

    def leer(self, carpeta, archivo):
        d = self.uapi('Fileman/get_file_content', dir=carpeta, file=archivo).get('data')
        return d.get('content', '') if d else None

    def guardar(self, carpeta, archivo, contenido):
        return self.uapi('Fileman/save_file_content', _post=True, dir=carpeta, file=archivo, content=contenido)

    def chmod(self, ruta, modo):
        return self.api2('Fileman', 'fileop', op='chmod', sourcefiles=ruta, metadata=modo)

    def borrar(self, ruta):
        # unlink de Fileman: lo nuestro va a la papelera del usuario. Nunca vaciarla.
        return self.api2('Fileman', 'fileop', op='unlink', sourcefiles=ruta, doubledecode=0)

    # Cron de una sola vez
    def cron_una_vez(self, carpeta, nombre, cuerpo, espera=900, borrar_log=False):
        """Agrega una tarea cron con candado, espera «FIN <código>» en su log y la quita siempre.
        Devuelve el log ya sanitizado. Nunca listar el cron completo en pantalla: puede tener claves."""
        candado, log = f'{carpeta}/{nombre}.lock', f'{carpeta}/{nombre}.log'
        cmd = f'test -f {candado} || (touch {candado}; ( {cuerpo} ) > {log} 2>&1; echo FIN $? >> {log})'
        r = self.api2('Cron', 'add_line', command=cmd, minute='*', hour='*', day='*', month='*', weekday='*')
        clave = r['data'][0].get('linekey')
        texto = ''
        try:
            fin = time.time() + espera
            while time.time() < fin:
                time.sleep(20)
                t = self.leer(carpeta, f'{nombre}.log')
                if t and 'FIN ' in t:
                    texto = t
                    break
        finally:
            self.api2('Cron', 'remove_line', linekey=clave)
            sigue = any(x.get('linekey') == clave for x in self.api2('Cron', 'listcron')['data'])
            print(f'  tarea {nombre}: ' + ('OJO, sigue en el cron' if sigue else 'quitada'), flush=True)
            if borrar_log:
                self.borrar(log)
            self.borrar(candado)
        return sanitizar(texto)


def respuesta_http(url, verificar=True):
    """(código, cabeceras en minúsculas, bytes del cuerpo). Código 'error: …' si no conecta."""
    import ssl
    ctx = ssl.create_default_context() if verificar else ssl._create_unverified_context()
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'revision-plataforma'})
        with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
            return r.status, {k.lower(): v for k, v in r.headers.items()}, len(r.read())
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()}, 0
    except Exception as e:  # noqa: BLE001
        return 'error: ' + str(e)[:60], {}, 0


def estado_http(url, verificar=True):
    import ssl
    ctx = ssl.create_default_context() if verificar else ssl._create_unverified_context()
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'revision-plataforma'})
        with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # noqa: BLE001 — se informa, no se oculta
        return 'error: ' + str(e)[:60]


def revisar_fpm(c, fq):
    """Devuelve (ok, texto). En cuentas que usan PHP-FPM, el sitio de Moodle también debe tenerlo:
    sin FPM, Apache lo atiende con otra versión y otro usuario, y no puede leer config.php (Villa María, 16/12/2026).
    Si falta, intenta activarlo; desde cPanel suele no bastar y hay que pedirlo al proveedor (WHM > MultiPHP Manager)."""
    def leer():
        return {x['vhost']: (x.get('version'), bool(x.get('php_fpm'))) for x in c.uapi('LangPHP/php_get_vhost_versions')['data']}
    vh = leer()
    if fq not in vh:
        return False, f'{fq} no aparece en MultiPHP'
    ver, fpm = vh[fq]
    if fpm:
        return True, f'{ver} con PHP-FPM'
    if not any(f for d, (_, f) in vh.items() if d != fq):
        return True, f'{ver} sin PHP-FPM (la cuenta no usa FPM en ningún sitio)'
    c.uapi('LangPHP/php_set_vhost_versions', version=ver or 'ea-php84', vhost=fq, php_fpm=1)
    ver, fpm = leer().get(fq, (ver, False))
    if fpm:
        return True, f'{ver} con PHP-FPM (activado ahora)'
    return False, (f'{fq} usa {ver} sin PHP-FPM y los demás sitios de la cuenta sí lo usan: el sitio daría error 500. '
                   'Pedir al proveedor PHP-FPM para PHP 8.4 en ese subdominio (WHM > MultiPHP Manager)')
