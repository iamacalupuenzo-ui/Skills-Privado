"""Instalación estándar de Moodle 5.3 en el cPanel de un instituto (guía H1 del repo plataforma-educativa).

Solo escribe en <base>, en $HOME/<sub>-moodledata y en una base de datos nueva <prefijo>aula.
No toca la web principal, otros subdominios ni otras bases. Las claves nuevas (base de datos y
administrador) se agregan al .env del instituto y nunca se imprimen. Cada paso es repetible:
si se corta, se retoma con --desde N.

Uso:
  instalar.py <instituto> <fq> <base> "<Nombre del instituto>" [--desde N] [--solo-revisar]
    fq    subdominio completo, p. ej. aula.iestpjctello.edu.pe
    base  carpeta del subdominio relativa al home: «aula» o «public_html/aula.dominio.edu.pe»
Pasos: 1 datos y BD · 2 paquete · 3 raíz, PHP, límites y .htaccess (base y moodle/public) · 4 install.php ·
       5 config.php y permisos · 6 tema, bloqueo y cron · 7 SSL y pruebas de seguridad
"""
import argparse
import datetime
import os
import re
import secrets
import shlex
import string
import sys
import time
import urllib.request
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comun import HTACCESS, HTACCESS_PUBLIC, PARTES, PHP84, Cpanel, anexar_env, htaccess_public, respuesta_http, revisar_fpm  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('instituto'); ap.add_argument('fq'); ap.add_argument('base'); ap.add_argument('nombre')
ap.add_argument('--desde', type=int, default=1)
ap.add_argument('--solo-revisar', action='store_true', help='muestra home, raíz, prefijo y PHP; no escribe nada')
ap.add_argument('--sin-fpm', action='store_true', help='instala aunque el sitio no tenga PHP-FPM (solo con autorización)')
a = ap.parse_args()

INST, FQ, BASE, NOMBRE, DESDE = a.instituto, a.fq, a.base.strip('/'), a.nombre, a.desde
SUB, ROOT = FQ.split('.', 1)
HOY = datetime.date.today().strftime('%d/%m/%Y')
c = Cpanel(INST)


def log(*x):
    print(f'[{INST}]', *x, flush=True)


dd = c.uapi('DomainInfo/single_domain_data', domain=FQ)['data']
if not dd:
    raise SystemExit(f'{FQ} no existe en la cuenta: créalo antes con crear_subdominio.py')
HOME = dd['homedir']
DATA = f'{SUB}-moodledata'
MOODLE = f'{HOME}/{BASE}/moodle'
LOGD = f'{HOME}/{DATA}'

if a.solo_revisar:
    pref = c.uapi('Mysql/get_restrictions')['data'].get('prefix')
    php = {x['vhost']: x['version'] for x in c.uapi('LangPHP/php_get_vhost_versions')['data']}.get(FQ)
    log(f'home {HOME} | raíz actual {dd.get("documentroot")} | raíz objetivo {HOME}/{BASE}/moodle/public')
    log(f'prefijo BD {pref} → base {pref}aula | PHP del vhost {php} | BD_MOODLE en .env: {"BD_MOODLE" in c.env}')
    sys.exit(0)


def P(n, titulo):
    if n >= DESDE:
        log(f'{n}. {titulo}')
    return n >= DESDE


def clave(n, sufijo):
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(n)) + sufijo


# 0. El sitio debe tener PHP-FPM si la cuenta lo usa (si no, error 500 aunque la instalación termine bien)
ok_fpm, txt_fpm = revisar_fpm(c, FQ)
log('0. PHP del sitio:', txt_fpm)
if not ok_fpm and not a.sin_fpm:
    raise SystemExit('se detiene antes de instalar; usa --sin-fpm solo si Enzo autoriza instalar igual')

