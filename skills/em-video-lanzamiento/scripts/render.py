"""Genera, revisa, renderiza a 240 fps y entrega video.mp4 a 30 fps con desenfoque de movimiento.
uso: render.py <carpeta-con-contenido.json> [--fotos 4.6,12.6,23]
Con --fotos solo saca esos segundos en fotos.jpg, sin renderizar."""
import json, os, shutil, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
B = Path(sys.argv[1]).resolve()
cache = Path(os.environ.get('SHORT_CACHE', B / '.cache'))
env = dict(os.environ, HYPERFRAMES_NO_TELEMETRY='1', DO_NOT_TRACK='1', PYTHONUTF8='1')
for clave, sub in {'TEMP': 'temp', 'TMP': 'temp', 'npm_config_cache': 'npm', 'XDG_CACHE_HOME': '', 'UV_CACHE_DIR': 'uv',
                   'PUPPETEER_CACHE_DIR': 'puppeteer', 'HYPERFRAMES_CACHE_DIR': 'hyperframes'}.items():
    (cache / sub).mkdir(parents=True, exist_ok=True)
    env[clave] = str(cache / sub)
chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
if Path(chrome).exists():
    env.setdefault('HYPERFRAMES_BROWSER_PATH', chrome)
NPX = [shutil.which('npx'), '-y', 'hyperframes@0.10.82']


def corre(*args, **kw):
    return subprocess.run(args, cwd=B, env=env, check=True, **kw)


corre(shutil.which('uv'), 'run', '-q', '--with', 'opencv-python-headless', '--with', 'numpy', 'python', str(AQUI / 'generar.py'), str(B))
if '--fotos' in sys.argv:
    tiempos = sys.argv[sys.argv.index('--fotos') + 1]
    corre(*NPX, 'snapshot', '--at', tiempos, capture_output=True)
    carpeta = max((B / '.hyperframes/artifacts/snapshots').iterdir(), key=lambda p: p.stat().st_mtime)
    fotos = sorted(carpeta.glob('frame-*.png'))
    entradas = [x for f in fotos for x in ('-i', str(f))]
    filtro = ''.join(f'[{i}]scale=270:-2[v{i}];' for i in range(len(fotos))) + ''.join(f'[v{i}]' for i in range(len(fotos)))
    corre('ffmpeg', '-v', 'error', '-y', *entradas, '-filter_complex', f'{filtro}concat=n={len(fotos)}:v=1:a=0,tile=7x{(len(fotos) + 6) // 7}:padding=6:color=red', '-frames:v', '1', 'fotos.jpg')
    sys.exit()

revision = subprocess.run(
    [*NPX, 'check', '--json'], cwd=B, env=env, capture_output=True, text=True, encoding='utf-8').stdout
datos = json.JSONDecoder().raw_decode(revision[revision.index('{'):])[0]
errores = datos['lint']['errorCount']
if errores:
    (B / 'check.json').write_text(revision, encoding='utf-8')
    sys.exit(f'revisión con {errores} errores: mira check.json')
corre(*NPX, 'render', '--fps', '240', '--quality', 'high', '--output', 'sub.mp4', capture_output=True)
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(B / 'sub.mp4')], capture_output=True, text=True, check=True).stdout.strip()
corre('ffmpeg', '-v', 'error', '-y', '-i', 'sub.mp4', '-vf', r"tmix=frames=5,select='eq(mod(n\,8)\,7)',setpts=N/30/TB", '-r', '30', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
      '-t', dur, '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', 'video.mp4')
print('OK', B / 'video.mp4')
