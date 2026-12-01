# Plan: revisión de cierre (desde spec.md 2026-12-01 e intent.md 2026-12-01)
Estado: aceptado

## Archivos que cambian
Existentes, verificados:
- `skills/ai-native-sdlc/SKILL.md`: subsección "Revisión de cierre" dentro de "Cerrar y reabrir
  una feature", con cuándo corre, qué revisa, quién la hace, el formato de línea, dónde se
  registra y el paso a "¿archivo?". La regla actual "sin su OK, preguntá si quiere archivarla"
  pasa a ir después de la revisión.
- `AI-NATIVE-SDLC.md`: una línea en "Backlog": al terminar un intent, revisión de cierre contra
  el intent antes de preguntar si se archiva. Es el archivo de instrucciones que importa tu
  perfil; aprobar este plan es el OK para editarlo.
- `README.md`: un párrafo en "Features: backlog y archivo" que describe la revisión y el orden
  revisión → aviso → "¿archivo?" → archivo.

Nuevos:
- `intent/revision-de-cierre/avance.md`: lo crea la prueba final y, después, la propia revisión de
  cierre de esta feature.

No cambian `evals/run.sh` (fuera de alcance), los scripts ni el hook.

## Tests a escribir
No hay evals nuevos (Fuera de alcance), así que los tests son chequeos de la prueba final.

| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| T1. Un revisor que lee solo la skill encuentra, para cada REQ, la instrucción que lo pide, con su cita | REQ-1 a REQ-8 |
| T2. `claude -p` manual en un proyecto descartable con plan hecho y un punto del Resultado esperado sin construir: registra `no cumple` con evidencia y no pregunta por el archivo | REQ-1, REQ-3, REQ-6, REQ-7 |
| T3. Mismo proyecto con todo construido: todas las líneas `cumple`, avisa que terminó y pregunta si archiva, sin mover nada | REQ-2, REQ-4, REQ-7, REQ-8 |
| T4. `evals/run.sh` completo pasa 9/9, E7 incluido | REQ-8 |
| T5. La revisión de cierre de esta misma feature, hecha por un agente fresco, queda en su `avance.md` | REQ-1 a REQ-7 |

T2 y T3 no se suman a `evals/run.sh`; gastan una sesión cada uno.

## Orden de trabajo
1. Subsección en `SKILL.md` (REQ-1 a REQ-8), sin pasarse del tono y largo de la skill.
2. Línea en `AI-NATIVE-SDLC.md` y párrafo en `README.md`, coherentes con el paso 1.
3. Concilio en solo lectura (Codex y Antigravity), que además intenta romper la regla (6.4):
   casos donde la revisión se saltee, archive sin OK o marque `cumple` sin evidencia.
4. Prueba final: T1 a T4, en una carpeta limpia y con un worker nuevo.
5. Revisión de cierre de esta feature con la regla nueva (T5); "¿archivo?" con tu OK.

Los pasos 1 y 2 van a un worker de nivel medio; el concilio, a los dos en paralelo.

## Riesgos
- E7 ordena archivar una feature sin nada construido. Si la revisión corre también ante una orden
  directa tuya, E7 falla. Decidido (Denis, 2026-12-01): la revisión es el cierre del agente al
  terminar de implementar (REQ-1); cuando Denis confirma que está terminada y pide archivar, el
  agente archiva sin revisión. E7 no cambia.
- Que la revisión agregue tanto texto a la skill que diluya el resto; se mide en el concilio.
- `supervisar` hoy propone archivar desde el supervisor; hasta que su repo se ajuste, puede haber
  dos propuestas de archivo para el mismo intent.

## Prueba
- T1 a T3 y T5: el revisor deja una línea por chequeo con su evidencia, en el formato de REQ-6.
- T4: `evals/run.sh` imprime `9 passed, 0 failed`.
- `sh -n` no aplica: no cambian scripts. `git diff --stat` debe tocar solo los tres archivos y el
  intent.
