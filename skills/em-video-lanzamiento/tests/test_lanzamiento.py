import json
import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
sys.dont_write_bytecode = True
from validar_short import errores_nota, errores_video  # noqa: E402


class Pruebas(unittest.TestCase):
    def test_contenido_cubre_los_textos_de_la_plantilla(self):
        datos = json.loads((RAIZ / "templates" / "contenido.json").read_text(encoding="utf-8"))
        pagina = (RAIZ / "scripts" / "plantilla.tpl").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"TXT\.(\w+)", pagina)) - set(datos), set())
        self.assertLessEqual(len(datos["consulta"]), 24)
        self.assertEqual(len(datos["servicios"]), 3)

    def test_ejemplo_completo(self):
        texto = (RAIZ / "examples" / "nota-enke.md").read_text(encoding="utf-8")
        self.assertEqual(errores_nota(texto), [])

    def test_horizontal_y_mudo(self):
        info = {"streams": [{"codec_type": "video", "width": 1280, "height": 720}]}
        self.assertEqual(len(errores_video(info)), 2)


if __name__ == "__main__":
    unittest.main()
