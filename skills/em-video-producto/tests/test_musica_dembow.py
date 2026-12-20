"""Pruebas de scripts/componer_musica_dembow.mjs (generación WAV propia a 92 BPM)."""
import shutil
import struct
import subprocess
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SCRIPT = RAIZ / "scripts" / "componer_musica_dembow.mjs"


@unittest.skipUnless(shutil.which("node"), "hace falta node")
class MusicaDembow(unittest.TestCase):
    def test_genera_wav_valido_de_duracion_exacta(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            salida = tmp / "dembow.wav"
            r = subprocess.run(
                ["node", str(SCRIPT), str(salida), "4", "1.0", "3.0"],
                capture_output=True, text=True, check=True,
            )
            self.assertIn("92 BPM", r.stdout)
            datos = salida.read_bytes()
            self.assertEqual(datos[:4], b"RIFF")
            self.assertEqual(datos[8:12], b"WAVE")
            canales, sr = struct.unpack("<HI", datos[22:28])
            self.assertEqual(canales, 2)
            self.assertEqual(sr, 44100)
            self.assertEqual(len(datos), 44 + 44100 * 4 * 4)
        finally:
            shutil.rmtree(tmp)