# 1. Carpeta de datos y base de datos
if P(1, 'carpeta de datos y base de datos'):
    if DATA not in c.listar(HOME):
        r = c.api2('Fileman', 'mkdir', path=HOME, name=DATA, permissions='0750')
        log('  carpeta de datos creada:', not r.get('error'))
    c.chmod(f'{HOME}/{DATA}', '0750')
    BD = c.uapi('Mysql/get_restrictions')['data']['prefix'] + 'aula'
    if 'BD_MOODLE' not in c.env:
        bases = [x['database'] for x in c.uapi('Mysql/list_databases')['data']]
        if BD in bases:
            raise SystemExit(f'la base {BD} ya existe y no está en el .env: no se toca; consulta a Enzo')
        cl = clave(24, '-9a')
        r1 = c.uapi('Mysql/create_database', name=BD)
        r2 = c.uapi('Mysql/create_user', name=BD, password=cl)
        r3 = c.uapi('Mysql/set_privileges_on_database', user=BD, database=BD, privileges='ALL PRIVILEGES')
        if not all(r['status'] == 1 for r in (r1, r2, r3)):
            raise SystemExit(f'error al crear la base: {r1.get("errors")} {r2.get("errors")} {r3.get("errors")}')
        anexar_env(c.ruta, f'Base de datos de Moodle ({HOY}, {FQ})',
                   {'BD_MOODLE': BD, 'BD_MOODLE_USUARIO': BD, 'BD_MOODLE_CLAVE': cl})
        c.recargar(); log('  base creada:', BD)
    else:
        log('  la base ya estaba registrada:', c.env['BD_MOODLE'])

# 2. Subir y extraer el paquete
if P(2, 'subir y extraer las 6 partes del paquete'):
    d0 = f'{HOME}/{BASE}'
    if 'moodle' in c.listar(d0) and 'vendor' in c.listar(f'{d0}/moodle'):
        log('  el código ya está extraído')
    else:
        for i in range(1, 7):
            nom = f'moodle-parte-0{i}.zip'
            local = PARTES / nom
            if not local.exists():
                raise SystemExit(f'falta {nom} en {PARTES}')
            actual = c.listar(d0).get(nom)
            if not actual or int(actual['size']) != local.stat().st_size:
                lim, CRLF = uuid.uuid4().hex, '\r\n'
                cab = (f'--{lim}{CRLF}Content-Disposition: form-data; name="dir"{CRLF}{CRLF}{d0}{CRLF}'
                       f'--{lim}{CRLF}Content-Disposition: form-data; name="overwrite"{CRLF}{CRLF}1{CRLF}'
                       f'--{lim}{CRLF}Content-Disposition: form-data; name="file-1"; filename="{nom}"{CRLF}'
                       f'Content-Type: application/zip{CRLF}{CRLF}')
                cuerpo = cab.encode() + local.read_bytes() + f'{CRLF}--{lim}--{CRLF}'.encode()
                for intento in range(3):
                    try:
                        req = urllib.request.Request(f'https://{c.host}:2083/execute/Fileman/upload_files', data=cuerpo, method='POST',
                                                     headers={**c.auth, 'Content-Type': f'multipart/form-data; boundary={lim}'})
                        urllib.request.urlopen(req, timeout=3600).read()
                        break
                    except Exception as e:  # noqa: BLE001
                        log('  reintento de subida', nom, str(e)[:80]); time.sleep(15)
            tam = int(c.listar(d0)[nom]['size'])
            if tam != local.stat().st_size:
                raise SystemExit(f'{nom}: el tamaño en el servidor no coincide')
            c.api2('Fileman', 'fileop', op='extract', sourcefiles=f'{d0}/{nom}', destfiles=d0)
            log(f'  {nom}: subida ({tam // 1048576} MB) y extraída')
        for i in range(1, 7):
            c.borrar(f'{d0}/moodle-parte-0{i}.zip')
        m, pub = c.listar(f'{d0}/moodle'), c.listar(f'{d0}/moodle/public')
        if not ('vendor' in m and 'admin' in m and 'r.php' in pub and 'autoload.php' in c.listar(f'{d0}/moodle/vendor')):
            raise SystemExit('faltan archivos clave después de extraer: revisa el paquete')
        log('  archivos clave presentes; zips borrados')

