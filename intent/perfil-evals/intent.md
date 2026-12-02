# Intención: perfil de las evals
Autor: Denis · Estado: aceptado · Fecha: 2026-12-01

## Problema
`evals/run.sh` usa `~/.claude` si no le paso `CLAUDE_CONFIG_DIR`. Yo corro las pruebas de este
repo con mi perfil personal (`clp`), y el 2026-12-01 una prueba final gastó la cuota de 5 horas y
la semanal de `~/.claude` porque nadie le pasó el perfil. Además, con el perfil personal E7 falla:
`mv -n`, `find` y `ls` piden aprobación en `claude -p` y la sesión se queda sin turnos.

## Resultado esperado
- Sin `CLAUDE_CONFIG_DIR`, `evals/run.sh` usa por defecto el perfil que elegí (hoy, `clp`).
- Si encuentra varios perfiles, pregunta y lo deja en memoria.
- Con `CLAUDE_CONFIG_DIR` seteado, usa ese, como hoy.
- Las evals pasan 9/9 con mi perfil personal.

## Usuarios y sistemas afectados
Yo y los agentes que corren las evals de este repo: `evals/run.sh` y la sección de evals del
`README.md`.

## Restricciones
- El repo es público y `~/.claude-personal` solo existe en mi máquina: no se hardcodea.
- Sin dependencias más allá de `sh` y `jq`.
- Toda corrida de `claude` de este intent, con mi perfil personal.

## Fuera de alcance
- Cambios a la skill `ai-native-sdlc`, al hook o al instalador.
- Correr las evals en CI.
- Casos de eval nuevos.

## Preguntas abiertas
- Ninguna.

## Cambios
