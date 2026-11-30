"""Pruebas de validar_hof.py con el ejemplo, la plantilla y una KB mínima en una carpeta temporal."""
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import validar_hof  # noqa: E402

EJEMPLO = (RAIZ / "examples" / "HOF-001-resumido.md").read_text(encoding="utf-8")
NOMBRE = "HOF-001-dsp-009-identidad-visual.md"
VERSION = "web-flotas c1b7b9a + microui-monitoring 7d8cfc8, DS 1.17.0"

# Un HOF de una sola pantalla, para probar la preparación calculada.
HOF_UNA = """---
okf_version: "0.2"
id: HOF-001
type: UX Development Handoff
title: "HOF-001 — Pase de DSP-009"
tags: [ux-ui, handoff, dsp-009]
status: draft
generated: {by: "em-ux-entrega-a-desarrollo/2.0", at: "2026-11-28T21:30:00-05:00"}
handoff:
  package: DSP-009
  uxs: UXS-007
  screens: [SCR-092]
  result: RESULTADO
  blocking: BLOQUEOS
  conditions: CONDICIONES
  human_review: {status: pending, reviewer: Enzo Macalupu}
---

## En 30 segundos

Resumen.

## Prototipo aprobado

| Pantalla | Prototipo y versión | Preparación |
|---|---|---|
| SCR-092 | Código | — |

## Qué construir o conectar

Detalle.

## Bloqueos y condiciones

| ID | Qué falta y quién lo resuelve | Efecto |
|---|---|---|
| B1 | Algo | Impide el pase |
| C1 | Algo | No impide el pase |

## Revisión humana

Pendiente.
"""


def hof(resultado="READY", bloqueos="[]", condiciones="[]"):
    return HOF_UNA.replace("RESULTADO", resultado).replace("BLOQUEOS", bloqueos).replace("CONDICIONES", condiciones)


def scr(extra: str, status="validated", estados="[default, error, empty-no-aplica]"):
    return f"""---
id: "SCR-092-094"
type: Screen
tags: [ux-ui, screen, dsp-009]
status: {status}
screens:
  - id: SCR-092
    flow: FLW-052
    required_states: {estados}
{extra}---
"""


VALIDADO = f"""iteration:
  version: "{VERSION}"
validation:
  by: Enzo Macalupu
  date: 2026-11-28
  browser: Chrome local
  version: "{VERSION}"
  screenshot: design/evidence/idv/01.png
  accessibility:
    target: implemented
    status: pass
    report: design/accessibility/ARP-055-x.md
    version: "{VERSION}"
"""

FIGMA = """validation:
  figma:
    file: "https://www.figma.com/design/abc/idv"
    node: "12:34"
    version: "2026-11-27"
    states_covered: ESTADOS
    approved_by: Enzo Macalupu
    approved_at: 2026-11-28
"""

ARP = f"""---
id: ARP-055
type: Accessibility Report
a11y_review:
  screen: [SCR-092]
  target: implemented
  result: RESULTADO
  version: "{VERSION}"
---
"""


def validar_texto(texto: str, nombre: str = NOMBRE):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / nombre
        p.write_text(texto, encoding="utf-8")
        return validar_hof.validar(p)


def con_kb(texto_hof: str, texto_scr: str, arp="pass", uxs=True, captura=True):
    with tempfile.TemporaryDirectory() as d:
        kb = Path(d)
        for carpeta in ("design/handoff", "design/screens", "design/specs", "design/accessibility", "design/evidence/idv"):
            (kb / carpeta).mkdir(parents=True)
        (kb / "design/screens/SCR-092-094-idv.md").write_text(texto_scr, encoding="utf-8")
        (kb / "design/accessibility/ARP-055-x.md").write_text(ARP.replace("RESULTADO", arp), encoding="utf-8")
        if uxs:
            (kb / "design/specs/UXS-007-dsp-009.md").write_text("---\nid: UXS-007\n---\n", encoding="utf-8")
        if captura:
            (kb / "design/evidence/idv/01.png").write_bytes(b"png")
        p = kb / "design/handoff" / NOMBRE
        p.write_text(texto_hof, encoding="utf-8")
        return validar_hof.validar(p, kb)


