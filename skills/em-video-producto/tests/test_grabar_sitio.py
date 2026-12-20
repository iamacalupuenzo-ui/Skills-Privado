"""Pruebas de scripts/grabar_sitio.mjs (conservación de la cola estática final)."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SCRIPT = (RAIZ / "scripts" / "grabar_sitio.mjs").as_uri()


def correr_js(codigo):
    r = subprocess.run(
        ["node", "--input-type=module", "-e", codigo],
        capture_output=True, text=True, check=True,
    )
    return json.loads(r.stdout)


@unittest.skipUnless(shutil.which("node"), "hace falta node")
class ColaEstaticaGrabarSitio(unittest.TestCase):
    def test_conserva_espera_estatica_final(self):
        out = correr_js(f"""
          import {{ calcularColaFinal, construirListaConcat }} from {json.dumps(SCRIPT)};
          const cola = calcularColaFinal(10000, 7400);
          const res = construirListaConcat([10.0, 10.5, 11.2], cola);
          console.log(JSON.stringify({{ cola, ...res }}));
        """)
        self.assertAlmostEqual(out["cola"], 2.6, places=3)
        self.assertIn("file 'c00002.jpg'\nduration 2.6000", out["lista"])
        self.assertAlmostEqual(out["duracion"], 1.2 + 2.6, places=3)

    def test_respeta_minimo_cuando_hay_actividad_hasta_el_final(self):
        out = correr_js(f"""
          import {{ calcularColaFinal, construirListaConcat }} from {json.dumps(SCRIPT)};
          const cola = calcularColaFinal(10000, 9980);
          const res = construirListaConcat([1.0, 1.1], cola);
          console.log(JSON.stringify({{ cola, ...res }}));
        """)
        self.assertAlmostEqual(out["cola"], 0.5, places=3)
        self.assertIn("file 'c00001.jpg'\nduration 0.5000", out["lista"])
        self.assertAlmostEqual(out["duracion"], 0.6, places=3)

    def test_sin_cuadros_no_revienta(self):
        out = correr_js(f"""
          import {{ construirListaConcat }} from {json.dumps(SCRIPT)};
          console.log(JSON.stringify(construirListaConcat([], 2.0)));
        """)
        self.assertEqual(out["lista"], "")
        self.assertEqual(out["duracion"], 0)