# 3. Raíz del subdominio, PHP 8.4, límites y .htaccess de la carpeta base
if P(3, 'raíz del subdominio, PHP 8.4, límites y protección de la carpeta'):
    objetivo = f'{HOME}/{BASE}/moodle/public'
    if dd['documentroot'] != objetivo:
        c.api2('SubDomain', 'changedocroot', subdomain=SUB, rootdomain=ROOT, dir=f'{BASE}/moodle/public')
        nueva = c.uapi('DomainInfo/single_domain_data', domain=FQ)['data']['documentroot']
        if nueva != objetivo:
            raise SystemExit(f'no cambió la raíz del subdominio: {nueva}')
        log('  raíz cambiada a', f'{BASE}/moodle/public')
    r = c.uapi('LangPHP/php_set_vhost_versions', version='ea-php84', vhost=FQ); log('  PHP 8.4:', r['status'] == 1)
    vals = [('max_execution_time', '120'), ('max_input_time', '120'), ('max_input_vars', '5000'),
            ('memory_limit', '256M'), ('post_max_size', '55M'), ('upload_max_filesize', '50M')]
    p = {'type': 'vhost', 'vhost': FQ}
    for i, (k, v) in enumerate(vals, 1):
        p[f'directive-{i}'] = f'{k}:{v}'
    r = c.uapi('LangPHP/php_ini_set_user_basic_directives', **p); log('  límites de PHP:', r['status'] == 1)
    hta = HTACCESS.read_text(encoding='utf-8').replace('aula.iestplurin.edu.pe', FQ) \
        .replace('aula\\.iestplurin\\.edu\\.pe', re.escape(FQ).replace('\\-', '-'))
    if FQ not in hta:
        raise SystemExit('la plantilla htaccess-aula.txt no tiene el dominio de referencia aula.iestplurin.edu.pe')
    r = c.guardar(f'{HOME}/{BASE}', '.htaccess', hta); log('  .htaccess de la carpeta base:', r['status'] == 1)
    # El de la carpeta base no siempre se aplica por el subdominio (6 de 7 servidores el 15/12/2026):
    # el bloque de protección va también dentro de la raíz, sin duplicar ni borrar lo que haya.
    pub = f'{HOME}/{BASE}/moodle/public'
    actual = c.leer(pub, '.htaccess') if '.htaccess' in c.listar(pub) else ''
    nuevo = htaccess_public(actual, HTACCESS_PUBLIC.read_text(encoding='utf-8'))
    if nuevo is None:
        log('  .htaccess de la raíz del subdominio: ya tenía el bloque')
    else:
        r = c.guardar(pub, '.htaccess', nuevo); log('  .htaccess de la raíz del subdominio:', r['status'] == 1)

