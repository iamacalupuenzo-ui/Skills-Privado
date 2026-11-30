import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import validar_ib  # noqa: E402

EJEMPLO = (RAIZ / "examples" / "IB-025-resumido.md").read_text(encoding="utf-8")
CAPTURAS = ["01-scr-092-marca-heredada.png", "03-scr-093-retiro.png", "04-scr-094-acceso-no-disponible.png"]


def validar_texto(texto: str, nombre: str = "IB-025-baja-fidelidad.md", capturas=CAPTURAS):
    """Arma una KB mínima con design/explorations y las capturas indicadas."""
    with tempfile.TemporaryDirectory() as d:
        kb = Path(d)
        carpeta = kb / "design" / "explorations"
        (carpeta / "IB-025").mkdir(parents=True)
        for c in capturas:
            (carpeta / "IB-025" / c).write_bytes(b"png")
        p = carpeta / nombre
        p.write_text(texto, encoding="utf-8")
        return validar_ib.validar(p)


class ValidarIb(unittest.TestCase):
    def test_ejemplo_pasa_sin_errores_ni_avisos(self):
        self.assertEqual(validar_texto(EJEMPLO), ([], []))

    def test_plantilla_pasa_una_vez_llenada(self):
        plantilla = (RAIZ / "templates" / "IB.plantilla.md").read_text(encoding="utf-8")
        texto = (plantilla.replace("IB-NNN", "IB-025").replace("FLW-NNN", "FLW-052")
                 .replace("flw-NNN", "flw-052").replace("scr-NNN", "scr-092").replace("SCR-NNN", "SCR-092").replace("dsp-NNN", "dsp-009"))
        errores, _ = validar_texto(texto, capturas=["01-scr-092-default.png"])
        self.assertEqual(errores, [])

    def test_id_distinto_del_archivo_es_error(self):
        errores, _ = validar_texto(EJEMPLO, "IB-026-otra.md")
        self.assertTrue(any("no coincide" in e for e in errores))

    def test_sin_dsp_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace(", dsp-009]", "]"))
        self.assertTrue(any("dsp-NNN" in e for e in errores))

    def test_screens_vacio_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("screens: [SCR-092, SCR-093, SCR-094, SCR-095, SCR-096]", "screens: []"))
        self.assertTrue(any("screens" in e for e in errores))

    def test_flow_invalido_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("flow: FLW-052\n", "flow: identidad\n"))
        self.assertTrue(any("flow" in e for e in errores))

    def test_estado_desconocido_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: accepted", "status: aprobadisimo"))
        self.assertTrue(any("status" in e for e in errores))

    def test_accepted_sin_aprobacion_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace('approved_by: "Enzo Macalupu (UX/UI)"\n', ""))
        self.assertTrue(any("approved_by" in e for e in errores))

    def test_accepted_sin_capturas_es_error_y_en_revision_es_aviso(self):
        sin = EJEMPLO.split("captures:")[0] + "---" + EJEMPLO.split("---", 2)[2]
        errores, _ = validar_texto(sin)
        self.assertTrue(any("sin `captures`" in e for e in errores))
        errores, avisos = validar_texto(sin.replace("status: accepted", "status: in_review"))
        self.assertEqual(errores, [])
        self.assertTrue(any("captures" in a for a in avisos))

    def test_captura_que_no_existe_es_error(self):
        errores, _ = validar_texto(EJEMPLO, capturas=CAPTURAS[:1])
        self.assertTrue(any("no existe" in e for e in errores))

    def test_pendiente_sin_id_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("## Comprobación", "Queda [PENDIENTE].\n\n## Comprobación"))
        self.assertTrue(any("PENDIENTE" in e for e in errores))

    def test_hex_es_error_y_dd_es_aviso(self):
        errores, _ = validar_texto(EJEMPLO.replace("## Comprobación", "Azul #1B4079.\n\n## Comprobación"))
        self.assertTrue(any("hex" in e for e in errores))
        errores, avisos = validar_texto(EJEMPLO.replace("## Comprobación", "Decidido en DD-004.\n\n## Comprobación"))
        self.assertEqual(errores, [])
        self.assertTrue(any("DEC" in a for a in avisos))

    def test_seccion_que_falta_es_aviso(self):
        errores, avisos = validar_texto(EJEMPLO.replace("## 6. Brechas", "## 6. Hallazgos"))
        self.assertEqual(errores, [])
        self.assertTrue(any("Brechas" in a for a in avisos))

    def test_sin_raiz_de_kb_avisa(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "IB-025-x.md"
            p.write_text(EJEMPLO, encoding="utf-8")
            errores, avisos = validar_ib.validar(p)
        self.assertEqual(errores, [])
        self.assertTrue(any("raíz de la KB" in a for a in avisos))


if __name__ == "__main__":
    unittest.main()
