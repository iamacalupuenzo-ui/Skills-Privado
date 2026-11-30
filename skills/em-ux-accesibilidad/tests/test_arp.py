"""Pruebas de validar_arp.py con el ejemplo, la plantilla y una KB mínima en una carpeta temporal."""
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import validar_arp  # noqa: E402

EJEMPLO = (RAIZ / "examples" / "ARP-055-resumido.md").read_text(encoding="utf-8")
NOMBRE = "ARP-055-scr-092-094-identidad-visual-cliente.md"
VERSION = "web-flotas c1b7b9a + microui-monitoring 7d8cfc8 (integration, local con datos simulados), DS 1.17.0"


def validar_texto(texto: str, nombre: str = NOMBRE):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / nombre
        p.write_text(texto, encoding="utf-8")
        return validar_arp.validar(p)


def scr(version=VERSION, status="fail", report=f"design/accessibility/{NOMBRE}"):
    return f"""---
id: "SCR-092-094"
type: Screen
tags: [ux-ui, screen, dsp-009]
status: in_construction
screens:
  - id: SCR-092
  - id: SCR-093
  - id: SCR-094
validation:
  accessibility:
    target: implemented
    status: {status}
    report: {report}
    version: "{version}"
---
"""


def con_kb(texto_arp: str, texto_scr: str, capturas=True):
    with tempfile.TemporaryDirectory() as d:
        kb = Path(d)
        (kb / "design/accessibility").mkdir(parents=True)
        (kb / "design/screens").mkdir(parents=True)
        (kb / "design/screens/SCR-092-094-identidad.md").write_text(texto_scr, encoding="utf-8")
        if capturas:
            ev = kb / "design/evidence/identidad-cliente-2026-11-26"
            ev.mkdir(parents=True)
            for n in ("01-contraste-insuficiente-1440.png", "02-scr-093-confirmar-retiro-1440.png"):
                (ev / n).write_bytes(b"png")
        p = kb / "design/accessibility" / NOMBRE
        p.write_text(texto_arp, encoding="utf-8")
        return validar_arp.validar(p, kb)


class Forma(unittest.TestCase):
    def test_ejemplo_pasa(self):
        self.assertEqual(validar_texto(EJEMPLO), ([], []))

    def test_plantilla_pasa_una_vez_llenada(self):
        plantilla = (RAIZ / "templates" / "ARP.plantilla.md").read_text(encoding="utf-8")
        texto = plantilla.replace("ARP-NNN", "ARP-055").replace("SCR-NNN", "SCR-092").replace("dsp-NNN", "dsp-009")
        errores, _ = validar_texto(texto)
        self.assertEqual(errores, [])

    def test_screen_como_texto_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("screen: [SCR-092, SCR-093, SCR-094]", 'screen: "SCR-092, SCR-093 y SCR-094"'))
        self.assertTrue(any("a11y_review.screen" in e for e in errores))

    def test_una_sola_pantalla_sin_lista_vale(self):
        errores, _ = validar_texto(EJEMPLO.replace("screen: [SCR-092, SCR-093, SCR-094]", "screen: SCR-092"))
        self.assertEqual(errores, [])

    def test_spec_con_pass_es_error(self):
        texto = EJEMPLO.replace("target: implemented", "target: spec").replace("result: fail", "result: pass").replace("blocking: [H1, H2]", "blocking: []")
        errores, _ = validar_texto(texto)
        self.assertTrue(any("no prueba lo construido" in e for e in errores))

    def test_implemented_sin_version_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace(f'  version: "{VERSION}"\n', ""))
        self.assertTrue(any("sin `version`" in e for e in errores))

    def test_fail_sin_bloqueantes_y_pass_con_bloqueantes(self):
        errores, _ = validar_texto(EJEMPLO.replace("blocking: [H1, H2]", "blocking: []"))
        self.assertTrue(any("sin bloqueantes" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO.replace("result: fail", "result: pass"))
        self.assertTrue(any("con bloqueantes" in e for e in errores))

    def test_bloqueante_fuera_de_hallazgos_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("blocking: [H1, H2]", "blocking: [H1, H9]"))
        self.assertTrue(any("H9" in e for e in errores))

    def test_status_approved_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: draft", "status: approved"))
        self.assertTrue(any("status" in e for e in errores))

    def test_ruta_absoluta_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("- **No evaluado:**", "- Capturas en `C:\\Users\\emacalupu\\Documents\\arp\\`.\n- **No evaluado:**"))
        self.assertTrue(any("ruta absoluta" in e for e in errores))

    def test_falta_seccion_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("## Criterios evaluados", "## Criterios"))
        self.assertTrue(any("Criterios evaluados" in e for e in errores))

    def test_valores_antiguos_son_aviso(self):
        texto = EJEMPLO.replace("target: implemented", "target: html").replace("result: fail", "result: inconclusive")
        errores, avisos = validar_texto(texto)
        self.assertEqual(errores, [])
        self.assertTrue(any("html" in a for a in avisos))
        errores, avisos = validar_texto(EJEMPLO.replace("result: fail", "result: pass_with_observations").replace("blocking: [H1, H2]", "blocking: []"))
        self.assertEqual(errores, [])
        self.assertTrue(any("pass-with-observations" in a for a in avisos))

    def test_sin_no_evaluado_es_aviso(self):
        texto = EJEMPLO.replace("- **No evaluado:** lector de pantalla real, zoom al 200 % y 400 %, táctil real y la carga real del logotipo.\n", "")
        texto = texto.replace("| Táctil real | no evaluado |", "| Táctil real | — |").replace(", el lector de pantalla y el zoom", "")
        errores, avisos = validar_texto(texto)
        self.assertEqual(errores, [])
        self.assertTrue(any("sin evaluar" in a for a in avisos))


class ConKb(unittest.TestCase):
    def test_enlazado_y_coincidente_pasa(self):
        self.assertEqual(con_kb(EJEMPLO, scr()), ([], []))

    def test_version_distinta_es_error(self):
        errores, _ = con_kb(EJEMPLO, scr(version="web-flotas c1b7b9a, DS 1.17.0"))
        self.assertTrue(any("version" in e for e in errores))

    def test_estado_que_no_corresponde_es_error(self):
        errores, _ = con_kb(EJEMPLO, scr(status="pass"))
        self.assertTrue(any("no corresponde" in e for e in errores))

    def test_sin_enlace_desde_la_scr_es_aviso(self):
        errores, avisos = con_kb(EJEMPLO, scr(report="design/accessibility/ARP-999-otro.md"))
        self.assertEqual(errores, [])
        self.assertTrue(any("ninguna SCR" in a for a in avisos))

    def test_pantalla_inexistente_y_captura_rota(self):
        errores, _ = con_kb(EJEMPLO.replace("screen: [SCR-092, SCR-093, SCR-094]", "screen: [SCR-092, SCR-097]"), scr(), capturas=False)
        self.assertTrue(any("SCR-097" in e for e in errores))
        self.assertTrue(any("enlace roto" in e for e in errores))


if __name__ == "__main__":
    unittest.main()