# 4. Instalar por línea de comandos (cron de una sola vez)
if P(4, 'instalar Moodle (unos 5 a 10 minutos)'):
    if 'MOODLE_ADMIN_CLAVE' not in c.env:
        anexar_env(c.ruta, f'Administrador de Moodle en {FQ} ({HOY})',
                   {'MOODLE_ADMIN_USUARIO': 'admin', 'MOODLE_ADMIN_CLAVE': clave(16, '-Iz7')})
        c.recargar()
    if 'config.php' in c.listar(MOODLE):
        log('  config.php ya existe: no se reinstala')
    else:
        e, q = c.env, shlex.quote
        args = ['--non-interactive', '--agree-license', '--lang=es', '--chmod=2750', f'--wwwroot=https://{FQ}',
                f'--dataroot={HOME}/{DATA}', '--dbtype=mariadb', '--dbhost=localhost', '--dbname=' + e['BD_MOODLE'],
                '--dbuser=' + e['BD_MOODLE_USUARIO'], '--dbpass=' + e['BD_MOODLE_CLAVE'], '--prefix=mdl_',
                f'--fullname=Aula virtual IESTP {NOMBRE}', f'--shortname=Aula {NOMBRE}', '--adminuser=admin',
                '--adminpass=' + e['MOODLE_ADMIN_CLAVE'], f'--adminemail=admin@{ROOT}']
        c.guardar(LOGD, '.my.cnf', f"[client]\nuser={e['BD_MOODLE_USUARIO']}\npassword=\"{e['BD_MOODLE_CLAVE']}\"\n")
        c.chmod(f'{LOGD}/.my.cnf', '0600')
        cuerpo = (f'mysql --defaults-extra-file={LOGD}/.my.cnf -e "ALTER DATABASE {e["BD_MOODLE"]} CHARACTER SET utf8mb4 '
                  f'COLLATE utf8mb4_unicode_ci"; rm -f {LOGD}/.my.cnf; {PHP84} -d max_input_vars=5000 '
                  f'{MOODLE}/admin/cli/install.php ' + ' '.join(q(x) for x in args))
        t = c.cron_una_vez(LOGD, 'instalar', cuerpo, espera=1500)
        if '.my.cnf' in c.listar(LOGD):
            c.borrar(f'{LOGD}/.my.cnf')
        fin = re.findall(r'FIN (\d+)', t)
        log('  resultado:', fin[-1] if fin else 'sin terminar')
        log('  ' + ' | '.join(t.strip().splitlines()[-6:]))
        if not fin or fin[-1] != '0':
            raise SystemExit('la instalación no terminó bien; lee el log instalar.log en la carpeta de datos')

# 5. Ajustes del config.php, permisos y solo lectura
if P(5, 'ajustes de config.php, permisos y solo lectura'):
    t = c.leer(MOODLE, 'config.php')
    t2 = t.replace("'dbcollation' => 'utf8mb4_uca1400_ai_ci'", "'dbcollation' => 'utf8mb4_unicode_ci'")
    extra = ''.join(x for x, k in (("$CFG->preventexecpath = true;\n", 'preventexecpath'),
                                   ("$CFG->routerconfigured = true;\n", 'routerconfigured'),
                                   # En servidores compartidos, /tmp/requestdir lo crea la primera cuenta y las
                                   # demás no pueden escribir: el cron falla con invaliddatarootpermissions.
                                   ("$CFG->localrequestdir = $CFG->dataroot . '/localrequest';\n", 'localrequestdir')) if k not in t2)
    if extra:
        t2 = t2.replace("require_once(__DIR__ . '/lib/setup.php');", extra + "\nrequire_once(__DIR__ . '/lib/setup.php');")
    if t2 != t:
        c.chmod(f'{MOODLE}/config.php', '0640'); r = c.guardar(MOODLE, 'config.php', t2)
        log('  config.php ajustado:', r['status'] == 1)
    t = c.cron_una_vez(LOGD, 'permisos', f'find {MOODLE} -perm /022 -exec chmod go-w {{}} + ; chmod -R g-w,o-rwx {HOME}/{DATA}; date')
    log('  permisos:', 'ok' if 'FIN 0' in t else t[-200:])
    for ruta in (f'{MOODLE}/config.php', f'{MOODLE}/public/config.php'):
        if os.path.basename(ruta) in c.listar(os.path.dirname(ruta)):
            c.chmod(ruta, '0440')
    log('  config.php en solo lectura (0440)')

