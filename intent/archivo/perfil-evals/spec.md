# Spec: perfil de las evals (desde intent.md 2026-12-01)
Estado: aceptado

## Requisitos
- REQ-1 MUST: con `CLAUDE_CONFIG_DIR` seteado, las evals usan ese perfil, sin preguntar ni leer
  la elección guardada. Origen: Resultado esperado, "Con `CLAUDE_CONFIG_DIR` seteado, usa ese,
  como hoy".
- REQ-2 MUST: un perfil candidato es `~/.claude` o una carpeta `~/.claude-*` que tiene instalado
  ai-native-sdlc (su `CLAUDE.md` importa `AI-NATIVE-SDLC.md` y su `settings.json` tiene el hook).
  Carpetas de otras herramientas, como `~/.claude-mem`, no cuentan. Origen: Resultado esperado,
  "Si encuentra varios perfiles"; Restricciones, "no se hardcodea".
- REQ-3 MUST: sin `CLAUDE_CONFIG_DIR` y con una elección guardada que sigue siendo candidata, las
  evals la usan y avisan por stderr cuál usan y cómo cambiarla. Origen: Resultado esperado, "usa
  por defecto el perfil que elegí".
- REQ-4 MUST: sin `CLAUDE_CONFIG_DIR` ni elección guardada válida: con un solo candidato lo usan;
  con varios y una terminal interactiva, preguntan cuál y guardan la respuesta para las corridas
  siguientes. Origen: Resultado esperado, "pregunta y lo deja en memoria".
- REQ-5 MUST: con varios candidatos, sin elección guardada y sin terminal (un agente o worker),
  fallan antes de abrir ninguna sesión, listan los candidatos y dicen cómo pasar
  `CLAUDE_CONFIG_DIR`; el agente le pregunta al usuario y guarda la respuesta en su memoria.
  Origen: Resultado esperado, "pregunta y lo deja en memoria".
- REQ-6 MUST: sin ningún candidato, fallan como hoy, pidiendo correr `install.sh`. Origen:
  Resultado esperado, "como hoy".
- REQ-7 MUST: la elección se guarda por clon, fuera de los archivos versionados, y nunca se
  commitea. Origen: Restricciones, "El repo es público".
- REQ-8 MUST: con el perfil personal de Denis, `evals/run.sh` da 9 passed, 0 failed, sin que
  ningún caso se quede sin turnos por pedidos de aprobación. Origen: Resultado esperado, "Las
  evals pasan 9/9 con mi perfil personal".
- REQ-9 SHOULD: la sección de evals del README explica el orden de elección y cómo cambiar la
  elección guardada. Origen: Usuarios y sistemas afectados, "la sección de evals del `README.md`".

## Capacidades y escenarios
### Perfil explícito (REQ-1)
- GIVEN `CLAUDE_CONFIG_DIR=/x` y una elección guardada distinta
- WHEN corren las evals
- THEN usan `/x`

### Elección guardada (REQ-3, REQ-7)
- GIVEN la elección guardada es `~/.claude-personal`
- WHEN corren las evals sin `CLAUDE_CONFIG_DIR`
- THEN usan ese perfil, lo dicen por stderr y `git status` no muestra archivos nuevos

### Detección (REQ-2, REQ-4, REQ-5, REQ-6)
- GIVEN solo `~/.claude` tiene ai-native-sdlc y existe `~/.claude-mem`
- THEN usan `~/.claude` sin preguntar
- GIVEN dos candidatos, terminal interactiva y ninguna elección
- THEN preguntan, guardan la respuesta y la siguiente corrida no pregunta
- GIVEN dos candidatos, sin terminal y ninguna elección
- THEN salen con error antes de la primera sesión, con la lista y el ejemplo de `CLAUDE_CONFIG_DIR`
- GIVEN ningún candidato
- THEN fallan pidiendo `install.sh`

### Evals en el perfil personal (REQ-8)
- GIVEN el perfil personal de Denis con ai-native-sdlc instalado
- WHEN corren las evals con ese perfil
- THEN imprimen `9 passed, 0 failed`

## Concerns
- Si la elección guardada apunta a un perfil que ya no es candidato, se trata como ausente y se
  vuelve a detectar (REQ-4), avisándolo por stderr (decisión de Denis, 2026-12-01).
- REQ-8 depende de la configuración de permisos del perfil personal; si cambia, E7 puede volver a
  quedarse sin turnos. El caso habilita solo lo que necesita su tarea, sin saltear permisos.
- Los escenarios de detección se prueban con un `HOME` falso para no tocar los perfiles reales y
  sin gastar sesiones; solo REQ-8 gasta sesiones (unas ocho).
