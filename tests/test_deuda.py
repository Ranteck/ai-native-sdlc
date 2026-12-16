import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/ai-native-sdlc/scripts/deuda"
HEADER = (
    "# Deuda técnica\n\n"
    "| Prioridad | Ítem | Tipo | Impacto | Riesgo | Esfuerzo | Origen | Intent |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
)


def row(prio, item, imp=1, ries=1, esf=1, intent="—"):
    return f"| {prio} | {item} | código | {imp} | {ries} | {esf} | intent/x/ | {intent} |\n"


class DeudaTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.archivo = Path(tmp.name) / "deuda.md"

    def run_deuda(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True
        )

    def agregar(self, item, imp=1, ries=1, esf=1, tipo="código", origen="intent/x/"):
        return self.run_deuda(
            "agregar", "--archivo", str(self.archivo), "--tipo", tipo,
            "--impacto", str(imp), "--riesgo", str(ries), "--esfuerzo", str(esf),
            "--origen", origen, "--item", item,
        )

    def items(self):
        filas = [l for l in self.archivo.read_text().splitlines()[4:] if l.startswith("|")]
        return [[c.strip() for c in f.strip("|").split("|")] for f in filas]

    def test_agrega_ordenado_por_prioridad(self):
        self.agregar("chico", 5, 5, 5)
        r = self.agregar("grande", 3, 5, 1)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "agregado"))
        filas = self.items()
        self.assertEqual([f[1] for f in filas], ["grande", "chico"])
        self.assertEqual([f[0] for f in filas], ["40", "10"])

    def test_repetido_no_duplica(self):
        self.agregar("Arreglar el parser")
        r = self.agregar("  arreglar   EL parser ")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "repetido"))
        self.assertEqual(len(self.items()), 1)

    def test_crea_archivo_con_encabezado(self):
        self.agregar("algo")
        self.assertTrue(self.archivo.read_text().startswith(HEADER))
        self.assertEqual(self.items()[0][7], "—")

    def test_rechaza_fuera_de_rango_sin_escribir(self):
        self.agregar("uno")
        antes = self.archivo.read_text()
        for imp, esf in ((6, 1), (0, 1), (1, 9)):
            r = self.agregar("otro", imp=imp, esf=esf)
            self.assertEqual(r.returncode, 2)
        r = self.agregar("otro", tipo="inventado")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(self.archivo.read_text(), antes)

    def test_rechaza_barra_y_salto(self):
        for item in ("a | b", "a\nb", "   "):
            r = self.agregar(item)
            self.assertEqual(r.returncode, 2, item)
        self.assertFalse(self.archivo.exists())

    def test_fila_ilegible_no_escribe(self):
        self.archivo.write_text(HEADER + row(10, "ok") + "| roto | solo dos |\n")
        antes = self.archivo.read_text()
        r = self.agregar("nuevo")
        self.assertEqual(r.returncode, 1)
        self.assertIn("fila 2 ilegible", r.stderr)
        self.assertEqual(self.archivo.read_text(), antes)

    def test_reordena_archivo_desordenado(self):
        self.archivo.write_text(
            HEADER + row(6, "bajo", 1, 2, 4) + row(40, "alto", 3, 5, 1) + row(20, "medio", 2, 3, 2)
        )
        self.assertEqual(self.agregar("nuevo", 1, 1, 5).returncode, 0)
        self.assertEqual([f[1] for f in self.items()], ["alto", "medio", "bajo", "nuevo"])

    def test_vincular_marca_intent(self):
        self.agregar("algo")
        r = self.run_deuda(
            "vincular", "--archivo", str(self.archivo), "--item", "ALGO",
            "--intent", "intent/y/intent.md",
        )
        self.assertEqual(r.returncode, 0)
        self.assertEqual(self.items()[0][7], "intent/y/intent.md")

    def test_vincular_inexistente_falla(self):
        self.agregar("algo")
        antes = self.archivo.read_text()
        r = self.run_deuda(
            "vincular", "--archivo", str(self.archivo), "--item", "otra cosa",
            "--intent", "intent/y/intent.md",
        )
        self.assertEqual(r.returncode, 1)
        self.assertEqual(self.archivo.read_text(), antes)


if __name__ == "__main__":
    unittest.main()