class Forma(unittest.TestCase):
    def test_ejemplo_pasa(self):
        self.assertEqual(validar_texto(EJEMPLO), ([], []))

    def test_plantilla_pasa_una_vez_llenada(self):
        plantilla = (RAIZ / "templates" / "HOF.plantilla.md").read_text(encoding="utf-8")
        texto = plantilla.replace("HOF-NNN", "HOF-001").replace("SCR-NNN", "SCR-092").replace("UXS-NNN", "UXS-007")
        texto = texto.replace("DSP-NNN", "DSP-009").replace("dsp-NNN", "dsp-009")
        errores, _ = validar_texto(texto)
        self.assertEqual(errores, [])

    def test_pantallas_como_texto_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("screens: [SCR-092, SCR-093, SCR-094, SCR-095, SCR-096]", 'screens: "SCR-092 a SCR-096"'))
        self.assertTrue(any("handoff.screens" in e for e in errores))

    def test_not_ready_sin_bloqueos_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("blocking: [B1, B2, B3]", "blocking: []"))
        self.assertTrue(any("sin bloqueos" in e for e in errores))

    def test_ready_con_bloqueos_o_condiciones_es_error(self):
        errores, _ = validar_texto(hof("READY", "[B1]"))
        self.assertTrue(any("con bloqueos" in e for e in errores))
        errores, _ = validar_texto(hof("READY", "[]", "[C1]"))
        self.assertTrue(any("es CONDITIONAL" in e for e in errores))

    def test_conditional_sin_condiciones_es_error(self):
        errores, _ = validar_texto(hof("CONDITIONAL"))
        self.assertTrue(any("sin condiciones" in e for e in errores))

    def test_bloqueo_fuera_de_la_tabla_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("blocking: [B1, B2, B3]", "blocking: [B1, B9]"))
        self.assertTrue(any("B9" in e for e in errores))

    def test_aprobado_sin_fecha_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("human_review: {status: pending, reviewer: Enzo Macalupu}", "human_review: {status: approved}"))
        self.assertTrue(any("approved" in e for e in errores))

    def test_status_approved_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: draft", "status: approved"))
        self.assertTrue(any("status" in e for e in errores))

    def test_sin_uxs_o_paquete_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("uxs: UXS-007", "uxs: ninguna"))
        self.assertTrue(any("UXS" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO.replace("tags: [ux-ui, handoff, dsp-009, identidad-visual]", "tags: [ux-ui, handoff]"))
        self.assertTrue(any("dsp-009" in e for e in errores))

    def test_pantalla_sin_prototipo_en_la_tabla_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("| SCR-095, SCR-096 |", "| Producto |"))
        self.assertTrue(any("SCR-095" in e for e in errores))

    def test_falta_seccion_y_ruta_absoluta(self):
        errores, _ = validar_texto(EJEMPLO.replace("## Bloqueos y condiciones", "## Pendientes"))
        self.assertTrue(any("Bloqueos y condiciones" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO.replace("## Revisión humana", "Capturas en `C:\\Users\\emacalupu\\Desktop\\`.\n\n## Revisión humana"))
        self.assertTrue(any("ruta absoluta" in e for e in errores))


class ConKb(unittest.TestCase):
    def test_codigo_validado_es_ready(self):
        errores, avisos = con_kb(hof("READY"), scr(VALIDADO))
        self.assertEqual(errores, [])
        self.assertTrue(any("SCR-092: READY" in a for a in avisos))

    def test_ready_sin_validado_es_error(self):
        errores, _ = con_kb(hof("READY"), scr(VALIDADO, status="in_construction"))
        self.assertTrue(any("mejor que lo que muestran" in e for e in errores))

    def test_arp_que_falla_o_captura_ausente_no_es_ready(self):
        errores, _ = con_kb(hof("READY"), scr(VALIDADO), arp="fail")
        self.assertTrue(any("mejor que lo que muestran" in e for e in errores))
        errores, _ = con_kb(hof("READY"), scr(VALIDADO), captura=False)
        self.assertTrue(any("mejor que lo que muestran" in e for e in errores))

    def test_figma_aprobado_completo_es_ready(self):
        errores, _ = con_kb(hof("READY"), scr(FIGMA.replace("ESTADOS", "[default, error]"), status="draft"))
        self.assertEqual(errores, [])

    def test_figma_sin_estados_es_conditional(self):
        errores, avisos = con_kb(hof("READY"), scr(FIGMA.replace("ESTADOS", "[default]"), status="draft"))
        self.assertTrue(any("mejor que lo que muestran" in e for e in errores))
        errores, _ = con_kb(hof("CONDITIONAL", "[]", "[C1]"), scr(FIGMA.replace("ESTADOS", "[default]"), status="draft"))
        self.assertEqual(errores, [])

    def test_figma_sin_aprobacion_no_cuenta(self):
        sin = FIGMA.replace("ESTADOS", "[default, error]").replace("    approved_by: Enzo Macalupu\n", "")
        errores, _ = con_kb(hof("READY"), scr(sin, status="draft"))
        self.assertTrue(any("mejor que lo que muestran" in e for e in errores))

    def test_mas_estricto_que_lo_calculado_es_aviso(self):
        errores, avisos = con_kb(hof("NOT_READY", "[B1]"), scr(VALIDADO))
        self.assertEqual(errores, [])
        self.assertTrue(any("más estricto" in a for a in avisos))

    def test_sin_uxs_es_error(self):
        errores, _ = con_kb(hof("READY"), scr(VALIDADO), uxs=False)
        self.assertTrue(any("design/specs" in e for e in errores))


if __name__ == "__main__":
    unittest.main()
