"""Pruebas de build_uxs.py y validar_uxs.py sobre una KB mínima armada en una carpeta temporal."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
BUILD = RAIZ / "scripts" / "build_uxs.py"
sys.path.insert(0, str(RAIZ / "scripts"))
import validar_uxs  # noqa: E402

EJEMPLO = (RAIZ / "examples" / "UXS-007-resumido.md").read_text(encoding="utf-8")

SCOPE = """---
id: DSP-099
title: "DSP-099 — Paquete de prueba"
---
"""
UXR = """---
id: UXR-900
type: UX Requirement
title: "UXR-900 — Requisito de prueba"
tags: [ux-ui, dsp-099]
status: draft
---
# Open questions

| ID | Pregunta | Responsable | Prioridad | Bloquea | Estado |
|---|---|---|---|---|---|
| UXR-900-Q1 | ¿Texto final? | UX | Baja | No | Abierta |
"""
FLW = """---
id: FLW-900
type: User Flow
title: "FLW-900 — Flujo de prueba"
tags: [ux-ui, dsp-099]
status: draft
requirements: [HU-09-09, UXR-900]
screens: [SCR-900]
---
"""
SCR = """---
id: SCR-900
type: Screen
title: "SCR-900 — Pantalla de prueba"
tags: [ux-ui, screen, dsp-099]
status: draft
screens:
  - id: SCR-900
    flow: FLW-900
    requirements: [HU-09-09, UXR-900]
    required_states: [default, loading, empty-no-aplica, error, disabled]
    a11y_requirements: [WCAG-2.2-AA, keyboard-nav]
---
"""


def ib(estado="accepted", capturas=True):
    cap = "captures:\n  - design/explorations/IB-900/01-scr-900.png\n" if capturas else ""
    return f"""---
id: IB-900
type: Intent Brief
title: "IB-900 — Exploración de FLW-900"
tags: [exploracion, dsp-099]
status: {estado}
flow: FLW-900
screens: [SCR-900]
{cap}---
Explora FLW-900.
"""


def armar_kb(d: Path, con_scr=True, con_ib=True, estado_ib="accepted", capturas=True):
    archivos = {
        "requirements/scope-packs/DSP-099-paquete-de-prueba.md": SCOPE,
        "design/ux-requirements/UXR-900-prueba.md": UXR,
        "design/user-flows/FLW-900-prueba.md": FLW,
        "decisions/ux-ui/decisiones/DEC-900-prueba.md": "---\nid: DEC-900\nstatus: accepted\ntags: [dsp-099]\n---\nDSP-099 SCR-900\n",
    }
    if con_scr:
        archivos["design/screens/SCR-900-prueba.md"] = SCR
    if con_ib:
        archivos["design/explorations/IB-900-prueba.md"] = ib(estado_ib, capturas)
        (d / "design/explorations/IB-900").mkdir(parents=True, exist_ok=True)
        (d / "design/explorations/IB-900/01-scr-900.png").write_bytes(b"png")
    for rel, texto in archivos.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texto, encoding="utf-8")
    (d / "design/specs").mkdir(parents=True, exist_ok=True)


def correr(kb: Path, *args):
    r = subprocess.run([sys.executable, str(BUILD), str(kb), "--paquete", "DSP-099", "--fecha", "2026-11-28T10:00:00-05:00", *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout


def resumen(salida: str) -> dict:
    return json.loads(salida[salida.index("{"):])


class BuildUxs(unittest.TestCase):
    def test_sin_pantallas_se_detiene(self):
        with tempfile.TemporaryDirectory() as d:
            armar_kb(Path(d), con_scr=False)
            codigo, salida = correr(Path(d), "--dry-run")
        self.assertEqual(codigo, 1)
        self.assertIn("no tiene pantallas", salida)

    def test_crea_la_uxs_y_pasa_el_validador(self):
        with tempfile.TemporaryDirectory() as d:
            kb = Path(d)
            armar_kb(kb)
            codigo, salida = correr(kb, "--sin-indice", "--responsable", "Enzo Macalupu (UX/UI)")
            self.assertEqual(codigo, 0, salida)
            archivo = kb / resumen(salida)["archivo"]
            texto = archivo.read_text(encoding="utf-8")
            errores, _ = validar_uxs.validar(archivo)
        self.assertEqual(errores, [])
        self.assertIn("DEC-900", texto)
        self.assertIn("Exploración en baja fidelidad (fase 4, antes de la UXS)", texto)
        self.assertNotIn("(DD)", texto)

    def test_exploracion_validada_con_capturas_es_ready(self):
        with tempfile.TemporaryDirectory() as d:
            armar_kb(Path(d))
            _, salida = correr(Path(d), "--dry-run")
        self.assertEqual(resumen(salida)["veredictos"]["exploracion"], "READY")

    def test_exploracion_sin_capturas_es_conditional(self):
        with tempfile.TemporaryDirectory() as d:
            armar_kb(Path(d), capturas=False)
            _, salida = correr(Path(d), "--dry-run")
        self.assertEqual(resumen(salida)["veredictos"]["exploracion"], "CONDITIONAL")

    def test_sin_exploracion_es_not_ready(self):
        with tempfile.TemporaryDirectory() as d:
            armar_kb(Path(d), con_ib=False)
            _, salida = correr(Path(d), "--dry-run")
        self.assertEqual(resumen(salida)["veredictos"]["exploracion"], "NOT READY")

    def test_actualizar_no_sobrescribe_sin_salida(self):
        with tempfile.TemporaryDirectory() as d:
            kb = Path(d)
            armar_kb(kb)
            correr(kb, "--sin-indice")
            codigo, salida = correr(kb, "--actualizar")
            self.assertEqual(codigo, 1)
            self.assertIn("--salida", salida)
            with tempfile.TemporaryDirectory() as tmp:
                codigo, salida = correr(kb, "--actualizar", "--salida", tmp)
                self.assertEqual(codigo, 0, salida)
                self.assertEqual(len(list(Path(tmp).glob("UXS-*.md"))), 1)

    FIGMA = """    validation:
      figma:
        file: "https://www.figma.com/design/abc/flotas"
        node: "1:2"
        version: "2026-11-28"
        states_covered: [default, loading, error, disabled]
        breakpoints: [1440, 320]
        approved_by: Enzo Macalupu
        approved_at: 2026-11-28
