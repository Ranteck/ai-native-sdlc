# Avance: perfil de las evals

## 2026-12-01 · prueba final · run run_3a4819b1ea3a · task_80c5749512b9

prueba final: aprueba · commit bfc229558bb6b2c65088e4d32a5c696bea802815
git rev-parse HEAD → exit 0 (bfc229558bb6b2c65088e4d32a5c696bea802815)
git status --porcelain → exit 0 (solo ?? .serena/, ignorado)
git -C /home/denis/Proyectos/ai-native-sdlc diff --quiet bfc229558bb6b2c65088e4d32a5c696bea802815 -- skills AI-NATIVE-SDLC.md → exit 0
sh -n evals/run.sh evals/perfil-test.sh → exit 0
sh evals/perfil-test.sh → exit 0 (19 passed, 0 failed, 0 skipped, sin abrir sesiones)
CLAUDE_CONFIG_DIR=/home/denis/.claude-personal sh evals/run.sh </dev/null → exit 0 (9 passed, 0 failed; primera línea de stderr: Perfil: /home/denis/.claude-personal (variable CLAUDE_CONFIG_DIR).)
env -u CLAUDE_CONFIG_DIR sh evals/run.sh </dev/null sin terminal → pasa (exit 1 inmediato, lista /home/denis/.claude y /home/denis/.claude-personal, sugiere CLAUDE_CONFIG_DIR=<perfil> evals/run.sh, sin PASS/FAIL, y no crea ai-native-sdlc/perfil-evals en /home/denis/Proyectos/ai-native-sdlc/.git)
sin pedidos de aprobación de permisos en sesiones de evals/run.sh → pasa (0 ocurrencias de requires approval / haven't granted en salida ni en los 8 transcripts -tmp-tmp-mnFqKyP4fK-e{1,2,3,4,5,7,8,9})

## 2026-12-01 · revisión de cierre

Hecha por un agente en contexto nuevo (task_d8b33dda2297), solo con el intent y el repo.

- Resultado esperado · "Sin CLAUDE_CONFIG_DIR, evals/run.sh usa por defecto el perfil que elegí (hoy, clp)." → cumple · evals/run.sh:32-58 lee <git-common-dir>/ai-native-sdlc/perfil-evals y valida con is_candidate (evals/run.sh:13-17); sh evals/perfil-test.sh pasa saved y linked (19 passed, 0 failed, 0 skipped).
- Resultado esperado · "Si encuentra varios perfiles, pregunta y lo deja en memoria." → cumple · evals/run.sh:64-106 detecta ~/.claude y ~/.claude-* instalados, pregunta en terminal y guarda en <git-common-dir>/ai-native-sdlc/perfil-evals (evals/run.sh:79-104), o falla sin terminal pidiendo preguntar y guardar en memoria del agente (evals/run.sh:74-78); evals/perfil-test.sh pasa detection, interactive y noninteractive.
- Resultado esperado · "Con CLAUDE_CONFIG_DIR seteado, usa ese, como hoy." → cumple · evals/run.sh:20-31,109-110 prioriza CLAUDE_CONFIG_DIR (ancorando rutas relativas a pwd -P) sin leer la elección guardada; evals/perfil-test.sh pasa explicit, relative y empty.
- Resultado esperado · "Las evals pasan 9/9 con mi perfil personal." → cumple · evidencia registrada en intent/perfil-evals/avance.md:11,13 (no reejecutada en esta revisión): CLAUDE_CONFIG_DIR=/home/denis/.claude-personal sh evals/run.sh </dev/null → exit 0 (9 passed, 0 failed) sin pedidos de aprobación; evals/run.sh:259-260 usa --permission-mode auto en E7.
- Restricciones · "El repo es público y ~/.claude-personal solo existe en mi máquina: no se hardcodea." → cumple · grep -nE "claude-personal|clp|denis" evals/run.sh evals/perfil-test.sh sin coincidencias, README.md:188-196 no menciona perfiles personales ni rutas locales, y la elección se guarda en .git/ai-native-sdlc/perfil-evals fuera del árbol versionado (evals/run.sh:42).
- Restricciones · "Sin dependencias más allá de sh y jq." → cumple · evals/run.sh:13-116 usa solo builtins de sh, utilidades POSIX y git con fallback fuera de clon (evals/run.sh:59-61); sh -n evals/run.sh && sh -n evals/perfil-test.sh → exit 0; evals/perfil-test.sh:257-267 usa script solo como opcional (SKIP si falta).
- Restricciones · "Toda corrida de claude de este intent, con mi perfil personal." → no verificable · intent/perfil-evals/avance.md:11 registra CLAUDE_CONFIG_DIR=/home/denis/.claude-personal en la prueba final, pero el historial completo de corridas previas de claude durante el desarrollo del intent no queda registrado en el repo.
- Fuera de alcance · "Cambios a la skill ai-native-sdlc, al hook o al instalador." → cumple · git diff f723225..HEAD --stat solo toca README.md, evals/perfil-test.sh, evals/run.sh e intent/perfil-evals/* (git diff f723225..HEAD -- skills/ install.sh AI-NATIVE-SDLC.md vacío); en 30b7899..HEAD, skills/ai-native-sdlc/SKILL.md y AI-NATIVE-SDLC.md pertenecen al intent previo revision-de-cierre (3b6868f..f723225), sin cambios en el hook ni en install.sh.
- Fuera de alcance · "Correr las evals en CI." → cumple · ls -la /home/denis/Proyectos/ai-native-sdlc confirma ausencia de .github u otra configuración de CI.
- Fuera de alcance · "Casos de eval nuevos." → cumple · evals/run.sh:184-300 mantiene solo los 9 casos existentes E1-E9; evals/perfil-test.sh prueba únicamente selección de perfil sin sesiones.
- Preguntas abiertas · "Ninguna." → cumple · intent/perfil-evals/intent.md:30-31 sin preguntas pendientes.
- Cambios · "(sin enmiendas)" → cumple · intent/perfil-evals/intent.md:33 vacío.
- Intent raíz · "no contradice intent/intent.md" → cumple · respeta fuente única por symlinks, CLAUDE_CONFIG_DIR, evals manuales sin CI y límites de dependencias/alcance de intent/intent.md:18-32.
- Flujo · "sh evals/perfil-test.sh" → cumple · sh evals/perfil-test.sh → exit 0, 19 passed, 0 failed, 0 skipped.
- Flujo · "env -u CLAUDE_CONFIG_DIR sh evals/run.sh </dev/null" → cumple · exit 1 inmediato sin abrir sesiones ni crear .git/ai-native-sdlc/perfil-evals, stderr: "ai-native-sdlc evals: hay varios perfiles candidatos: /home/denis/.claude /home/denis/.claude-personal" y sugerencia de CLAUDE_CONFIG_DIR.
- Finalización · "intent, spec y plan en Estado: aceptado" → cumple · intent/perfil-evals/intent.md:2, intent/perfil-evals/spec.md:2 e intent/perfil-evals/plan.md:2 todos en Estado: aceptado.
- Finalización · "pasos del plan hechos" → cumple · pasos 1-5 de intent/perfil-evals/plan.md:32-42 reflejados en commits 8cea62f, 9a6f391, e8e430c, bfc2295 y 67fd5b2 (intent/perfil-evals/avance.md:3-13).
- Finalización · "nada sin commitear" → cumple · git status --short --untracked-files=all en main (HEAD 67fd5b2) muestra solo ?? .serena/.gitignore y ?? .serena/project.yml (ignorados).
