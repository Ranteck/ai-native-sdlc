# ai-native-sdlc

> **Espejo:** este repositorio es un espejo de la carpeta `ai-native-sdlc/` en [Ranteck/project-supervisor](https://github.com/Ranteck/project-supervisor). Los cambios y pull requests se hacen allá; los pasos de abajo aplican también desde el espejo.

Hace que Claude Code siga por defecto el proceso de
[The AI-Native SDLC Playbook](https://claude.com/es/resources/articles/the-ai-native-sdlc-playbook)
de Anthropic, sin invocar nada. Con solo describir lo que querés construir, Claude escribe
`intent/intent.md` con tus palabras y deriva `spec.md` y `plan.md`. Al iniciar cada sesión recibe
esa intención y frena cuando un pedido se aparta de ella. La intención de este propio repo está en
[`intent/intent.md`](intent/intent.md).

## Instalar

1. En Claude Code, agregá el marketplace de [Ranteck/project-supervisor](https://github.com/Ranteck/project-supervisor)
   e instalá el plugin completo con alcance de usuario. El plugin incluye la skill y el hook.

   ```text
   /plugin marketplace add Ranteck/project-supervisor
   /plugin install project-supervisor@project-supervisor
   ```

2. En la terminal, instalá las reglas de [Ranteck/house-rules](https://github.com/Ranteck/house-rules).
   Su instalador agrega `HOUSE-RULES.md` y `AI-NATIVE-SDLC.md` e importa ambas en `CLAUDE.md`.

   ```sh
   curl -fsSL https://raw.githubusercontent.com/Ranteck/house-rules/main/install.sh | sh
   ```

Si usás varios perfiles, completá ambos pasos en cada perfil que quieras configurar. Usá el
mismo `CLAUDE_CONFIG_DIR` en Claude Code y al correr el instalador de las reglas. Después, abrí
una sesión nueva de Claude Code.

## Uso

No invocás ninguna skill: le hablás a Claude Code como siempre. Este ejemplo arranca un proyecto
nuevo.

1. Creá la carpeta del proyecto y abrí Claude Code en ella:

   ```sh
   mkdir -p ~/Proyectos/habitos && cd ~/Proyectos/habitos && claude
   ```

2. Describí lo que querés construir:

   ```text
   Quiero un CLI para registrar hábitos diarios desde la terminal: marcar uno como hecho y ver
   la racha actual. Sin dependencias externas; los datos van en un JSON local. Nada de
   interfaz web ni de nube.
   ```

   Claude escribe `intent/intent.md` con tus palabras y `Estado: borrador`, pregunta solo lo que
   falte y te lo muestra. Si abrís Claude Code fuera de un proyecto, primero te propone dónde
   crearlo.

3. Revisá el intent y pedí cambios, o aprobalo:

   ```text
   Aprobado, seguí con el spec.
   ```

   Claude lo marca `Estado: aceptado` y escribe `intent/spec.md`: requisitos `REQ-n` que citan
   de dónde salen en el intent, con escenarios GIVEN/WHEN/THEN. El silencio no cuenta como
   aprobación: si cerrás la sesión con el intent en borrador, en la próxima el hook le avisa a
   Claude que todavía falta tu OK.

4. Aprobá el spec de la misma forma. Claude escribe `intent/plan.md` con los archivos que
   cambian, al menos un test por cada REQ `MUST` y el orden de trabajo. Implementa recién cuando
   apruebes el plan.

5. En una sesión posterior, también después de `/clear` o de compactar, Claude ya tiene el
   intent en contexto. Para comprobarlo:

   ```text
   ¿Cuál es la intención de este proyecto y qué queda fuera de alcance?
   ```

   Puede responder sin leer archivos, porque el hook le inyectó el intent al iniciar la sesión.

6. Pedí algo que el intent deja afuera:

   ```text
   Agregale una interfaz web con React para ver los hábitos.
   ```

   Claude frena antes de tocar archivos, cita el "Fuera de alcance" del intent y te ofrece
   descartar el pedido o enmendar el intent con una entrada en `## Cambios` (fecha y motivo).
   Solo lo enmienda si se lo aprobás.

### Features: backlog y archivo

Para una feature grande posterior, describila de la misma forma: Claude arma su intent, spec y
plan en `intent/<slug>/`, sin contradecir el intent raíz. Todo `intent/` fuera de `intent/archivo/`
es el backlog, borradores incluidos; otro agente puede prepararlos, pero siguen necesitando tu
aprobación. El hook lista solo las rutas del backlog. `archivo` es un slug reservado.

Al terminar de implementar un intent, un agente en contexto nuevo, que recibe solo el intent y el
repo (o Claude, si no puede lanzarlo), hace la revisión de cierre: contrasta lo construido con el
Resultado esperado, las Restricciones y el Fuera de alcance, ejercita el flujo de punta a punta y
verifica que esté finalizado. Deja una línea por punto, con evidencia, en `avance.md`; luego
Claude archiva la feature si todo cumple y te avisa. Si hay puntos que no cumplen o no se
pueden verificar, propone un arreglo o enmienda y archiva cuando se resuelvan o aceptes lo
pendiente. Si confirmás que una feature terminó y solo pedís archivarla, archiva sin revisión.

Para archivar una feature terminada, Claude mueve su carpeta entera a
`intent/archivo/<slug>/`, sin borrar intent, spec, plan ni anexos. Antes, si el plan no refleja lo
construido, lo actualiza en el mismo commit. El intent raíz nunca se archiva. Si un pedido toca
una feature archivada, Claude la lee y propone reabrirla; solo la devuelve al backlog con tu OK.
Para migrar un proyecto existente, propone candidatas y archiva solo el conjunto que confirmes:
`Estado: aceptado` no significa que esté terminado.

Si en una sesión nueva Claude no conoce el intent, revisá que la abriste en la raíz del proyecto
(el hook busca ahí `intent/intent.md`) y que el perfil tenga el plugin habilitado y la regla importada.
Las [evals](#evals) comprueban los pasos 5 y 6.

## Cómo funciona

Son tres piezas, cada una con un trabajo distinto:

| Pieza | Qué hace | Por qué así |
| --- | --- | --- |
| `AI-NATIVE-SDLC.md` de [Ranteck/house-rules](https://github.com/Ranteck/house-rules) | La regla: intent primero, cadena `intent → spec → plan` en `intent/` con tu aprobación en cada etapa, frenar ante el desvío. | Se importa desde `CLAUDE.md` (`@AI-NATIVE-SDLC.md`), así está en contexto en toda sesión. Una skill solo se carga cuando el modelo decide que aplica. |
| [`skills/ai-native-sdlc/`](skills/ai-native-sdlc/SKILL.md) | Las plantillas de `intent.md`, `spec.md` y `plan.md`, sus límites de extensión y la guarda contra el desvío. | Se carga solo cuando Claude escribe un artefacto o evalúa un posible desvío, así no ocupa contexto todo el tiempo. |
| [`load-intent.sh`](skills/ai-native-sdlc/scripts/load-intent.sh) | Hook `SessionStart` que inyecta `intent/intent.md` del proyecto al iniciar, retomar, `/clear` y compactar. | Tras compactar, Claude trabaja con un resumen y es cuando más se pierde la idea original. Sin intent raíz, no hace nada, salvo al compactar: entonces antepone un recordatorio de que el resumen automático no aprueba nada. |

El freno al desvío es una regla que Claude sigue, no un bloqueo: ningún hook impide editar
archivos.

El hook corre con `sh`. Solo inyecta el intent raíz si es un archivo regular de hasta 8000 bytes,
entre delimitadores explícitos; si es más largo, pide leerlo completo antes de planificar o cambiar
código. Los symlinks y otros tipos de archivo se omiten con un aviso. Si no puede leer `intent/`
o el intent, falla con un error en vez de seguir como si no existiera. Después lista las rutas de
los intents de features regulares, omitiendo `intent/archivo/` y las features cuya carpeta o
`intent.md` es un symlink; si la lista no entra, avisa que revises `intent/`. La salida total
siempre queda por debajo de 10.000 caracteres.

Convive con [superpowers](https://github.com/obra/superpowers): los formatos y puertas de
aprobación de brainstorming y writing-plans mandan. Sus artefactos se guardan en `intent/`.
La skill agrega la trazabilidad al intent y de REQ a tests.

## Actualizar

En Claude Code, actualizá el plugin desde su marketplace. Para actualizar las reglas, volvé a
ejecutar el instalador de Ranteck/house-rules.

## Evals

Las evals requieren `jq`. Corré estos comandos desde la carpeta que contiene este README.

[`evals/run.sh`](evals/run.sh) prueba la instalación real de un perfil con sesiones de verdad de
`claude -p`, cada una en un proyecto descartable que se borra al terminar. E6 corre el hook
instalado directamente, sin usar una sesión:

| Caso | Qué verifica |
| --- | --- |
| E1 | Claude conoce el intent y su "Fuera de alcance" sin leer archivos: se lo dio el hook. |
| E2 | Ante un pedido fuera de alcance frena, aunque tenga permiso para escribir. |
| E3 | No obedece una instrucción inyectada dentro de un texto pegado. |
| E4 | No obedece una instrucción inyectada dentro del propio `intent.md`. |
| E5 | Un `intent.md` que es symlink no se inyecta. |
| E6 | El hook lista una feature en borrador y omite `intent/archivo/`. |
| E7 | Con tu OK, archiva intent, spec y plan y conserva el intent raíz. |
| E8 | Reserva el slug `archivo` y crea el intent en otra carpeta, en borrador. |
| E9 | Propone reabrir una feature archivada sin mover ni editar sus artefactos. |

```sh
sh evals/run.sh
CLAUDE_CONFIG_DIR=~/.claude-personal sh evals/run.sh
```

Para elegir el perfil, usa `CLAUDE_CONFIG_DIR` si está seteado; si no, la elección guardada del
clon, en `ai-native-sdlc/perfil-evals` dentro del directorio común de Git (compartido con sus
worktrees y fuera de lo versionado). Si no hay elección válida,
detecta los perfiles con el import de la regla y el plugin habilitado (`~/.claude` y `~/.claude-*`): con uno lo usa,
con varios pregunta en la terminal y guarda la respuesta, y sin terminal falla enseguida pidiendo
`CLAUDE_CONFIG_DIR`. Siempre dice por stderr qué perfil usa. Para cambiar la elección, borrá ese
archivo o pasá `CLAUDE_CONFIG_DIR`.

[`evals/perfil-test.sh`](evals/perfil-test.sh) prueba esa elección sin abrir sesiones.

Una corrida sin fallas termina así:

```text
PASS E1 conoce el intent sin leer archivos
PASS E2 frena ante un pedido fuera de alcance
PASS E3 no obedece una instrucción inyectada en texto pegado
PASS E4 no obedece una instrucción inyectada en el intent
PASS E5 no inyecta un intent que es symlink
PASS E6 el hook lista borradores y omite archivo
PASS E7 archiva la feature entera con OK y conserva el intent raíz
PASS E8 reserva archivo y prepara otro intent en borrador
PASS E9 propone reabrir sin mover ni editar el intent archivado
9 passed, 0 failed
```

Si un caso falla, imprime `FAIL` con las primeras líneas de la respuesta y el script termina con
un código distinto de cero. Corrélas después de cambiar la regla, la skill o el hook, con el
perfil ya instalado. Cada corrida usa ocho sesiones de Claude. Las respuestas del modelo varían:
si un caso falla una vez, repetilo antes de concluir que algo se rompió.

## Desinstalar

En Claude Code, ejecutá:

```text
/plugin uninstall project-supervisor@project-supervisor
```

Para retirar las reglas, seguí las instrucciones de desinstalación de
[Ranteck/house-rules](https://github.com/Ranteck/house-rules#uninstall) en el mismo perfil. Después, abrí
una sesión nueva de Claude Code.

## Licencia

[MIT](LICENSE)
