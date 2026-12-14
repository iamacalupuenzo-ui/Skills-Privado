"""Pruebas de scripts/validar_composicion.py.

Correr desde la carpeta del skill: py -3 -m unittest discover -s tests -v
Cada prueba arma una composición mínima válida en una carpeta temporal, la rompe de una
forma y comprueba que el validador lo detecta con la regla correcta.
"""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
from validar_composicion import main, validar  # noqa: E402

BUENA = """<!doctype html><html><head><style>
.grande { font-weight: 500; font-size: 46px; }
.titulo { position: absolute; font-size: 32px; }
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="10">
<audio id="musica" class="clip" data-start="0" data-duration="10" src="assets/audio/musica.m4a"></audio>
<img src="assets/antes.jpg" alt="" />
<div id="outro" class="full">
  <img id="logo2" src="assets/logo.png" alt="" />
</div>
</div>
<script>window.__timelines["main"] = tl;</script>
</body></html>
"""


class Composicion(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for f in ("assets/audio/musica.m4a", "assets/antes.jpg", "assets/logo.png"):
            (self.tmp / f).parent.mkdir(parents=True, exist_ok=True)
            (self.tmp / f).write_bytes(b"x")
        self.html = self.tmp / "index.html"
        self.html.write_text(BUENA, encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def romper(self, viejo, nuevo):
        self.html.write_text(BUENA.replace(viejo, nuevo), encoding="utf-8")

    def reglas(self, **kw):
        return {h.regla for h in validar(self.html, **kw)}

    def test_buena_pasa(self):
        self.assertEqual(self.reglas(), set())
        self.assertEqual(main([str(self.html)]), 0)

    def test_estructura(self):
        self.romper('data-composition-id="main"', 'data-composition-id="otra"')
        self.assertIn("V1", self.reglas())

    def test_entrada_grande(self):
        self.romper("font-size: 46px", "font-size: 92px")
        self.assertIn("V2", self.reglas())

    def test_titulo_grande(self):
        self.romper("font-size: 32px", "font-size: 54px")
        self.assertIn("V2", self.reglas())

    def test_cierre_con_texto(self):
        self.romper('<img id="logo2"', '<p class="grande">Todo listo para tu revisión</p><img id="logo2"')
        self.assertIn("V3", self.reglas())

    def test_cierre_sin_logo(self):
        self.romper('<img id="logo2" src="assets/logo.png" alt="" />', "")
        self.assertIn("V3", self.reglas())

    def test_sin_musica(self):
        self.romper('<audio id="musica" class="clip" data-start="0" data-duration="10" src="assets/audio/musica.m4a"></audio>', "")
        self.assertIn("V4", self.reglas())
        self.assertNotIn("V4", self.reglas(sin_musica=True))

    def test_recurso_falta(self):
        (self.tmp / "assets/antes.jpg").unlink()
        self.assertIn("V5", self.reglas())

    def test_recurso_remoto(self):
        self.romper("assets/antes.jpg", "https://example.com/a.jpg")
        self.assertIn("V5", self.reglas())

    def test_marcador(self):
        self.romper('alt="" />\n<div id="outro"', 'alt="{{TITULO_1}}" />\n<div id="outro"')
        self.assertIn("V6", self.reglas())
        self.assertEqual(main([str(self.html)]), 1)


class Plantilla(unittest.TestCase):
    def test_plantilla_solo_falla_por_marcadores_y_recursos(self):
        hallazgos = validar(RAIZ / "templates" / "composicion-web.html")
        self.assertTrue(any(h.regla == "V6" for h in hallazgos))
        self.assertEqual({h.regla for h in hallazgos} - {"V5", "V6"}, set())

    def test_plantilla_vertical_solo_falla_por_marcadores_y_recursos(self):
        hallazgos = validar(RAIZ / "templates" / "composicion-vertical.html")
        self.assertTrue(any(h.regla == "V6" for h in hallazgos))
        self.assertEqual({h.regla for h in hallazgos} - {"V5", "V6"}, set())


VERTICAL = """<!doctype html><html><head><style>
.titulo { position: absolute; font-size: 36px; }
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="10" data-width="1080" data-height="1920">
<div class="firma" id="f-in"><div class="ee"><img src="assets/ee.png" alt="" /></div></div>
<div id="pantalla"><video id="app" class="clip" data-start="1.4" data-duration="5" src="assets/app.mp4"></video></div>
<img id="marco" src="assets/marco.png" alt="" />
<div class="firma" id="f-out"><div class="ee"><img src="assets/ee.png" alt="" /></div></div>
<audio id="musica" class="clip" data-start="0" data-duration="10" src="assets/audio/musica.m4a"></audio>
</div>
<script>window.__timelines["main"] = tl;</script>
</body></html>
"""


class Vertical(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for f in ("assets/audio/musica.m4a", "assets/ee.png", "assets/app.mp4", "assets/marco.png"):
            (self.tmp / f).parent.mkdir(parents=True, exist_ok=True)
            (self.tmp / f).write_bytes(b"x")
        self.html = self.tmp / "index.html"
        self.html.write_text(VERTICAL, encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def romper(self, viejo, nuevo):
        self.html.write_text(VERTICAL.replace(viejo, nuevo), encoding="utf-8")

    def reglas(self):
        return {h.regla for h in validar(self.html)}

    def test_vertical_buena_pasa_sin_frase(self):
        self.assertEqual(self.reglas(), set())

    def test_sin_marco(self):
        self.romper('<img id="marco" src="assets/marco.png" alt="" />', "")
        self.assertIn("V7", self.reglas())

    def test_cierre_con_palabra(self):
        self.romper('<div class="firma" id="f-out"><div class="ee"><img src="assets/ee.png" alt="" /></div></div>',
                    '<div class="firma" id="f-out"><div class="ee"><img src="assets/ee.png" alt="" /></div><p>enke</p></div>')
        self.assertIn("V3", self.reglas())

    def test_titulo_grande_vertical(self):
        self.romper("font-size: 36px", "font-size: 48px")
        self.assertIn("V2", self.reglas())


if __name__ == "__main__":
    unittest.main()
