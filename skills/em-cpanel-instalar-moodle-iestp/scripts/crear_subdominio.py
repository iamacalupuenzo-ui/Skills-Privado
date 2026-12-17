"""Crea el subdominio del aula (guía H1) con raíz <sub>/moodle/public y PHP ea-php84.
No toca nada si el subdominio o la carpeta public_html/<sub> ya existen.
Uso: crear_subdominio.py <instituto> <dominio> [sub=aula]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comun import Cpanel, revisar_fpm  # noqa: E402

inst, dom = sys.argv[1], sys.argv[2]
sub = sys.argv[3] if len(sys.argv) > 3 else 'aula'
c = Cpanel(inst)
fq = f'{sub}.{dom}'
d = c.uapi('DomainInfo/list_domains')['data']
if fq in (d.get('sub_domains') or []):
    raise SystemExit(f'{inst}: {fq} ya existe; no se toca (si hay que mover la raíz, lo hace instalar.py con changedocroot)')
if sub in c.listar('public_html'):
    raise SystemExit(f'{inst}: public_html/{sub} ya existe; no se toca')
r = c.uapi('SubDomain/addsubdomain', domain=sub, rootdomain=dom, dir=f'{sub}/moodle/public')
if not r.get('status'):
    raise SystemExit(f'{inst}: error al crear {fq}: {r.get("errors")}')
print(inst, fq, 'creado')
v = c.uapi('LangPHP/php_set_vhost_versions', version='ea-php84', vhost=fq)
print('  PHP ea-php84:', 'sí' if v.get('status') else v.get('errors'))
ok_fpm, txt_fpm = revisar_fpm(c, fq)
print('  PHP-FPM:', ('ok, ' if ok_fpm else 'FALTA: ') + txt_fpm)
dr = c.uapi('DomainInfo/single_domain_data', domain=fq)['data']
print('  raíz:', dr.get('documentroot', '').split(c.usuario + '/', 1)[-1], '| IP:', dr.get('ip'))
print('  ojo: algunos servidores fuerzan la raíz dentro de public_html/; usa esa ruta como <base> al instalar')
