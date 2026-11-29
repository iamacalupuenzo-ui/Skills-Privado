"""Pruebas de validar_prt.py con el ejemplo, la plantilla y una KB mínima en una carpeta temporal."""
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import validar_prt  # noqa: E402

EJEMPLO = (RAIZ / "examples" / "PRT-004-resumido.md").read_text(encoding="utf-8")
NOMBRE = "PRT-004-dsp-009-identidad-visual.md"

SCR = """---
id: "SCR-092-094"
type: Screen
status: STATUS
screens:
  - {id: SCR-092, flow: FLW-052, required_states: [default, loading, empty-no-aplica, error, disabled, heredada, parcial, personalizada, sin-elemento-propio, contraste-insuficiente, cambio-concurrente, permiso-perdido, sesion-vencida, salir-con-cambios]}
  - {id: SCR-093, flow: FLW-052, required_states: [default, loading, empty-no-aplica, error, disabled, confirmation, con-cambios-sin-guardar]}
  - {id: SCR-094, flow: FLW-052, required_states: [default, loading-no-aplica, empty-no-aplica, error, disabled-no-aplica, unauthorized, funcion-no-habilitada]}
---
"""
SCR_B = """---
id: "SCR-095-096"
type: Screen
status: draft
screens:
  - {id: SCR-095, flow: FLW-053, required_states: [default, loading, empty-no-aplica, error, disabled, contraste-insuficiente, cambio-concurrente, permiso-perdido, sesion-vencida, salir-con-cambios]}
  - {id: SCR-096, flow: FLW-053, required_states: [default, loading-no-aplica, empty-no-aplica, error, disabled-no-aplica, unauthorized]}
---
"""


def validar_texto(texto: str, nombre: str = NOMBRE):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / nombre
        p.write_text(texto, encoding="utf-8")
        return validar_prt.validar(p)


def con_kb(texto: str, status="draft", uxs=True):
    with tempfile.TemporaryDirectory() as d:
        kb = Path(d)
        for carpeta in ("design/plan", "design/screens", "design/specs"):
            (kb / carpeta).mkdir(parents=True)
        (kb / "design/screens/SCR-092-094-idv.md").write_text(SCR.replace("STATUS", status), encoding="utf-8")
        (kb / "design/screens/SCR-095-096-idv.md").write_text(SCR_B, encoding="utf-8")
        if uxs:
            (kb / "design/specs/UXS-007-dsp-009.md").write_text("---\nid: UXS-007\n---\n", encoding="utf-8")
        p = kb / "design/plan" / NOMBRE
        p.write_text(texto, encoding="utf-8")
        return validar_prt.validar(p, kb)


class Forma(unittest.TestCase):
    def test_ejemplo_pasa(self):
        self.assertEqual(validar_texto(EJEMPLO), ([], []))

    def test_plantilla_pasa_una_vez_llenada(self):
        plantilla = (RAIZ / "templates" / "PRT.plantilla.md").read_text(encoding="utf-8")
        texto = plantilla.replace("PRT-NNN", "PRT-004").replace("SCR-NNN", "SCR-092").replace("UXS-NNN", "UXS-007")
        texto = texto.replace("DSP-NNN", "DSP-009").replace("dsp-NNN", "dsp-009")
        errores, _ = validar_texto(texto)
        self.assertEqual(errores, [])

    def test_pantallas_como_texto_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("screens: [SCR-092, SCR-093, SCR-094, SCR-095, SCR-096]", 'screens: "SCR-092 a SCR-096"'))
        self.assertTrue(any("prototype.screens" in e for e in errores))

    def test_pantalla_sin_subseccion_o_sin_fila_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("### SCR-096 — Sin acceso a la identidad base", "### Sin acceso"))
        self.assertTrue(any("SCR-096: falta su «### SCR-096»" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO.replace("| SCR-095, SCR-096 |", "| Producto |"))
        self.assertTrue(any("SCR-095: falta su fila" in e for e in errores))

    def test_estado_fuera_de_la_lista_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("| Por validar: ARP-056", "| Casi lista: ARP-056"))
        self.assertTrue(any("Casi lista" in e for e in errores))

    def test_por_validar_sin_arp_es_aviso(self):
        texto = EJEMPLO.replace("Por validar: ARP-056 en fail (H1 a H5: error de nombre no anunciado, borde del campo, mensajes contradictorios, título que no es encabezado, menú de la cuenta) y falta la prueba de Enzo", "Por validar: falta la prueba de Enzo")
        errores, avisos = validar_texto(texto)
        self.assertEqual(errores, [])
        self.assertTrue(any("SCR-095: Por validar sin un ARP" in a for a in avisos))

    def test_pintar_pendiente_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("Construye con los textos provisionales de la SCR", "Construye la opción simple con el rótulo visible PENDIENTE UXR-140-Q1"))
        self.assertTrue(any("PENDIENTE" in e for e in errores))

    def test_url_de_dev_y_ruta_absoluta_son_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("## Datos simulados", "Probado en https://flotas-dev.comsatel.com.pe/identidad.\n\n## Datos simulados"))
        self.assertTrue(any("DEV o QA" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO.replace("## Datos simulados", "Capturas en `C:\\Users\\emacalupu\\Desktop\\`.\n\n## Datos simulados"))
        self.assertTrue(any("ruta absoluta" in e for e in errores))

    def test_falta_seccion_e_id_distinto(self):
        errores, _ = validar_texto(EJEMPLO.replace("## Cambios devueltos a la documentación", "## Cambios"))
        self.assertTrue(any("Cambios devueltos" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO, "PRT-005-otro.md")
        self.assertTrue(any("no coincide" in e for e in errores))

    def test_status_approved_y_sin_etiqueta_son_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: active", "status: approved"))
        self.assertTrue(any("status" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO.replace("tags: [ux-ui, prototipo, dsp-009, identidad-visual]", "tags: [ux-ui, prototipo]"))
        self.assertTrue(any("dsp-009" in e for e in errores))

    def test_closed_con_pantallas_sin_validar_es_aviso(self):
        _, avisos = validar_texto(EJEMPLO.replace("status: active", "status: closed"))
        self.assertTrue(any("closed" in a for a in avisos))


class ConKb(unittest.TestCase):
    def test_ejemplo_pasa_con_la_kb(self):
        self.assertEqual(con_kb(EJEMPLO), ([], []))

    def test_estado_de_la_scr_que_falta_es_error(self):
        errores, _ = con_kb(EJEMPLO.replace("sin-elemento-propio, ", ""))
        self.assertTrue(any("SCR-092: el estado «sin-elemento-propio»" in e for e in errores))

    def test_estado_no_aplica_no_se_exige(self):
        errores, _ = con_kb(EJEMPLO)
        self.assertFalse(any("no-aplica" in e for e in errores))

    def test_validado_sin_scr_validada_es_error(self):
        texto = EJEMPLO.replace("| Por validar: ARP-055", "| Validado: ARP-055")
        errores, _ = con_kb(texto)
        self.assertTrue(any("sigue en «draft»" in e for e in errores))
        errores, _ = con_kb(texto, status="validated")
        self.assertEqual(errores, [])

    def test_sin_uxs_es_error(self):
        errores, _ = con_kb(EJEMPLO, uxs=False)
        self.assertTrue(any("design/specs" in e for e in errores))


if __name__ == "__main__":
    unittest.main()
