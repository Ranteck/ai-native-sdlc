import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/ai-native-sdlc/scripts/load-intent.sh"
INICIO = "Esta sesión viene de un resumen automático."


def evento(source, **campos):
    return json.dumps({"hook_event_name": "SessionStart", "source": source, **campos})


class LoadIntentTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.proyecto = Path(tmp.name)
        self.intent = self.proyecto / "intent" / "intent.md"
        self.intent.parent.mkdir()

    def hook(self, texto="", **kwargs):
        # kwargs replaces the piped text when a test needs a different file descriptor 0.
        if not kwargs:
            kwargs = {"input": texto.encode()}
        r = subprocess.run(
            ["sh", str(SCRIPT)], capture_output=True, timeout=10,
            env={**os.environ, "CLAUDE_PROJECT_DIR": str(self.proyecto)}, **kwargs,
        )
        self.assertEqual(r.returncode, 0, r.stderr.decode())
        return r.stdout.decode()

    def assert_recordatorio(self, salida):
        self.assertTrue(salida.startswith(INICIO), salida[:200])
        for parte in ("no aprueba nada", "pedí la aprobación antes de editar",
                      "seguí sin volver a pedirla", "turno-noche"):
            self.assertIn(parte, salida)

    def test_compact_antepone_el_recordatorio(self):
        self.intent.write_text("# Intención\n")
        hoy = self.hook()
        salida = self.hook(evento("compact"))
        self.assert_recordatorio(salida)
        self.assertTrue(salida.endswith(hoy))

    def test_compact_con_json_en_varias_lineas(self):
        self.assert_recordatorio(self.hook(json.dumps({"source": "compact"}, indent=2)))

    def test_otros_source_no_cambian_la_salida(self):
        self.intent.write_text("# Intención\n")
        hoy = self.hook()
        self.assertIn("# Intención", hoy)
        for source in ("startup", "resume", "clear"):
            self.assertEqual(self.hook(evento(source)), hoy, source)

    def test_sin_intent(self):
        self.assert_recordatorio(self.hook(evento("compact")))
        for source in ("startup", "resume", "clear"):
            self.assertEqual(self.hook(evento(source)), "", source)

    def test_intent_symlink(self):
        (self.proyecto / "otro.md").write_text("x\n")
        self.intent.symlink_to(self.proyecto / "otro.md")
        self.assert_recordatorio(self.hook(evento("compact")))
        self.assertEqual(self.hook(evento("startup")), "")

    def test_intent_no_regular(self):
        self.intent.mkdir()
        self.assert_recordatorio(self.hook(evento("compact")))
        self.assertEqual(self.hook(evento("startup")), "")

    def test_compact_en_otro_campo_no_dispara(self):
        self.intent.write_text("# Intención\n")
        hoy = self.hook()
        for stdin in (evento("startup", cwd="/x/compact"),
                      evento("startup", cwd="compact"),
                      evento("startup", cwd='/x/"source":"compact"')):
            self.assertEqual(self.hook(stdin), hoy, stdin)

    def test_total_bajo_el_tope(self):
        self.intent.write_text("x" * 8000)
        for i in range(400):
            feature = self.intent.parent / f"feature-con-un-nombre-largo-{i:03}"
            feature.mkdir()
            (feature / "intent.md").write_text("x\n")
        salida = self.hook(evento("compact"))
        self.assert_recordatorio(salida)
        self.assertLess(len(salida.encode()), 10000)
        self.assertIn("x" * 8000, salida)
        self.assertIn("La lista no entra completa", salida)

    def test_stdin_vacio_o_invalido(self):
        self.intent.write_text("# Intención\n")
        hoy = self.hook("")
        for stdin in ("no es json", '"source":"compact"', '{"source":"compact"',
                      "{}", '{"source":null}'):
            self.assertEqual(self.hook(stdin), hoy, stdin)

    def test_stdin_cerrado_o_terminal(self):
        self.intent.write_text("# Intención\n")
        hoy = self.hook()
        self.assertEqual(self.hook(preexec_fn=lambda: os.close(0)), hoy)
        maestro, esclavo = os.openpty()
        self.addCleanup(os.close, maestro)
        self.addCleanup(os.close, esclavo)
        self.assertEqual(self.hook(stdin=esclavo), hoy)


if __name__ == "__main__":
    unittest.main()
