"""Arma el montaje de una toma (teléfono o recorrido web): tramos casi a velocidad real,
fundidos cortos (o ninguno, con "fundido": 0), pausas congeladas y la lista de toques
convertida a tiempos del montaje.

Uso: python montar_toma.py <montaje.json>
El JSON (ver templates/montaje.json) define tomas, toques, desfase, fundido, salida y tramos:
  "tramos": [["nombre", "toma", inicio, fin, velocidad, congelar], ...]
Escribe <salida>.mp4 y <salida>.json con {"tramos": [...], "toques": [...]}.
Rechaza velocidades mayores que 1.35: más rápido se ve mecánico.
"""
import json, subprocess, sys
from pathlib import Path

VELOCIDAD_MAX = 1.35
BASE = "setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv"  # scrcpy graba en ycgco


def planear(cfg):
    T = cfg["tramos"]; fundido = cfg.get("fundido", 0.35)
    for n, tm, a, b, v, c in T:
        if v > VELOCIDAD_MAX:
            raise ValueError(f"El tramo {n} va a {v}x; el máximo es {VELOCIDAD_MAX}x para que no se vea mecánico.")
        if b <= a:
            raise ValueError(f"El tramo {n} termina antes de empezar ({a} → {b}).")
    dur = [(b - a) / v + c for n, tm, a, b, v, c in T]
    inicio, acum = [0.0], dur[0]
    for i in range(1, len(T)):
        off = acum - fundido; inicio.append(off); acum = off + dur[i]
    tramos = [{"tramo": t[0], "desde": round(inicio[i], 3), "hasta": round(inicio[i] + dur[i], 3),
               "congela_desde": round(inicio[i] + dur[i] - t[5], 3) if t[5] else None} for i, t in enumerate(T)]
    return dur, inicio, acum, tramos


def convertir_toques(cfg, inicio, lineas):
    T = cfg["tramos"]; toma_toques = cfg.get("toma_de_toques", T[0][1]); desfase = cfg.get("desfase", 1.5)
    t0 = next((float(p[0]) for p in (l.split() for l in lineas) if len(p) > 2 and p[1] == "marca" and p[2] == "grabando"), None)
    if t0 is None:
        return []
    out = []
    for l in lineas:
        p = l.split()
        if len(p) < 4 or p[1] not in ("toque", "desliza"):
            continue
        ft = float(p[0]) - t0 + desfase
        for i, (n, tm, a, b, v, c) in enumerate(T):
            if tm == toma_toques and a <= ft < b:
                e = {"t": round(inicio[i] + (ft - a) / v, 3), "tipo": p[1], "x": int(p[2]), "y": int(p[3])}
                if p[1] == "desliza":
                    e.update(x2=int(p[4]), y2=int(p[5]), ms=round(int(p[6]) / v))
                out.append(e)
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__); return 2
    cfg = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    try:
        dur, inicio, total, tramos = planear(cfg)
    except ValueError as e:
        print(f"ERROR: {e}"); return 1
    ent = list(cfg["tomas"]); T = cfg["tramos"]; fundido = cfg.get("fundido", 0.35); f = []
    for i, (n, tm, a, b, v, c) in enumerate(T):
        tp = f",tpad=stop_mode=clone:stop_duration={c}" if c else ""
        f.append(f"[{ent.index(tm)}:v]trim={a}:{b},{BASE},setpts=(PTS-STARTPTS)/{v},fps=60{tp},format=yuv420p,settb=1/60[s{i}]")
    prev = "s0"
    if fundido <= 0:  # recorrido: tramos seguidos de la misma toma, sin fundido (solo cambia la velocidad)
        f.append("".join(f"[s{i}]" for i in range(len(T))) + f"concat=n={len(T)}:v=1:a=0[c]"); prev = "c"
    else:
        for i in range(1, len(T)):
            f.append(f"[{prev}][s{i}]xfade=transition=fade:duration={fundido}:offset={inicio[i]:.4f}[x{i}]"); prev = f"x{i}"
    salida = cfg["salida"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *sum((["-i", cfg["tomas"][k]] for k in ent), []), "-filter_complex", ";".join(f),
                    "-map", f"[{prev}]", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-r", "60", "-movflags", "+faststart", salida], check=True)
    toques = convertir_toques(cfg, inicio, Path(cfg["toques"]).read_text(encoding="utf-8").splitlines()) if cfg.get("toques") else []
    Path(salida).with_suffix(".json").write_text(json.dumps({"tramos": tramos, "toques": toques}, indent=1, ensure_ascii=False), encoding="utf-8")
    for m in tramos: print(m)
    print(f"toques: {len(toques)}  total: {total:.3f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
