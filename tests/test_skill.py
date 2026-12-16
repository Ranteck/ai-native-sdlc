import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1] / "skills" / "ai-native-sdlc"
SKILL = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")


class SkillTest(unittest.TestCase):
    def test_plan_template_tiene_entrega_y_vuelta_atras(self):
        plan = SKILL.split("## Escribir plan.md", 1)[1].split("## Guarda contra el desvío", 1)[0]
        self.assertIn("## Entrega y vuelta atrás", plan)
        for linea in ("Antes de la prueba final:", "Después del merge:", "Comprobación:",
                      "Señal para volver atrás:", "Cómo deshacer:", "No aplica:"):
            self.assertIn(linea, plan)

    def test_decision_tiene_los_campos(self):
        decision = (SKILL_DIR / "assets" / "decision.md").read_text(encoding="utf-8")
        for campo in ("Contexto", "Opciones", "Pros", "Contras", "Elegida", "por qué",
                      "Consecuencias", "Quién decidió", "Estado:"):
            self.assertIn(campo, decision)

    def test_skill_nombra_deuda_y_causa(self):
        self.assertIn("scripts/deuda", SKILL)
        self.assertIn("deuda · <tipo> · impacto <n> · riesgo <n> · esfuerzo <n> · <ítem>", SKILL)
        self.assertIn("causa: <qué la produjo> · cambio: <qué cambiamos para que no se repita>", SKILL)


if __name__ == "__main__":
    unittest.main()
