import subprocess
import sys
import tempfile
import unittest
import unicodedata
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/ai-native-sdlc/scripts/deuda"
HEADER = (
    "# Deuda técnica\n\n"
    "| Prioridad | Ítem | Tipo | Impacto | Riesgo | Esfuerzo | Origen | Intent |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
)
ROW = "| 9 | Uno | código | 1 | 2 | 3 | intent/x/ | — |\n"


class DeudaAdversarioTest(unittest.TestCase):
    def agregar(self, contenido, item="Dos"):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        archivo = Path(tmp.name) / "deuda.md"
        archivo.write_text(contenido, encoding="utf-8")
        resultado = subprocess.run(
            [sys.executable, str(SCRIPT), "agregar", "--archivo", str(archivo), "--tipo", "código",
             "--impacto", "1", "--riesgo", "1", "--esfuerzo", "1", "--origen", "intent/x/", "--item", item],
            capture_output=True, text=True)
        return resultado, archivo.read_text(encoding="utf-8")

    @unittest.expectedFailure  # pierde datos: el texto fuera de la tabla se borra al reescribir
    def test_conserva_texto_fuera_de_la_tabla(self):
        _, texto = self.agregar(HEADER + ROW + "\nNota: no borrar esto\n")
        self.assertIn("Nota: no borrar esto", texto)

    @unittest.expectedFailure  # pierde datos: una fila con sangría se descarta en silencio
    def test_no_pierde_fila_con_sangria(self):
        _, texto = self.agregar(HEADER + " " + ROW)
        self.assertIn("Uno", texto)

    @unittest.expectedFailure  # molesta: "é" compuesta y descompuesta no se detectan como el mismo ítem
    def test_repetido_con_normalizacion_unicode(self):
        _, texto = self.agregar(HEADER + "| 9 | Café | código | 1 | 2 | 3 | intent/x/ | — |\n",
                                unicodedata.normalize("NFD", "Café"))
        self.assertEqual(texto.count("Caf"), 1)

    @unittest.expectedFailure  # corrompe: "+3" y "３" pasan como número y quedan tal cual en la tabla
    def test_normaliza_o_rechaza_numero_no_canonico(self):
        resultado, texto = self.agregar(HEADER + ROW.replace("| 1 | 2 | 3 |", "| ３ | 2 | 3 |"))
        self.assertTrue(resultado.returncode != 0 or "３" not in texto)

    @unittest.expectedFailure  # molesta: el separador alineado `|:---|` es Markdown válido y se rechaza
    def test_acepta_separador_con_alineacion(self):
        encabezado = HEADER.replace("| --- | --- |", "|:---|:---:|", 1)
        resultado, _ = self.agregar(encabezado + ROW)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
