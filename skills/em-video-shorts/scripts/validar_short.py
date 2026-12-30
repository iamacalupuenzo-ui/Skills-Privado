#!/usr/bin/env python3
"""Valida la carpeta de un short: video vertical con audio, guion y nota completa."""
import json
import subprocess
import sys
from pathlib import Path

CAMPOS = ("Estilo:", "Duración y tamaño:", "Claves de pago:", "Fuentes de los datos:",
          "Música y sonidos (licencia):", "Sin comprobar:")


def errores_video(info):
    pistas = info.get("streams", [])
    video = next((p for p in pistas if p.get("codec_type") == "video"), None)
    if not video:
        return ["video.mp4: no tiene pista de video"]
    errores = []
    if video["width"] * 16 != video["height"] * 9:
        errores.append(f"video.mp4: {video['width']}x{video['height']} no es 9:16")
    if not any(p.get("codec_type") == "audio" for p in pistas):
        errores.append("video.mp4: no tiene audio")
    return errores


def errores_nota(texto):
    return [f"nota.md: falta «{c}»" for c in CAMPOS if c not in texto]


def validar(carpeta):
    errores = []
    for nombre in ("video.mp4", "guion.md", "nota.md"):
        if not (carpeta / nombre).is_file():
            errores.append(f"{nombre}: no existe en {carpeta}")
    if (carpeta / "nota.md").is_file():
        errores += errores_nota((carpeta / "nota.md").read_text(encoding="utf-8"))
    if (carpeta / "video.mp4").is_file():
        salida = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json",
                                 str(carpeta / "video.mp4")], capture_output=True, check=True)
        errores += errores_video(json.loads(salida.stdout))
    return errores


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit("uso: validar_short.py <carpeta-del-short>")
    fallos = validar(Path(sys.argv[1]))
    print("\n".join(fallos) if fallos else "OK")
    sys.exit(1 if fallos else 0)
