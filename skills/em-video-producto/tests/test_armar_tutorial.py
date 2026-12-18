"""Pruebas de scripts/armar_tutorial.mjs (modo TUTORIAL).

Correr desde la carpeta del skill: py -3 -m unittest discover -s tests -v
Cada prueba arma un tutorial mínimo en una carpeta temporal con la plantilla de templates/
y comprueba lo que exige el modo: composición válida, voz adelantada sin pisarse y errores
claros cuando el video.json está mal.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
from validar_composicion import validar  # noqa: E402

ARMAR = RAIZ / "scripts" / "armar_tutorial.mjs"
INICIO = 6.2

VIDEO = {
    "codigo": "E1", "rol": "Estudiante", "titulo": "Entrar a la plataforma",
    "dominio": "aula.ejemplo.edu.pe", "toma_duracion": 40,
    "pasos": [
        {"inicio": 0.5, "fin": 18, "texto": "Busca tu acceso"},
        {"inicio": 18.6, "fin": 38, "texto": "Entra"},
    ],
    "resaltados": [{"inicio": 3, "fin": 6, "caja": [830, 300, 400, 34], "n": 1}],
    "acercamientos": [{"inicio": 8, "fin": 12.5, "x": 1060, "y": 330, "escala": 1.5}],
    "voz": [
        {"inicio": 1.0, "archivo": "assets/voz/01.wav", "dura": 6.0},
        {"inicio": 7.3, "archivo": "assets/voz/02.wav", "dura": 5.0},
        {"inicio": 20.0, "archivo": "assets/voz/03.wav", "dura": 4.0},
    ],
}

ACTIVOS_PLANTILLA = ("gsap.min.js", "emblema.svg", "marca.svg", "fonts/PublicSans-500.woff2",
                     "fonts/PublicSans-600.woff2", "fonts/LICENCIA-PublicSans.txt")
ACTIVOS_VIDEO = ("toma.mp4", "toma-0.jpg", "audio/musica.m4a", "voz/01.wav", "voz/02.wav", "voz/03.wav")


@unittest.skipUnless(shutil.which("node"), "hace falta node")
class ArmarTutorial(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.plantilla = self.tmp / "plantilla"
        (self.plantilla / "assets" / "fonts").mkdir(parents=True)
        shutil.copy(RAIZ / "templates" / "composicion-tutorial.html", self.plantilla)
        for f in ACTIVOS_PLANTILLA:
            (self.plantilla / "assets" / f).write_bytes(b"x")
        self.video = self.tmp / "E1"
        for f in ACTIVOS_VIDEO:
            (self.video / "assets" / f).parent.mkdir(parents=True, exist_ok=True)
            (self.video / "assets" / f).write_bytes(b"x")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def armar(self, **cambios):
        datos = json.loads(json.dumps(VIDEO))
        datos.update(cambios)
        (self.video / "video.json").write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
        return subprocess.run(["node", str(ARMAR), str(self.video), str(self.plantilla)],
                              capture_output=True, text=True, encoding="utf-8")

    def inicios_voz(self):
        html = (self.video / "index.html").read_text(encoding="utf-8")
        return [float(x) for x in re.findall(r'id="voz\d+" class="clip" data-start="([0-9.]+)"', html)]

    def test_arma_composicion_valida(self):
        r = self.armar()
        self.assertEqual(r.returncode, 0, r.stderr)
        html = (self.video / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("{{", html)
        self.assertIn("aula.ejemplo.edu.pe", html)
        self.assertEqual([h.regla for h in validar(self.video / "index.html")], [])

    def test_voz_adelantada_medio_segundo(self):
        self.assertEqual(self.armar().returncode, 0)
        # La 3.ª frase tiene espacio: entra 0,5 s antes de su marca.
        self.assertAlmostEqual(self.inicios_voz()[2], INICIO + 20.0 - 0.5, places=2)

    def test_voz_adelantada_no_pisa_la_anterior(self):
        self.assertEqual(self.armar().returncode, 0)
        v = self.inicios_voz()
        # La 2.ª frase no puede entrar antes de que termine la 1.ª (+0,15 s).
        self.assertGreaterEqual(v[1], v[0] + 6.0 + 0.15 - 0.01)

    def test_adelanto_configurable(self):
        self.assertEqual(self.armar(adelanto_voz=0).returncode, 0)
        self.assertAlmostEqual(self.inicios_voz()[2], INICIO + 20.0, places=2)

    def test_tildes_en_utf8(self):
        self.assertEqual(self.armar(titulo="Acepta la política y ya estás dentro").returncode, 0)
        self.assertIn("política y ya estás", (self.video / "index.html").read_text(encoding="utf-8"))

    def test_falta_dominio(self):
        r = self.armar(dominio="")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("dominio", r.stderr)

    def test_pasos_que_se_pisan(self):
        pasos = [{"inicio": 0.5, "fin": 18, "texto": "Uno"}, {"inicio": 18.1, "fin": 30, "texto": "Dos"}]
        r = self.armar(pasos=pasos)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("paso 2", r.stderr)

    def test_voz_que_se_pisa(self):
        voz = [{"inicio": 1, "archivo": "assets/voz/01.wav", "dura": 9},
               {"inicio": 5, "archivo": "assets/voz/02.wav", "dura": 3}]
        r = self.armar(voz=voz)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("voz 1", r.stderr)


if __name__ == "__main__":
    unittest.main()
