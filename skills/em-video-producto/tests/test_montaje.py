"""Pruebas de scripts/montar_toma.py (plan de tramos y toques) y scripts/insertar_toques.py."""
import json, shutil, sys, tempfile, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
from montar_toma import convertir_toques, planear  # noqa: E402
import insertar_toques  # noqa: E402

CFG = {"tomas": {"t1": "toma.mkv"}, "desfase": 1.5, "fundido": 0.35,
       "tramos": [["a", "t1", 0.0, 10.0, 1.0, 0], ["b", "t1", 10.0, 23.0, 1.3, 1.4]]}


class Plan(unittest.TestCase):
    def test_fundidos_encadenan(self):
        dur, inicio, total, tramos = planear(CFG)
        self.assertAlmostEqual(inicio[1], 10.0 - 0.35)
        self.assertAlmostEqual(total, 9.65 + 10.0 + 1.4)
        self.assertAlmostEqual(tramos[1]["congela_desde"], 9.65 + 10.0)

    def test_recorrido_sin_fundido_suma_tramos(self):
        cfg = json.loads(json.dumps(CFG)); cfg["fundido"] = 0
        dur, inicio, total, _ = planear(cfg)
        self.assertAlmostEqual(inicio[1], 10.0)
        self.assertAlmostEqual(total, 10.0 + 10.0 + 1.4)

    def test_rechaza_velocidad_mecanica(self):
        cfg = json.loads(json.dumps(CFG)); cfg["tramos"][1][4] = 3.0
        with self.assertRaises(ValueError):
            planear(cfg)

    def test_toques_a_tiempo_de_montaje(self):
        _, inicio, _, _ = planear(CFG)
        lineas = ["100.0 marca grabando", "103.5 toque 540 2000 ingresar", "114.0 desliza 540 1100 540 760 650"]
        t = convertir_toques(CFG, inicio, lineas)
        self.assertEqual(t[0]["t"], 5.0)                      # 103.5 - 100 + 1.5
        self.assertAlmostEqual(t[1]["t"], 9.65 + (15.5 - 10.0) / 1.3, places=3)
        self.assertEqual(t[1]["ms"], 500)                     # 650 / 1.3


class Toques(unittest.TestCase):
    def test_inserta_entre_marcadores(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            html = tmp / "index.html"; mj = tmp / "montaje.json"
            html.write_text('<div id="toques"><!-- TOQUES --><!-- /TOQUES --></div>\n<script>\n      // TOQUES\n      // /TOQUES\n</script>', encoding="utf-8")
            mj.write_text(json.dumps({"toques": [{"t": 2.0, "tipo": "toque", "x": 540, "y": 1200}]}), encoding="utf-8")
            self.assertEqual(insertar_toques.main([str(html), str(mj)]), 0)
            s = html.read_text(encoding="utf-8")
            self.assertIn('<i id="tq0"></i>', s)
            self.assertIn('toque("#tq0", 3.4, 320.0, 714.0);', s)
        finally:
            shutil.rmtree(tmp)
