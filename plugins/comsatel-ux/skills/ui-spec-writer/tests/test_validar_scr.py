import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import validar_scr  # noqa: E402

EJEMPLO = (RAIZ / "examples" / "SCR-092-094-resumido.md").read_text(encoding="utf-8")


def validar_texto(texto: str, nombre: str = "SCR-092-094-identidad.md"):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / nombre
        p.write_text(texto, encoding="utf-8")
        return validar_scr.validar(p)


class ValidarScr(unittest.TestCase):
    def test_ejemplo_pasa_sin_errores_ni_avisos(self):
        self.assertEqual(validar_texto(EJEMPLO), ([], []))

    def test_plantilla_pasa_una_vez_llenada(self):
        plantilla = (RAIZ / "templates" / "SCR.plantilla.md").read_text(encoding="utf-8")
        texto = (plantilla.replace("SCR-NNN", "SCR-097").replace("FLW-NNN", "FLW-054")
                 .replace("dsp-NNN", "dsp-009").replace("DEC-NNN", "DEC-005")
                 .replace("<por qué no hay investigación nueva y qué decisión vigente se reutiliza>",
                          "Reutiliza el editor de SCR-011 con las decisiones de DEC-005."))
        errores, _ = validar_texto(texto, "SCR-097-algo.md")
        self.assertEqual(errores, [])

    def test_id_distinto_del_archivo_es_error(self):
        errores, _ = validar_texto(EJEMPLO, "SCR-092-095-otro.md")
        self.assertTrue(any("no coincide" in e for e in errores))

    def test_sin_id_en_la_raiz_con_screens_es_aviso(self):
        errores, avisos = validar_texto(EJEMPLO.replace('id: "SCR-092-094"\n', ""))
        self.assertEqual(errores, [])
        self.assertTrue(any("sin `id` en la raíz" in a for a in avisos))

    def test_sin_etiqueta_dsp_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace(" dsp-009,", ""))
        self.assertTrue(any("dsp-NNN" in e for e in errores))

    def test_status_aprobado_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: draft", "status: approved"))
        self.assertTrue(any("status" in e for e in errores))

    def test_estado_base_omitido_es_error_y_no_aplica_pasa(self):
        errores, _ = validar_texto(EJEMPLO.replace("[default, loading, empty-no-aplica, error, disabled, confirmation]",
                                                   "[default, loading, error, disabled, confirmation]"))
        self.assertTrue(any("SCR-093" in e and "empty" in e for e in errores))

    def test_sin_estado_error_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("[default, loading, empty-no-aplica, error, disabled, confirmation]",
                                                   "[default, loading, empty-no-aplica, disabled, confirmation]"))
        self.assertTrue(any("`error`" in e for e in errores))

    def test_flow_invalido_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("    flow: FLW-052\n    requirements: [HU-01-14, AC-4",
                                                   "    flow: el editor\n    requirements: [HU-01-14, AC-4"))
        self.assertTrue(any("SCR-093" in e and "flow" in e for e in errores))

    def test_sin_wcag_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("[WCAG-2.2-AA, keyboard-nav, focus-visible]\n    components: [AppLayout, PageHeader, EmptyState]",
                                                   "[keyboard-nav]\n    components: [AppLayout, PageHeader, EmptyState]"))
        self.assertTrue(any("WCAG" in e for e in errores))

    def test_token_suelto_es_error_y_tkn_pasa(self):
        errores, _ = validar_texto(EJEMPLO.replace("[--color-background-canvas, --color-text-base-default]",
                                                   "['#0055FF', 16px]"))
        self.assertTrue(any("valores sueltos" in e for e in errores))
        errores, avisos = validar_texto(EJEMPLO.replace("[--color-background-canvas, --color-text-base-default]",
                                                        "[TKN-DS-001, TKN-DS-003]"))
        self.assertEqual((errores, avisos), ([], []))

    def test_referencia_externa_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: draft", "status: draft\nproject_ref: stitch-123"))
        self.assertTrue(any("project_ref" in e for e in errores))

    def test_figma_en_validation_figma_se_admite(self):
        bloque = ("validation:\n  figma:\n    file: https://www.figma.com/design/abc/flotas\n    node: \"1:2\"\n"
                  "    version: \"2026-11-28\"\n    approved_by: Enzo Macalupu\n    approved_at: 2026-11-28\n")
        en_la_raiz = EJEMPLO.replace("status: draft\n", "status: draft\n" + bloque, 1)
        en_screens = EJEMPLO.replace("  - id: SCR-092\n", "  - id: SCR-092\n" + "".join("    " + l + "\n" for l in bloque.splitlines()), 1)
        for texto in (en_la_raiz, en_screens):
            errores, _ = validar_texto(texto)
            self.assertFalse(any("referencia externa" in e for e in errores), errores)

    def test_figma_ref_suelto_sigue_siendo_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("  - id: SCR-092\n", "  - id: SCR-092\n    figma_ref: https://www.figma.com/design/abc\n", 1))
        self.assertTrue(any("figma_ref" in e and "validation.figma" in e for e in errores), errores)
        errores, _ = validar_texto(EJEMPLO.replace("status: draft\n", "status: draft\nfigma:\n  node: \"1:2\"\n", 1))
        self.assertTrue(any("`figma`" in e for e in errores), errores)

    def test_research_no_aplica_sin_motivo_es_error(self):
        texto = EJEMPLO.split("  motivo:")[0] + "screens:" + EJEMPLO.split("\nscreens:", 1)[1]
        errores, _ = validar_texto(texto)
        self.assertTrue(any("motivo" in e for e in errores))

    def test_decision_no_aplica_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("decision: DEC-005", "decision: no-aplica"))
        self.assertTrue(any("no admite no-aplica" in e for e in errores))

    def test_pantalla_sin_seccion_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("## SCR-094 — Acceso no disponible", "## Acceso no disponible"))
        self.assertTrue(any("SCR-094" in e and "sección" in e for e in errores))

    def test_pendiente_sin_id_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("[PENDIENTE: UXR-140-Q1]", "[PENDIENTE]"))
        self.assertTrue(any("PENDIENTE" in e for e in errores))

    def test_hex_en_el_cuerpo_es_error_pero_issue_no(self):
        errores, _ = validar_texto(EJEMPLO.replace("Exploración en baja fidelidad", "Color #0055FF. Exploración"))
        self.assertTrue(any("hex" in e for e in errores))
        errores, _ = validar_texto(EJEMPLO.replace("Exploración en baja fidelidad", "Comentarios en #272. Exploración"))
        self.assertEqual(errores, [])

    def test_px_es_aviso(self):
        errores, avisos = validar_texto(EJEMPLO.replace("se apilan", "se apilan bajo 600 px"))
        self.assertEqual(errores, [])
        self.assertTrue(any("px" in a for a in avisos))

    def test_una_pantalla_con_campos_en_la_raiz(self):
        texto = """---
id: "SCR-021"
type: Screen
title: "SCR-021 — Parámetros"
tags: [screen, dsp-004]
status: draft
flow: FLW-010
requirements: [HU-02-01, UXR-020]
required_states: [default, loading, empty, error, disabled]
responsive: [desktop]
a11y_requirements: [WCAG-2.2-AA, keyboard-nav]
components: [FormField]
tokens: [--layout-gap-lg]
research: {investigation: INV-004, decision: DEC-010}
---
# SCR-021 — Parámetros
## En 30 segundos
## Inventario del Design System y brechas
# Historial
"""
        self.assertEqual(validar_texto(texto, "SCR-021-parametros.md"), ([], []))


if __name__ == "__main__":
    unittest.main()
