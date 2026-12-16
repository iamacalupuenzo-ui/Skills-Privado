"""Valida una evaluación guardada (evaluar.py --json) y dice si el hosting está listo para instalar.
Sale con 0 si LISTO, 1 si BLOQUEADO o INCOMPLETO. Uso: veredicto.py <evaluacion.json>"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comun import sanitizar  # noqa: E402
from requisitos import veredicto  # noqa: E402

ruta = Path(sys.argv[1])
ev = json.loads(ruta.read_text(encoding='utf-8'))
for campo in ('instituto', 'disco', 'base_datos', 'php_instalados'):
    if campo not in ev:
        print(f'{ruta.name}: falta el campo «{campo}»; vuelve a correr evaluar.py --json')
        sys.exit(1)
r = veredicto(ev)
print(f"{ev['instituto']}: {r['veredicto']}" + (f" (PHP {r.get('php_elegido')})" if r.get('php_elegido') else ''))
for b in r['bloqueos']:
    print('  BLOQUEO', sanitizar(b))
for a in r['avisos']:
    print('  aviso  ', sanitizar(a))
sys.exit(0 if r['veredicto'] == 'LISTO' else 1)