# 6. Tema, bloqueo de cuentas y cron de Moodle
if P(6, 'tema iestp, bloqueo tras 5 intentos, hora de Lima, bienvenida y cron de Moodle'):
    C = f'{MOODLE}/admin/cli'
    t = c.cron_una_vez(LOGD, 'ajustes',
                       f'{PHP84} {C}/cfg.php --name=theme --set=iestp; {PHP84} {C}/cfg.php --component=theme_iestp --name=brandcolor --set=#0f6cbf; '
                       f'{PHP84} {C}/cfg.php --name=lockoutthreshold --set=5; {PHP84} {C}/cfg.php --name=registerauth --set=; '
                       f'{PHP84} {C}/purge_caches.php; {PHP84} {C}/cfg.php --name=theme; {PHP84} {C}/cfg.php --name=lockoutthreshold')
    log('  ajustes:', ' | '.join(t.strip().splitlines()[-3:]))
    # Hora de Lima y bienvenida de la página de acceso (sin esto quedan Europa/Londres y el texto de fábrica de Moodle).
    AJ = r"""<?php define('CLI_SCRIPT', true); require $argv[1].'/config.php';
set_config('timezone', 'America/Lima');
set_config('auth_instructions', '<h2 class="h3 mb-3 d-none d-lg-block">Plataforma Virtual del instituto</h2>' . "\n" .
    '<p>Aquí encuentras tus unidades didácticas, materiales, tareas, notas y asistencia.</p>' . "\n" .
    '<p class="mb-0">Ingresa con el usuario y la contraseña que te entregó el instituto. Si no la recuerdas, recupérala desde el formulario de acceso.</p>');
purge_all_caches();
echo 'AJ|' . get_config('core', 'timezone') . '|' . (get_config('core', 'auth_instructions') ? 'bienvenida' : 'sin bienvenida') . "\n";
"""
    c.guardar(LOGD, 'ajustes.php', AJ)
    try:
        t = c.cron_una_vez(LOGD, 'ajustes2', f'{PHP84} {LOGD}/ajustes.php {MOODLE}')
    finally:
        c.borrar(f'{LOGD}/ajustes.php')
    log('  hora y bienvenida:', next((x[3:] for x in t.splitlines() if x.startswith('AJ|')), t[-200:]))
    CMD = f'{PHP84} {C}/cron.php >/dev/null 2>&1'
    if not any(x.get('command') == CMD for x in c.api2('Cron', 'listcron')['data']):
        c.api2('Cron', 'add_line', command=CMD, minute='*', hour='*', day='*', month='*', weekday='*')
    log('  cron de Moodle activo cada minuto')

# 7. Certificado y comprobaciones
if P(7, 'certificado SSL y comprobaciones'):
    try:
        c.uapi('SSL/start_autossl_check'); log('  AutoSSL solicitado')
    except Exception as e:  # noqa: BLE001
        log('  AutoSSL no disponible:', str(e)[:80])
    def prueba(nombre, ok, detalle):
        log(f"  {'ok   ' if ok else 'FALLA'} {nombre}: {detalle}")
        return ok
    res = []
    cod, cab, _ = respuesta_http(f'https://{FQ}/login/index.php')
    res.append(prueba('login con certificado válido (200)', cod == 200, cod))
    if cod != 200:
        cod, cab, _ = respuesta_http(f'https://{FQ}/login/index.php', False)
        log('  login sin validar certificado:', cod, '(si es 200, falta AutoSSL o DNS)')
    res.append(prueba('cabecera Strict-Transport-Security en login', 'strict-transport-security' in cab,
                      'presente' if 'strict-transport-security' in cab else 'ausente: revisa el .htaccess de moodle/public'))
    cod, _, _ = respuesta_http(f'https://{FQ}/lib/upgrade.txt', False)
    res.append(prueba('/lib/upgrade.txt (404)', cod == 404, cod))
    cod, _, _ = respuesta_http(f'https://{FQ}/composer.json', False)
    res.append(prueba('/composer.json (404)', cod == 404, cod))
    cod, _, n = respuesta_http(f'https://{FQ}/config.php', False)
    res.append(prueba('/config.php (200 con 0 bytes)', cod == 200 and n == 0, f'{cod}, {n} bytes'))
    cod, _, _ = respuesta_http(f'https://{ROOT}/', False)
    res.append(prueba('web principal del instituto (200)', cod == 200, cod))
    if BASE.startswith('public_html/'):
        cod, _, _ = respuesta_http(f'https://{ROOT}/{BASE.split("/", 1)[1]}/moodle/composer.json', False)
        res.append(prueba('código de Moodle desde la web principal (403)', cod == 403, cod))
    log(f'  pruebas de seguridad: {sum(res)} de {len(res)} bien')
log('FIN')
