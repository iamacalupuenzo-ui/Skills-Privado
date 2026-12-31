import copy
import datetime as dt
import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from validar_propuesta import feriados_peru, pascua, validar, vence  # noqa: E402

EJEMPLO = json.loads((RAIZ / "examples" / "propuesta-panaderia.json").read_text(encoding="utf-8"))


def errores(cambio):
    datos = copy.deepcopy(EJEMPLO)
    cambio(datos)
    return "\n".join(validar(datos)[0])


class Validez(unittest.TestCase):
    def test_tres_habiles_saltan_fin_de_semana_y_feriado(self):
        self.assertEqual(vence(dt.date(2026, 12, 30)), dt.date(2027, 1, 5))

    def test_semana_santa(self):
        self.assertEqual(pascua(2027), dt.date(2027, 3, 28))
        self.assertIn(dt.date(2027, 3, 25), feriados_peru(2027))
        self.assertEqual(vence(dt.date(2027, 3, 24)), dt.date(2027, 3, 31))

    def test_feriado_extra(self):
        self.assertEqual(vence(dt.date(2026, 12, 30), extra=["2026-12-31"]), dt.date(2027, 1, 6))


class Reglas(unittest.TestCase):
    def test_ejemplo_sin_errores_ni_avisos(self):
        self.assertEqual(validar(EJEMPLO), ([], []))

    def test_sin_precio(self):
        self.assertIn("pídela a Enzo", errores(lambda d: d["inversion"].pop("total")))
        self.assertIn("fuente_precio", errores(lambda d: d["inversion"].pop("fuente_precio")))

    def test_precio_por_partida(self):
        self.assertIn("un solo total", errores(lambda d: d["inversion"]["conceptos"].append("Diseño S/ 400")))

    def test_igv(self):
        self.assertIn("sin IGV", errores(lambda d: d["inversion"].update(intro="Precio más IGV")))

    def test_sin_leer_web(self):
        self.assertIn("web y los términos", errores(lambda d: d["investigacion"].pop("terminos")))

    def test_rebaja_sin_recorte(self):
        def rebaja(d):
            d.update(version=2, anterior={"total": 1500})
        self.assertIn("rebaja sin cambios", errores(rebaja))

    def test_firma_con_otro_monto(self):
        self.assertIn("no coincide", errores(lambda d: d.update(aprobacion={"monto": 900, "fecha": "2026-12-30"})))

    def test_menosprecio_es_aviso(self):
        datos = copy.deepcopy(EJEMPLO)
        datos["propuesta"]["intro"] = "Esto es muy fácil."
        self.assertTrue(validar(datos)[1])


class Html(unittest.TestCase):
    def test_seis_paginas_sin_marcas_y_sin_firma(self):
        from generar_propuesta import construir
        contacto = json.loads((RAIZ / "examples" / "contacto.ejemplo.json").read_text(encoding="utf-8"))
        doc = construir(EJEMPLO, contacto, RAIZ / "examples")
        self.assertEqual(doc.count('<section class="h'), 6)
        self.assertNotIn("@@", doc)
        self.assertNotIn('class="fm"', doc)
        self.assertIn("hasta el 5 de enero de 2027", doc)


if __name__ == "__main__":
    unittest.main()
