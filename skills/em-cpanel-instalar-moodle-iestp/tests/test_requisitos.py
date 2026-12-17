"""Pruebas del veredicto (sin red). Correr: py -3 -m unittest discover -s tests"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'scripts'))
from comun import MARCA_PUBLIC, htaccess_public, leer_env, sanitizar  # noqa: E402
from requisitos import OBLIGATORIAS, mejor_php, veredicto, version_mariadb  # noqa: E402

COMPLETO = OBLIGATORIAS + ['core', 'standard', 'zend opcache', 'exif', 'soap']


def base(**cambios):
    ev = {'instituto': 'prueba', 'disco': {'limite_gb': 500, 'usado_gb': 10, 'libre_gb': 490},
          'base_datos': 'mariadb 11.4.14', 'php_instalados': ['ea-php83', 'ea-php84'],
          'extensiones': {'ea84': list(COMPLETO)}}
    ev.update(cambios)
    return ev


class Veredicto(unittest.TestCase):
    def test_listo(self):
        r = veredicto(base())
        self.assertEqual(r['veredicto'], 'LISTO')
        self.assertEqual(r['php_elegido'], 'ea84')

    def test_sin_fpm_en_84_avisa(self):
        r = veredicto(base(php_por_dominio={'web': 'ea-php85', 'campus': 'ea-php84'},
                           php_fpm_por_dominio={'web': True, 'campus': False}))
        self.assertTrue(any('PHP-FPM' in x for x in r['avisos']))

    def test_fpm_en_84_no_avisa(self):
        r = veredicto(base(php_por_dominio={'web': 'ea-php85', 'aula': 'ea-php84'},
                           php_fpm_por_dominio={'web': True, 'aula': True}))
        self.assertFalse(any('PHP-FPM' in x for x in r['avisos']))

    def test_mariadb_vieja_bloquea(self):
        r = veredicto(base(base_datos='mariadb 10.6.21'))
        self.assertEqual(r['veredicto'], 'BLOQUEADO')
        self.assertTrue(any('10.6' in b for b in r['bloqueos']))

    def test_mysql_bloquea(self):
        self.assertIsNone(version_mariadb('mysql 8.0.36'))
        self.assertEqual(veredicto(base(base_datos='mysql 8.0.36'))['veredicto'], 'BLOQUEADO')

    def test_disco_bajo_bloquea(self):
        r = veredicto(base(disco={'limite_gb': 20, 'usado_gb': 6, 'libre_gb': 14}))
        self.assertEqual(r['veredicto'], 'BLOQUEADO')

    def test_disco_sin_limite(self):
        self.assertEqual(veredicto(base(disco={'sin_limite': True, 'usado_gb': 3}))['veredicto'], 'LISTO')

    def test_sin_prueba_de_extensiones_es_incompleto(self):
        self.assertEqual(veredicto(base(extensiones=None))['veredicto'], 'INCOMPLETO')

    def test_faltan_extensiones(self):
        mods = [m for m in COMPLETO if m not in ('intl', 'sodium', 'zip')]
        r = veredicto(base(extensiones={'alt84': mods}))
        self.assertEqual(r['veredicto'], 'BLOQUEADO')
        self.assertIn('intl', r['bloqueos'][0])

    def test_prefiere_ea_completo_sobre_alt_incompleto(self):
        ver, falta = mejor_php({'alt84': ['core', 'curl'], 'ea84': list(COMPLETO), 'ea85': list(COMPLETO)})
        self.assertEqual((ver, falta), ('ea84', []))

    def test_php_85_no_cuenta(self):
        r = veredicto(base(php_instalados=['ea-php85'], extensiones={'ea85': list(COMPLETO)}))
        self.assertEqual(r['veredicto'], 'BLOQUEADO')


class Comun(unittest.TestCase):
    def test_sanitizar_oculta_claves(self):
        t = sanitizar('--dbpass=Secreta123 password: otra token=abc')
        self.assertNotIn('Secreta123', t); self.assertNotIn('otra', t); self.assertNotIn('abc', t)

    def test_leer_env(self):
        p = RAIZ / 'tests' / '_tmp_prueba.txt'
        p.write_text('# comentario\nCPANEL_URL=https://h:2083\nVACIO=\n', encoding='utf-8')
        try:
            self.assertEqual(leer_env(p), {'CPANEL_URL': 'https://h:2083', 'VACIO': ''})
        finally:
            p.unlink()


class HtaccessPublic(unittest.TestCase):
    PLANTILLA = '# Moodle IESTP. El código está en ~/aula/moodle.\r\nOptions -Indexes\r\n'

    def test_vacio_pone_bloque_con_marca(self):
        r = htaccess_public('', self.PLANTILLA)
        self.assertTrue(r.startswith(MARCA_PUBLIC))
        self.assertIn('Options -Indexes', r)
        self.assertNotIn('\r', r)

    def test_conserva_lo_existente_y_agrega_al_final(self):
        r = htaccess_public('RewriteEngine On\n', self.PLANTILLA)
        self.assertTrue(r.startswith('RewriteEngine On\n\n' + MARCA_PUBLIC))

    def test_no_duplica(self):
        ya = htaccess_public('', self.PLANTILLA)
        self.assertIsNone(htaccess_public(ya, self.PLANTILLA))


class Ejemplos(unittest.TestCase):
    def correr(self, nombre):
        return subprocess.run([sys.executable, str(RAIZ / 'scripts' / 'veredicto.py'), str(RAIZ / 'examples' / nombre)],
                              capture_output=True, text=True, encoding='utf-8')

    def test_ejemplo_listo(self):
        r = self.correr('evaluacion-lista.json')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_ejemplo_bloqueado(self):
        r = self.correr('evaluacion-bloqueada.json')
        self.assertEqual(r.returncode, 1)
        self.assertIn('BLOQUEO', r.stdout)


if __name__ == '__main__':
    unittest.main()