---
"""

    def escribir_scr(self, kb: Path, texto: str):
        (kb / "design/screens/SCR-900-prueba.md").write_text(texto, encoding="utf-8")

    def escribir_hof(self, kb: Path, resultado: str):
        p = kb / "design/handoff/HOF-900-prueba.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"---\nid: HOF-900\nhandoff:\n  package: DSP-099\n  uxs: UXS-001\n  screens: [SCR-900]\n  result: {resultado}\n---\n", encoding="utf-8")

    def test_sin_prototipo_ni_hof_figma_y_desarrollo_not_ready(self):
        with tempfile.TemporaryDirectory() as d:
            kb = Path(d)
            armar_kb(kb)
            codigo, salida = correr(kb, "--sin-indice")
            self.assertEqual(codigo, 0, salida)
            r = resumen(salida)
            texto = (kb / r["archivo"]).read_text(encoding="utf-8")
        self.assertEqual(r["veredictos"]["figma"], "NOT READY")
        self.assertEqual(r["veredictos"]["desarrollo"], "NOT READY")
        self.assertEqual(r["sin_prototipo"], ["SCR-900"])
        self.assertNotIn("DTM", texto)
        self.assertNotIn("ianache", texto)
        # stitch-ui-generator se retiró el 2026-11-28: la UXS ya no lleva su fila ni su veredicto.
        self.assertNotIn("| Stitch |", texto)
        self.assertNotIn("stitch", r["veredictos"])
        self.assertIn("`em-ux-entrega-a-desarrollo` (handoff del paquete)", texto)

    def test_figma_aprobado_es_ready_y_se_ve_en_la_matriz(self):
        with tempfile.TemporaryDirectory() as d:
            kb = Path(d)
            armar_kb(kb)
            self.escribir_scr(kb, SCR.rsplit("---", 1)[0] + self.FIGMA)
            self.escribir_hof(kb, "READY")
            codigo, salida = correr(kb, "--sin-indice")
            self.assertEqual(codigo, 0, salida)
            r = resumen(salida)
            texto = (kb / r["archivo"]).read_text(encoding="utf-8")
            errores, _ = validar_uxs.validar(kb / r["archivo"])
        self.assertEqual(errores, [])
        self.assertEqual(r["veredictos"]["figma"], "READY")
        self.assertEqual(r["veredictos"]["desarrollo"], "READY")
        self.assertIn("| Figma 2026-11-28 |", texto)

    def test_codigo_validado_se_ve_en_la_matriz_y_hof_not_ready_no_pasa(self):
        with tempfile.TemporaryDirectory() as d:
            kb = Path(d)
            armar_kb(kb)
            self.escribir_scr(kb, SCR.replace("status: draft", "status: validated\nvalidation:\n  version: web-flotas abc123"))
            self.escribir_hof(kb, "NOT_READY")
            _, salida = correr(kb, "--sin-indice")
            r = resumen(salida)
            texto = (kb / r["archivo"]).read_text(encoding="utf-8")
        self.assertIn("| Código web-flotas abc123 |", texto)
        self.assertEqual(r["veredictos"]["figma"], "NOT READY")
        self.assertEqual(r["veredictos"]["desarrollo"], "NOT READY")
        self.assertEqual(r["handoff"], "NOT_READY")

    def test_segunda_uxs_se_bloquea(self):
        with tempfile.TemporaryDirectory() as d:
            kb = Path(d)
            armar_kb(kb)
            correr(kb, "--sin-indice")
            codigo, salida = correr(kb, "--sin-indice")
        self.assertEqual(codigo, 1)
        self.assertIn("ya tiene UXS", salida)


def validar_texto(texto: str, nombre: str = "UXS-007-dsp-009-identidad.md"):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / nombre
        p.write_text(texto, encoding="utf-8")
        return validar_uxs.validar(p)


class ValidarUxs(unittest.TestCase):
    def test_ejemplo_pasa(self):
        self.assertEqual(validar_texto(EJEMPLO), ([], []))

    def test_plantilla_pasa_una_vez_llenada(self):
        plantilla = (RAIZ / "templates" / "UXS.plantilla.md").read_text(encoding="utf-8")
        texto = (plantilla.replace("UXS-NNN", "UXS-007").replace("dsp-NNN", "dsp-009").replace("SCR-NNN", "SCR-092")
                 .replace("<veredicto>", "CONDITIONAL"))
        errores, _ = validar_texto(texto)
        self.assertEqual(errores, [])

    def test_status_approved_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: draft", "status: approved"))
        self.assertTrue(any("status" in e for e in errores))

    def test_accepted_con_validacion_pendiente_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("status: draft", "status: accepted"))
        self.assertTrue(any("pendiente" in e for e in errores))

    def test_falta_seccion_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("## 7. Registro de orquestación", "## Registro"))
        self.assertTrue(any("## 7." in e for e in errores))

    def test_sin_qa_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("| QA | **CONDITIONAL**", "| Pruebas | **CONDITIONAL**"))
        self.assertTrue(any("QA" in e for e in errores))

    def test_veredicto_invalido_es_error(self):
        errores, _ = validar_texto(EJEMPLO.replace("| Desarrollo | **CONDITIONAL**", "| Desarrollo | **CASI**"))
        self.assertTrue(any("Desarrollo" in e for e in errores))

    def test_sin_fila_de_exploracion_es_aviso(self):
        texto = "\n".join(l for l in EJEMPLO.splitlines() if not l.startswith("| Exploración en baja fidelidad"))
        errores, avisos = validar_texto(texto)
        self.assertEqual(errores, [])
        self.assertTrue(any("exploración" in a for a in avisos))

    def test_fila_antigua_de_claude_design_cuenta_como_exploracion(self):
        texto = EJEMPLO.replace("| Exploración en baja fidelidad (fase 4, antes de la UXS) |", "| Claude Design (exploración visual) |")
        self.assertEqual(validar_texto(texto), ([], []))

    def test_sin_dsp_es_error_y_dd_es_aviso(self):
        errores, _ = validar_texto(EJEMPLO.replace(" dsp-009,", ""))
        self.assertTrue(any("dsp-NNN" in e for e in errores))
        errores, avisos = validar_texto(EJEMPLO.replace("UXR-140-Q4 | Textos", "UXR-140-Q4 | Textos (DD)"))
        self.assertEqual(errores, [])
        self.assertTrue(any("DEC" in a for a in avisos))


if __name__ == "__main__":
    unittest.main()
