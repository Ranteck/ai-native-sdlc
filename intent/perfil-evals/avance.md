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
