import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
from validar_short import errores_nota, errores_video  # noqa: E402


def info(ancho, alto, audio=True):
    pistas = [{"codec_type": "video", "width": ancho, "height": alto}]
    return {"streams": pistas + ([{"codec_type": "audio"}] if audio else [])}


class Pruebas(unittest.TestCase):
    def test_vertical_con_audio(self):
        self.assertEqual(errores_video(info(720, 1280)), [])

    def test_horizontal_y_mudo(self):
        self.assertEqual(len(errores_video(info(1280, 720, audio=False))), 2)

    def test_ejemplo_completo(self):
        texto = (RAIZ / "examples" / "nota-talara.md").read_text(encoding="utf-8")
        self.assertEqual(errores_nota(texto), [])

    def test_nota_vacia(self):
        self.assertTrue(errores_nota("# x"))


if __name__ == "__main__":
    unittest.main()
