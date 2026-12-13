"""Pruebas de scripts/validar_lista.py.

Correr desde la carpeta del skill: py -3 -m unittest discover -s tests -v
Cada prueba copia el ejemplo resuelto a una carpeta temporal, lo rompe de una forma y
comprueba que el validador lo detecta con la regla correcta.
"""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
from validar_lista import main, validar  # noqa: E402

EJEMPLO = RAIZ / "examples" / "lista-de-trabajo-geamedic.md"


class Lista(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.ruta = self.tmp / "lista.md"
        shutil.copy(EJEMPLO, self.ruta)
        self.texto = self.ruta.read_text(encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def romper(self, viejo, nuevo):
        self.assertIn(viejo, self.texto)
        self.ruta.write_text(self.texto.replace(viejo, nuevo), encoding="utf-8")

    def reglas(self, nivel="ERROR"):
        return {h.regla for h in validar(self.ruta) if h.nivel == nivel}

    def test_ejemplo_pasa_sin_avisos(self):
        self.assertEqual(validar(self.ruta), [])
        self.assertEqual(main([str(self.ruta)]), 0)

    def test_titulo(self):
        self.romper("# Lista de trabajo: GEAMEDIC 2026", "# Pendientes")
        self.assertIn("L1", self.reglas())

    def test_sin_aviso_de_publicacion(self):
        self.romper("Nada se publica sin que Enzo lo pida.", "")
        self.assertIn("L2", self.reglas())

    def test_sin_alcance(self):
        self.romper("## Alcance acordado", "## Contexto")
        self.assertIn("L3", self.reglas())

    def test_alcance_vacio(self):
        inicio = self.texto.index("## Alcance acordado")
        fin = self.texto.index("## 1. Header")
        self.ruta.write_text(self.texto[:inicio] + "## Alcance acordado\n\n" + self.texto[fin:], encoding="utf-8")
        self.assertIn("L3", self.reglas())

    def test_sin_tareas(self):
        self.ruta.write_text(self.texto.replace("- [x] ", "* ").replace("- [ ] ", "* "), encoding="utf-8")
        self.assertIn("L4", self.reglas())

    def test_fecha_mal_escrita(self):
        self.romper("Revisión inicial: 2026-12-12.", "Revisión inicial: 12/12/2026.")
        self.assertIn("L5", self.reglas())

    def test_marcador(self):
        self.romper("- [ ] Video de portada nuevo", "- [ ] {{TAREA}} Video de portada nuevo")
        self.assertIn("L6", self.reglas())
        self.assertEqual(main([str(self.ruta)]), 1)

    def test_vineta_sin_casilla_avisa(self):
        self.romper("- [ ] Video de portada nuevo", "- Video de portada nuevo")
        self.assertIn("L7", self.reglas("AVISO"))
        self.assertEqual(main([str(self.ruta)]), 0)

    def test_vineta_bajo_dos_puntos_no_avisa(self):
        self.romper("## 2. Footer\n", "## 2. Footer\n\nMenú aprobado:\n\n- Servicios\n- Nosotros\n")
        self.assertNotIn("L7", self.reglas("AVISO"))


class Plantilla(unittest.TestCase):
    def test_plantilla_solo_falla_por_marcadores(self):
        hallazgos = validar(RAIZ / "templates" / "lista-de-trabajo.md")
        self.assertTrue(any(h.regla == "L6" for h in hallazgos))
        self.assertEqual({h.regla for h in hallazgos if h.nivel == "ERROR"} - {"L6"}, set())


if __name__ == "__main__":
    unittest.main()
