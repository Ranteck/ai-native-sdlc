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

    def test_intent_pide_medida_y_marca_preguntas_previas_al_spec(self):
        intent = SKILL.split("## Escribir intent.md", 1)[1].split("## Escribir spec.md", 1)[0]
        self.assertIn("el umbral y cuándo se mira", intent)
        self.assertIn("marcá lo que hay que responder antes del spec", intent)

    def test_spec_exige_preguntas_resueltas_y_criterio_por_req(self):
        spec = SKILL.split("## Escribir spec.md", 1)[1].split("## Escribir plan.md", 1)[0]
        self.assertIn("con respuesta a las preguntas que marca como previas al spec", spec)
        self.assertIn("las demás se responden en el spec o pasan a Concerns", spec)
        self.assertIn("Cada REQ lleva al menos un criterio de aceptación observable", spec)

    def test_decision_tiene_los_campos(self):
        decision = (SKILL_DIR / "assets" / "decision.md").read_text(encoding="utf-8")
        for campo in ("Contexto", "Opciones", "Pros", "Contras", "Elegida", "por qué",
                      "Consecuencias", "Quién decidió", "Estado:"):
            self.assertIn(campo, decision)

    def test_skill_nombra_deuda_y_causa(self):
        self.assertIn("scripts/deuda", SKILL)
        self.assertIn("deuda · <tipo> · impacto <n> · riesgo <n> · esfuerzo <n> · <ítem>", SKILL)
        self.assertIn("causa: <qué la produjo> · capa: <control|test|regla|ninguna|pendiente> · "
                      "cambio: <qué cambiamos para que no se repita>", SKILL)
        self.assertNotIn("causa: <qué la produjo> · cambio:", SKILL)

    def test_revision_de_cierre_nombra_las_causas_que_no_cumplen(self):
        que_revisa = SKILL.split("- **Qué revisa:**", 1)[1].split("- **Formato:**", 1)[0]
        texto = " ".join(que_revisa.split())
        self.assertIn("cuya línea de causa falte o no cumpla «Causa»", texto)
        self.assertIn("`causa: falta en «<falla>»: <qué falta>`: no frena el cierre", texto)


if __name__ == "__main__":
    unittest.main()
