import ast
import itertools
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
ESTADO = Path(__file__).resolve().parents[2] / "supervisar/skills/supervisar/scripts/estado"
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

    def test_conserva_texto_fuera_de_la_tabla(self):
        _, texto = self.agregar(HEADER + ROW + "\nNota: no borrar esto\n")
        self.assertIn("Nota: no borrar esto", texto)

    def test_no_pierde_fila_con_sangria(self):
        _, texto = self.agregar(HEADER + " " + ROW)
        self.assertIn("Uno", texto)

    def test_repetido_con_normalizacion_unicode(self):
        _, texto = self.agregar(HEADER + "| 9 | Café | código | 1 | 2 | 3 | intent/x/ | — |\n",
                                unicodedata.normalize("NFD", "Café"))
        self.assertEqual(texto.count("Caf"), 1)

    def test_normaliza_o_rechaza_numero_no_canonico(self):
        resultado, texto = self.agregar(HEADER + ROW.replace("| 1 | 2 | 3 |", "| ３ | 2 | 3 |"))
        self.assertTrue(resultado.returncode != 0 or "３" not in texto)

    def test_acepta_separador_con_alineacion(self):
        encabezado = HEADER.replace("| --- | --- |", "|:---|:---:|", 1)
        resultado, _ = self.agregar(encabezado + ROW)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)


def cargar_debt():
    # `estado` no se puede importar (ejecuta main): se extrae solo la función.
    fuente = ESTADO.read_text(encoding="utf-8")
    nodo = next(n for n in ast.parse(fuente).body if isinstance(n, ast.FunctionDef) and n.name == "debt")
    espacio = {"Path": Path, "unicodedata": unicodedata}
    exec(ast.get_source_segment(fuente, nodo), espacio)
    return espacio["debt"]


def fila(prio, item, imp="1", intent="—", ries="1", esf="1"):
    return f"| {prio} | {item} | código | {imp} | {ries} | {esf} | intent/x/ | {intent} |\n"


class LecturaCompartidaTest(unittest.TestCase):
    """`deuda` y `estado` leen el mismo deuda.md: deben coincidir en válido/ilegible y en los ítems abiertos."""

    CASOS = {
        "superindice": HEADER + fila("²", "a"),
        "fullwidth": HEADER + fila("5", "a", imp="３"),
        "sangria": HEADER + " " + fila("5", "a"),
        "alineacion": HEADER.replace("| --- | --- |", "|:---|:---:|", 1) + fila("5", "a"),
        "prioridad_mucho": HEADER + fila("mucho", "a"),
        "repetida": HEADER + fila("5", "Café") + fila("5", "  CAFÉ "),
        "intent_vacio": HEADER + fila("5", "a", intent=""),
        "otra_tabla_debajo": HEADER + fila("5", "a") + "\nNota\n| x | y |\n| - | - |\n| roto | fila |\n",
        "sin_encabezado": "| 5 | a | código | 1 | 1 | 1 | intent/x/ | — |\n",
    }

    def test_misma_decision_e_items(self):
        for nombre, texto in self.CASOS.items():
            with self.subTest(nombre), tempfile.TemporaryDirectory() as tmp:
                raiz = Path(tmp)
                (raiz / "intent").mkdir()
                archivo = raiz / "intent/deuda.md"
                archivo.write_text(texto, encoding="utf-8")
                estado = cargar_debt()(raiz)
                r = subprocess.run(
                    [sys.executable, str(SCRIPT), "agregar", "--archivo", str(archivo), "--tipo", "código",
                     "--impacto", "1", "--riesgo", "1", "--esfuerzo", "1", "--origen", "o", "--item", "nuevo"],
                    capture_output=True, text=True)
                self.assertEqual(r.returncode == 1, bool(estado["invalid"]), (r.stderr, estado))
                if r.returncode == 0:
                    bloque = list(itertools.takewhile(lambda l: l.strip().startswith("|"),
                                                      archivo.read_text(encoding="utf-8").splitlines()[3:]))
                    abiertos = [[c.strip() for c in l.strip().strip("|").split("|")] for l in bloque[1:]]
                    deuda = {f[1] for f in abiertos if f[7] == "—" and f[1] != "nuevo"}
                    self.assertEqual(deuda, {fila_["item"] for fila_ in estado["top"]})
                else:
                    self.assertEqual(archivo.read_text(encoding="utf-8"), texto)
