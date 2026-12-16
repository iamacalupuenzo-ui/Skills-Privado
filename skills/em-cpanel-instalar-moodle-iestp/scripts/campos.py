"""Dice qué campos del .env de un instituto están llenos o vacíos, sin mostrar valores.
Uso: campos.py <instituto>"""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comun import leer_env, ruta_env  # noqa: E402

ruta = ruta_env(sys.argv[1])
if not ruta.exists():
    raise SystemExit(f'No existe el archivo de credenciales: {ruta.name}')
print('modificado:', datetime.datetime.fromtimestamp(ruta.stat().st_mtime).strftime('%d/%m %H:%M'))
for k, v in leer_env(ruta).items():
    print(k, 'lleno' if v else 'vacío')
