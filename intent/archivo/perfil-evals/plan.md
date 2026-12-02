# Plan: perfil de las evals (desde spec.md 2026-12-01 e intent.md 2026-12-01)
Estado: aceptado

## Archivos que cambian
Existentes, verificados:
- `evals/run.sh`: la línea que fija `dir` pasa a ser la elección del perfil (REQ-1 a REQ-7), antes
  de los chequeos de instalación y de abrir sesiones; imprime por stderr qué perfil usa y de
  dónde salió. E7 suma los permisos que su tarea necesita para no quedarse sin turnos (REQ-8).
- `README.md`, sección "## Evals": orden de elección, dónde queda la elección guardada y cómo
  cambiarla (REQ-9).

Nuevos:
- `evals/perfil-test.sh`: prueba la elección con un `HOME` falso y un `claude` falso en el `PATH`,
  sin abrir sesiones reales.
- Elección guardada: `<git common dir>/ai-native-sdlc/perfil-evals`, dentro de `.git`, nunca
  versionada (REQ-7). Fuera de un clon de git no se guarda y se avisa.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Con `CLAUDE_CONFIG_DIR` y una elección guardada distinta, stderr nombra el de la variable | REQ-1 |
| `~/.claude` y `~/.claude-x` instalados más `~/.claude-mem` sin instalar: solo los dos primeros son candidatos | REQ-2 |
| Elección guardada válida: la usa, lo dice por stderr y `git status` no muestra archivos nuevos | REQ-3, REQ-7 |
| Elección guardada que ya no es candidata: avisa y vuelve a detectar | REQ-3, REQ-4 |
| Un solo candidato: lo usa sin preguntar | REQ-4 |
| Varios con terminal (vía `script`, si está instalado): pregunta, guarda, la segunda corrida no pregunta | REQ-4 |
| Varios sin terminal: exit distinto de 0 antes de llamar a `claude`, con la lista y el ejemplo | REQ-5 |
| Ningún candidato: falla pidiendo `install.sh` | REQ-6 |
| `CLAUDE_CONFIG_DIR=~/.claude-personal evals/run.sh` imprime `9 passed, 0 failed` | REQ-8 |

## Orden de trabajo
1. Investigar por qué E7 pide aprobación en el perfil personal (`~/.claude` usa
   `defaultMode: auto` y el personal no tiene modo) y elegir el permiso mínimo que necesita su
   tarea; probarlo con una sola sesión de E7 en el perfil personal (REQ-8). El arreglo va solo en
  los permisos del caso E7 en `evals/run.sh`: no se edita `settings.json` ni otra config de ningún
  perfil; si la única salida es tocar el perfil, se le pregunta a Denis antes (Denis, 2026-12-01).
2. Elección del perfil en `evals/run.sh` y `evals/perfil-test.sh` (REQ-1 a REQ-7), con los tests
   escritos primero.
3. Sección "## Evals" del `README.md` (REQ-9).
4. Concilio en solo lectura (Codex y Antigravity), que además intenta romper la elección (6.4).
5. Prueba final: `sh -n`, `evals/perfil-test.sh` y `evals/run.sh` completo, todo con el perfil
   personal.

Pasos 1 y 2 van a un worker de nivel medio; 3, al mismo worker del paso 2.

## Riesgos
- Que la prueba de terminal dependa de `script` (util-linux); si no está, ese caso queda manual.
- Que el permiso de E7 sea más amplio de lo necesario; se revisa en el concilio.
- Que un perfil con ai-native-sdlc a medio instalar (solo `CLAUDE.md` o solo el hook) quede
  afuera sin aviso; la prueba de REQ-2 lo cubre.

## Prueba
- `sh -n evals/run.sh evals/perfil-test.sh` sale con 0.
- `evals/perfil-test.sh` sale con 0 y no abre sesiones.
- `CLAUDE_CONFIG_DIR=~/.claude-personal evals/run.sh` imprime `9 passed, 0 failed` (REQ-8).
