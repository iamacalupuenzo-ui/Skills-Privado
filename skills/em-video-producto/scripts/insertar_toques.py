"""Dibuja en la composición vertical un círculo en cada toque y arrastre de la toma.

Uso: python insertar_toques.py <index.html> <montaje.json> [--inicio 1.4] [--alto 2400]
Reemplaza lo que haya entre <!-- TOQUES --> ... <!-- /TOQUES --> (las <i> dentro de #toques)
y entre // TOQUES ... // /TOQUES (las llamadas toque()/arrastre() de la línea de tiempo).
--inicio es data-start del video de la app; --alto, el alto de la grabación en px (2400 en 1080×2400).
La pantalla del marco mide 640 × 1428 px, así que la escala es 1428 / alto.
"""
import argparse, json, re, sys
from pathlib import Path


def generar(toques, inicio, alto):
    k = 1428 / alto
    X = lambda x: round(-1.3 + x * k, 1)
    Y = lambda y: round(y * k, 1)
    html = "".join(f'<i id="tq{i}"></i>' for i in range(len(toques)))
    js = []
    for i, e in enumerate(toques):
        t = round(inicio + e["t"], 3)
        if e["tipo"] == "toque":
            js.append(f'toque("#tq{i}", {t}, {X(e["x"])}, {Y(e["y"])});')
        else:
            js.append(f'arrastre("#tq{i}", {t}, {X(e["x"])}, {Y(e["y"])}, {X(e["x2"])}, {Y(e["y2"])}, {e["ms"] / 1000:.3f});')
    return html, "\n      ".join(js)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("html"); ap.add_argument("montaje")
    ap.add_argument("--inicio", type=float, default=1.4); ap.add_argument("--alto", type=int, default=2400)
    a = ap.parse_args(argv)
    ruta = Path(a.html); s = ruta.read_text(encoding="utf-8")
    toques = json.loads(Path(a.montaje).read_text(encoding="utf-8")).get("toques", [])
    html, js = generar(toques, a.inicio, a.alto)
    s2, n1 = re.subn(r"<!-- TOQUES -->.*?<!-- /TOQUES -->", f"<!-- TOQUES -->{html}<!-- /TOQUES -->", s, flags=re.S)
    s2, n2 = re.subn(r"// TOQUES\n.*?// /TOQUES", f"// TOQUES\n      {js}\n      // /TOQUES", s2, flags=re.S)
    if not (n1 and n2):
        print("No encuentro los marcadores <!-- TOQUES --> y // TOQUES. Parte de templates/composicion-vertical.html."); return 1
    ruta.write_text(s2, encoding="utf-8", newline="\n")
    print(f"{len(toques)} toques insertados en {ruta}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
