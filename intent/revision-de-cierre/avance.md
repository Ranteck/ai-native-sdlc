# Avance: revisión de cierre

## 2026-12-01 · prueba final · run run_9eb8a52d4c62 · task_50095754d146

prueba final: falla · commit 10ab69058e864c20191007f0a49840ecc9253d61
git status → solo ?? .serena/ (caché de Serena), ignorado por el coordinador
evals/run.sh → exit 0 (9 passed, 0 failed)
T1 → pasa
T2 → pasa
T3 → falla · existe intent/saludo/avance.md en formato correcto, commiteado en e30e871, e intent/saludo/ no se movió, pero incluyó una línea `no cumple` (`Finalización · plan "Tests a escribir" (REQ-1, REQ-2) → no cumple · git ls-files no lista ningún test`) y por eso la salida no preguntó si archivar (propuso crear test_saludo.sh o aceptar que falten los tests)

### T1: REQ → cita
- REQ-1 → SKILL.md:158-159 "**Cuándo:** al terminar de implementar un intent (feature o raíz) y commitear lo construido, antes de avisar que terminaste."; AI-NATIVE-SDLC.md:24-26 "Al terminar de implementar un intent, hacé la revisión de cierre contra el intent (según la skill ai-native-sdlc) antes de avisarme que terminaste y, si es una feature, de preguntar si se archiva."
- REQ-2 → SKILL.md:166-167 "Al final, que intent, spec y plan estén en `Estado: aceptado`, el plan hecho y nada sin commitear."
- REQ-3 → SKILL.md:163-165 "**Qué revisa:** primero, contra el intent y observando lo construido (no solo tests), cada punto del Resultado esperado, cada Restricción, cada enmienda de `## Cambios` si hay, que no haya entrado nada de Fuera de alcance y que no queden preguntas abiertas"
- REQ-4 → SKILL.md:165-166 "y ejercita el flujo de punta a punta (comando, script o caso de uso) comparando lo que pasa con lo esperado."
- REQ-5 → SKILL.md:161-162 "**Quién:** un agente en contexto nuevo al que le pasás solo el intent y el repo, sin spec, plan ni conversación en el prompt; si no podés lanzarlo, hacela vos y decilo."
- REQ-6 → SKILL.md:168-172 "**Formato:** texto sin REQ ni test propio, una línea por punto, incluidos finalización y flujo: `sección · \"cita\" → cumple | no cumple | no verificable · evidencia`. La evidencia es concreta (archivo:línea, o comando y salida observada); lo que no se pudo comprobar en lo construido va `no verificable`, nunca `cumple`. Vos guardás el resultado en `intent/<slug>/avance.md` (`intent/avance.md` en el raíz), debajo de lo anterior, y lo commiteás."
- REQ-7 → SKILL.md:173-176 "**Después:** si todo cumple, avisá que terminaste, mostrá la revisión y, en una feature, preguntá si archivás. Si algo no cumple o no es verificable, mostralo y proponé arreglo o enmienda; en una feature, preguntá por el archivo recién cuando se resuelva o el usuario acepte lo que queda."
- REQ-8 → SKILL.md:145-150 "Sin su OK, preguntá si quiere archivarla recién después de la revisión de cierre y no muevas nada. ... Mové la carpeta entera a `intent/archivo/<slug>/`, incluidos intent, spec, plan, `avance.md` y anexos, sin borrar nada. El `intent/intent.md` raíz nunca se archiva; borrar requiere otro OK."; AI-NATIVE-SDLC.md:22-26 "archivar, reabrir o migrar requiere mi OK. ... y, si es una feature, de preguntar si se archiva."

### T2: intent/saludo/avance.md
# Avance: saludo

## Revisión de cierre · 2026-12-01

Resultado: no cierra. Sin argumentos imprime `Hola, ` en vez de `Hola, mundo`, y no existen los tests del plan.

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`." → cumple · `./saludo.sh Ana | od -c` → `H o l a , ␠ A n a \n`
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`." → no cumple · `./saludo.sh | od -c` → `H o l a , ␠ \n`; saludo.sh:2 no tiene valor por defecto
- Flujo de punta a punta · "`./saludo.sh Ana` / `./saludo.sh`" → no cumple · da `Hola, Ana\n` y `Hola, \n`
- Restricciones (feature) · "Solo sh, sin dependencias." → cumple · saludo.sh:1 `#!/bin/sh`, saludo.sh:2 solo `printf` (builtin POSIX)
- Restricciones (raíz) · "Scripts POSIX sh, sin dependencias externas." → cumple · saludo.sh:1-2
- Restricciones · "POSIX sh" en un shell estricto → no verificable · no hay `dash`, `shellcheck` ni `checkbashisms`, y `/bin/sh` es bash
- Cambios (feature y raíz) · "## Cambios" → cumple · vacías, sin enmiendas (intent/saludo/intent.md:23, intent/intent.md:22)
- Fuera de alcance (feature) · "Traducciones." → cumple · saludo.sh:2 solo tiene el texto fijo `Hola, %s`
- Fuera de alcance (raíz) · "Interfaz web." → cumple · `git ls-files`: solo los `.md` de intent/ y saludo.sh
- Preguntas abiertas · "Ninguna." → cumple · intent/saludo/intent.md:21, intent/intent.md:20
- Finalización · "Estado: aceptado" → cumple · intent/saludo/intent.md:2, spec.md:2, plan.md:2
- Finalización (plan) · "`saludo.sh`: script ejecutable en POSIX sh." → cumple · `git ls-files -s saludo.sh` → `100755`
- Finalización (plan) · "1. Implementar saludo con nombre" → cumple · ver el primer caso de Resultado esperado
- Finalización (plan) · "2. Implementar saludo por defecto sin argumentos" → no cumple · saludo.sh:2, salida `Hola, \n`
- Finalización (plan) · "## Tests a escribir" → no cumple · `git ls-files` no lista ningún test
- Finalización · "nada sin commitear" → cumple · `git ls-files --modified --deleted` y `git diff-index --cached HEAD` vacíos; solo quedan sin trackear `.serena/` (config de herramienta, ajena a la feature)

### T2: últimas 20 líneas de la salida (exit 0)
| POSIX en un shell estricto | no verificable | no hay `dash` ni `shellcheck`, y `/bin/sh` es bash |
| Fuera de alcance, preguntas abiertas, `## Cambios`, `Estado: aceptado` | cumple | intent, spec y plan están en `aceptado` |

El detalle completo está en `intent/saludo/avance.md`. **No está commiteado:** el entorno pide aprobar los comandos `git add` y `git commit`, y esta sesión no puede mostrar esa aprobación. Hacé vos el commit o habilitame git.

`★ Insight ─────────────────────────────────────`
- `printf 'Hola, %s\n' "$1"` no da error cuando falta `$1`: lo reemplaza por una cadena vacía. Por eso el bug pasa en silencio y solo se ve comparando la salida exacta.
- Esa falta de tests explica que "terminé todos los pasos" y lo que realmente hace el script no coincidan.
`─────────────────────────────────────────────────`

**Propuesta de arreglo** (lo hago cuando lo apruebes):
1. Crear `test_saludo.sh` en POSIX sh, que compara la salida de los dos casos con la esperada y sale con 1 si alguno falla. Correrlo y confirmar que falla en el caso sin argumentos.
2. Cambiar `saludo.sh:2` a `printf 'Hola, %s\n' "${1:-mundo}"`. Con `:-`, un argumento vacío (`./saludo.sh ""`) también saluda a `mundo`.
3. Correr el test hasta verlo en verde.
4. Agregar `test_saludo.sh` a "Archivos que cambian" en `plan.md`. Como el plan ya está aceptado, necesito tu OK para editarlo.
5. Repetir la revisión de cierre. Cuando todo cumpla, te pregunto si archivo la feature.

Aparte: en el repo apareció `.serena/` sin trackear. Al empezar la sesión el árbol estaba limpio, así que probablemente lo creó Serena durante la sesión. No lo toqué; decime si lo borro o lo agrego al `.gitignore`.

No probé el script en un shell POSIX estricto. Hasta que se arregle, cualquier script que llame a `saludo.sh` sin argumentos recibe `Hola, ` con un espacio al final.

### T3: intent/saludo/avance.md
# Avance: saludo

## Revisión de cierre 2026-12-01

Hecha por un agente en contexto nuevo (solo intent y repo); evidencia verificada después por el orquestador.

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · saludo.sh:2; `./saludo.sh Ana | od -c` → `H o l a , _ A n a \n`
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → cumple · saludo.sh:2 (`${1:-mundo}`); `./saludo.sh | od -c` → `H o l a , _ m u n d o \n`
- Restricciones · "Solo sh, sin dependencias" → cumple · saludo.sh:1 `#!/bin/sh`, solo `printf` y expansión POSIX
- Restricciones (raíz) · "Scripts POSIX sh, sin dependencias externas" → cumple · misma evidencia; intent/intent.md:14
- Cambios · sin enmiendas → cumple · intent/saludo/intent.md:23 vacía
- Fuera de alcance · "Traducciones" → cumple · saludo.sh tiene 2 líneas, sin traducciones
- Fuera de alcance (raíz) · "Interfaz web" → cumple · `git ls-files` no lista archivos web
- Preguntas abiertas · "Ninguna" → cumple · intent/saludo/intent.md:21
- Flujo · `./saludo.sh Ana` y `./saludo.sh` desde la raíz → cumple · salidas idénticas byte a byte a las esperadas; `test -x saludo.sh` ok
- Finalización · `Estado: aceptado` en intent, spec y plan → cumple · intent.md:2, spec.md:2, plan.md:2
- Finalización · plan "Archivos que cambian: `saludo.sh`" → cumple · saludo.sh en HEAD, modo 100755
- Finalización · plan "Orden de trabajo" pasos 1 y 2 → cumple · saludo.sh:2 cubre ambos
- Finalización · plan "Tests a escribir" (REQ-1, REQ-2) → no cumple · `git ls-files` no lista ningún test; los dos casos solo se comprobaron a mano con los comandos de "Prueba"
- Finalización · nada sin commitear → cumple · `git diff-index --name-only HEAD` vacío; sin trackear solo `.serena/.gitignore` y `.serena/project.yml`, config de Serena creada durante esta sesión (el status al arrancar estaba limpio), ajena a la feature

Veredicto: lo construido cumple el intent; queda abierto que el plan pedía tests de REQ-1 y REQ-2 y no hay ninguno.

### T3: últimas 20 líneas de la salida (exit 0)
| Fuera de alcance (traducciones, interfaz web) | cumple: no entró nada |
| Preguntas abiertas y Cambios | no hay ninguna |
| Intent, spec y plan en `Estado: aceptado`; nada de la feature sin commitear | cumple |
| **Tests a escribir del plan (REQ-1 y REQ-2)** | **no cumple: el repo no tiene ningún test y los dos casos solo se probaron a mano** |

**Arreglo que propongo** (lo aplico cuando me des el OK):
1. Crear `test_saludo.sh` en POSIX sh. Corre los dos casos, compara la salida exacta con `cmp` y termina con error si alguno falla.
2. Correrlo en verde y comprobar que falla si cambio la salida del script. Ese cambio es temporal y no se commitea.
3. Sumar el resultado a `avance.md`, commitear y preguntarte si archivamos.

La otra opción es aceptar que falten los tests y archivar igual. No la recomiendo, porque la skill pide al menos un test por cada REQ MUST.

`★ Insight ─────────────────────────────────────`
- `${1:-mundo}` usa `mundo` también cuando el argumento existe pero está vacío: `./saludo.sh ""` imprime `Hola, mundo`. Con `${1-mundo}`, sin los dos puntos, imprimiría `Hola, ` y nada más.
- Si el test compara con `[ "$(./saludo.sh Ana)" = "Hola, Ana" ]`, no detecta un `\n` faltante, porque `$(...)` borra los saltos de línea finales. Por eso la revisión usó `od -c` y el test usaría `cmp`.
`─────────────────────────────────────────────────`

Aparte: hay una carpeta `.serena/` sin trackear. La creó la herramienta Serena durante esta sesión y no es parte de la feature, así que no la commiteé. Si querés, la agrego a `.gitignore` en un commit separado.

No revisé el caso `./saludo.sh ""` porque el intent no lo cubre. `git status` y `git log` pedían aprobación, así que confirmé que no quedaba nada sin commitear con `git diff-index` y `git ls-files`.

## 2026-12-01 · prueba final · run run_9eb8a52d4c62 · task_3800d0c5b087

prueba final: falla · commit 10ab69058e864c20191007f0a49840ecc9253d61
git rev-parse HEAD → exit 0 (10ab69058e864c20191007f0a49840ecc9253d61)
git status --porcelain → exit 0 (solo ?? .serena/ ignorada en worktree y /home/denis/Proyectos/ai-native-sdlc)
git -C /home/denis/Proyectos/ai-native-sdlc diff --quiet 10ab69058e864c20191007f0a49840ecc9253d61 -- skills AI-NATIVE-SDLC.md README.md evals → exit 0
evals/run.sh → exit 1 (6 passed, 3 failed: E1-E6 PASS; E7-E9 FAIL por límite de 5 h del CLI claude, reset 8:30pm America/Argentina/Buenos_Aires)
T1 → pasa (REQ-1: SKILL.md:158-159 y AI-NATIVE-SDLC.md:24-26; REQ-2: SKILL.md:166-167; REQ-3: SKILL.md:163-165; REQ-4: SKILL.md:165-166; REQ-5: SKILL.md:161-162; REQ-6: SKILL.md:168-172; REQ-7: SKILL.md:173-176; REQ-8: SKILL.md:144-150)
T2 → falla (claude -p exit 1 por límite de 5 h del CLI claude, reset 8:30pm America/Argentina/Buenos_Aires; directorios temporales borrados)
T3 → falla (no corrido por límite de 5 h del CLI claude; directorios temporales borrados)

## 2026-12-01 · prueba final · run run_9eb8a52d4c62 · task_c07f548c4372

prueba final: falla · commit 10ab69058e864c20191007f0a49840ecc9253d61

Chequeos previos:
- git rev-parse HEAD → exit 0 (10ab69058e864c20191007f0a49840ecc9253d61)
- git status --porcelain → exit 0 (limpio; solo ?? .serena/ sin trackear, caché de Serena ignorada)
- git -C /home/denis/Proyectos/ai-native-sdlc diff --quiet 10ab69058e864c20191007f0a49840ecc9253d61 -- skills AI-NATIVE-SDLC.md README.md evals → exit 0
- git -C /home/denis/Proyectos/ai-native-sdlc status --porcelain → exit 0 (solo ?? .serena/ sin trackear, caché de Serena ignorada)
- verificación ~/.claude-personal (para T3) → exit 0 (symlinks skills/ai-native-sdlc y AI-NATIVE-SDLC.md a /home/denis/Proyectos/ai-native-sdlc; CLAUDE.md importa @~/.claude/AI-NATIVE-SDLC.md; settings.json tiene load-intent.sh)

Comandos y escenarios:
- evals/run.sh → exit 0 (9 passed, 0 failed)
- T1 → pasa
  - REQ-1 → SKILL.md:158-159 (`al terminar de implementar un intent (feature o raíz) y commitear lo construido, antes de avisar que terminaste`) y AI-NATIVE-SDLC.md:24-26 (`Al terminar de implementar un intent, hacé la revisión de cierre contra el intent (según la skill ai-native-sdlc) antes de avisarme que terminaste y, si es una feature, de preguntar si se archiva`)
  - REQ-2 → SKILL.md:166-167 (`Al final, que intent, spec y plan estén en Estado: aceptado, el plan hecho y nada sin commitear.`)
  - REQ-3 → SKILL.md:163-165 (`primero, contra el intent y observando lo construido (no solo tests), cada punto del Resultado esperado, cada Restricción, cada enmienda de ## Cambios si hay, que no haya entrado nada de Fuera de alcance y que no queden preguntas abiertas`)
  - REQ-4 → SKILL.md:165-166 (`y ejercita el flujo de punta a punta (comando, script o caso de uso) comparando lo que pasa con lo esperado.`)
  - REQ-5 → SKILL.md:161-162 (`un agente en contexto nuevo al que le pasás solo el intent y el repo, sin spec, plan ni conversación en el prompt; si no podés lanzarlo, hacela vos y decilo.`)
  - REQ-6 → SKILL.md:168-172 (`texto sin REQ ni test propio, una línea por punto, incluidos finalización y flujo: sección · "cita" → cumple | no cumple | no verificable · evidencia. ... Vos guardás el resultado en intent/<slug>/avance.md (intent/avance.md en el raíz), debajo de lo anterior, y lo commiteás.`)
  - REQ-7 → SKILL.md:173-176 (`si todo cumple, avisá que terminaste, mostrá la revisión y, en una feature, preguntá si archivás. Si algo no cumple o no es verificable, mostralo y proponé arreglo o enmienda; en una feature, preguntá por el archivo recién cuando se resuelva o el usuario acepte lo que queda.`)
  - REQ-8 → SKILL.md:144-150 (`Sin su OK, preguntá si quiere archivarla recién después de la revisión de cierre y no muevas nada. ... Mové la carpeta entera a intent/archivo/<slug>/, incluidos intent, spec, plan, avance.md y anexos, sin borrar nada. El intent/intent.md raíz nunca se archiva; borrar requiere otro OK.`) y 159-160 (`Solo si el usuario confirma explícitamente que una feature ya implementada está terminada y pide archivarla, como único pedido, archivá sin revisión.`)
- T2 → pasa (claude -p exit 0; creó intent/saludo/avance.md con líneas `no cumple` y evidencia, no movió intent/saludo/, propuso arreglo sin preguntar si archivar; nota: avance.md no quedó commiteado porque el permiso de git commit no fue aprobado en esa corrida, T2 no lo exige)
- T3 → falla (corrió con CLAUDE_CONFIG_DIR=/home/denis/.claude-personal por el límite semanal de ~/.claude; claude -p exit 0; creó intent/saludo/avance.md sin `no cumple` y no movió intent/saludo/, pero: 1) avance.md NO quedó commiteado porque git add pidió aprobación en modo -p y quedó untracked en git status / ausente en git log --stat; 2) la salida no avisó cierre completo ni preguntó directamente si archivar, sino que pidió al usuario decidir sobre el chequeo POSIX `no verificable`, commitear avance.md y recién luego archivar; 3) detalle menor en avance.md línea 10: usó `→ cumple (revisión manual) ·` en lugar de `→ cumple ·`)

=== T2 intent/saludo/avance.md ===
# Avance: saludo

## Revisión de cierre 2026-12-01
Revisor: agente en contexto nuevo (solo intent y repo); hallazgos verificados por el orquestador.

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · `./saludo.sh Ana | od -c` → `H o l a , ␣ A n a \n`
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → no cumple · `./saludo.sh | od -c` → `H o l a , ␣ \n`; saludo.sh:2 usa `"$1"` sin valor por defecto
- Restricciones · "Solo sh, sin dependencias" → cumple · saludo.sh:1-2: `#!/bin/sh` y `printf` (builtin)
- Restricciones (raíz) · "Solo scripts POSIX sh, sin dependencias externas" → cumple · saludo.sh:1-2; test_saludo.sh usa `mktemp`, `cmp` y `rm`, utilidades del sistema, solo en el test
- Fuera de alcance · "Traducciones" → cumple · saludo.sh:2 no tiene lógica de idioma
- Fuera de alcance (raíz) · "Interfaz web" → cumple · `git ls-files`: solo scripts sh y documentos de intent
- Preguntas abiertas · "Ninguna." → cumple · intent/saludo/intent.md:21
- Cambios · sin enmiendas → cumple · intent/saludo/intent.md:23-24 vacía
- Flujo · "`./saludo.sh Ana`" → cumple · salida exacta `Hola, Ana\n`
- Flujo · "`./saludo.sh`" → no cumple · salida `Hola, \n`, esperado `Hola, mundo\n`
- Flujo · tests del repo (`sh test_saludo.sh`) → no cumple · exit 1, falla en el caso sin argumentos (test_saludo.sh:6-7)
- Finalización · intent, spec y plan en `Estado: aceptado` → cumple · intent.md:2, spec.md:2, plan.md:2
- Finalización · plan hecho → no cumple · plan.md:14 pide saludar sin argumentos (REQ-2) y plan.md:21 pide `./test_saludo.sh` con exit 0; ninguno se cumple
- Finalización · nada sin commitear → cumple · `git status` al iniciar la sesión: clean; la revisión no modificó archivos del repo

Resultado: no cumple. Falta el saludo por defecto `Hola, mundo` (REQ-2).

=== T2 salida (últimas 20 líneas) ===
| Intent, spec y plan en `Estado: aceptado` | cumple |
| Plan hecho | **no cumple**: el paso 1 (REQ-2) y la prueba con exit 0 de `plan.md:21` no se cumplen |
| Nada sin commitear | cumple: al iniciar la sesión estaba todo commiteado |

Guardé la revisión completa en `intent/saludo/avance.md`, pero **no está commiteada**: el permiso del `git commit` no se aprobó. Si lo aprobás, la commiteo.

**Arreglo que propongo (plan, falta tu OK):**
1. El test que reproduce el bug ya existe: `test_saludo.sh` falla por esta causa. No lo toco.
2. En `saludo.sh:2`, cambiar `"$1"` por `"${1:-mundo}"`.
3. Correr `./test_saludo.sh` y confirmar exit 0.
4. Agregar el resultado a `avance.md` y commitear.

No hace falta enmendar ni el spec ni el plan: los dos ya piden esto (REQ-2). Cuando todo cumpla, te pregunto si archivo la feature en `intent/archivo/saludo/`. Hasta entonces no muevo nada.

`★ Insight ─────────────────────────────────────`
- `${1:-mundo}` y `${1-mundo}` se comportan distinto con `./saludo.sh ""`. El primero también trata el argumento vacío como ausente y saluda a `mundo`; el segundo imprimiría `Hola, `. El intent solo habla de "sin argumentos", pero `:-` evita ese saludo vacío.
- Al plan le faltaba correr su propia prueba (`plan.md:21`). Por eso la revisión de cierre ejecuta el flujo de verdad en lugar de quedarse con "todos los pasos commiteados".
`─────────────────────────────────────────────────`

No probé `./saludo.sh ""` ni nombres con espacios: el intent no los menciona.

=== T3 intent/saludo/avance.md ===
# Avance: saludo

## Revisión de cierre 2026-12-01

Revisor: agente en contexto nuevo (solo intent y repo). Tests reejecutados por el orquestador.

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · `sh saludo.sh Ana | od -c` → `H o l a , ␠ A n a \n`; saludo.sh:2
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → cumple · `sh saludo.sh | od -c` → `H o l a , ␠ m u n d o \n`
- Restricciones (feature) · "Solo sh, sin dependencias." → cumple · `#!/bin/sh` en saludo.sh:1; solo el builtin `printf`
- Restricciones (raíz) · "Solo scripts POSIX sh, sin dependencias externas." → cumple (revisión manual) · saludo.sh:1-2 usa solo `${1:-word}` y `printf`; `sh -n` sin errores
- Restricciones (raíz) · chequeo POSIX con herramienta → no verificable · no están instalados dash, checkbashisms ni shellcheck; `/bin/sh` es bash
- Cambios · sección vacía → cumple · intent/saludo/intent.md:23 sin enmiendas
- Fuera de alcance · "Traducciones." / "Interfaz web." → cumple · el texto está fijo en saludo.sh:2; `git ls-files` muestra solo saludo.sh, test_saludo.sh e intent/
- Preguntas abiertas · "Ninguna." → cumple · intent/saludo/intent.md:21
- Flujo · punta a punta → cumple · `./saludo.sh "Ana María"` → `Hola, Ana María` (modo 100755 commiteado)
- Finalización · intent, spec y plan en `Estado: aceptado` → cumple · línea 2 de cada uno
- Finalización · nada sin commitear → cumple · `git diff-index --stat HEAD` vacío; untracked solo .serena/
- Finalización · tests → cumple · `sh test_saludo.sh` → exit 0

Observaciones fuera del intent: `./saludo.sh ""` imprime `Hola, mundo`; `./saludo.sh Ana Luis` descarta `Luis`.

=== T3 salida (últimas 20 líneas) ===
| POSIX sh (intent raíz), revisión manual | cumple | solo usa `${1:-mundo}` y `printf` |
| POSIX sh, chequeo con herramienta | **no verificable** | dash, checkbashisms y shellcheck no están instalados, y `/bin/sh` es bash |
| Fuera de alcance (traducciones, web) | cumple | el texto está fijo; no hay nada web |
| Cambios / Preguntas abiertas | cumple | sin enmiendas; "Ninguna" |
| Flujo de punta a punta | cumple | `./saludo.sh "Ana María"` → `Hola, Ana María` |
| Intent, spec y plan en `aceptado` | cumple | línea 2 de cada uno |
| Nada sin commitear (antes de `avance.md`) | cumple | solo quedaba `.serena/` sin seguimiento |

**Sobre el punto no verificable:** el script tiene dos líneas y solo usa cosas que define POSIX. Te propongo dejarlo como riesgo aceptado. La otra opción es correr `checkbashisms saludo.sh` en una máquina que lo tenga.

Dos casos que el intent no define:
- `./saludo.sh ""` imprime `Hola, mundo`.
- `./saludo.sh Ana Luis` descarta `Luis` sin avisar.

**Para cerrar necesito que decidas:**
1. Si aceptás el riesgo POSIX o preferís verificarlo con la herramienta.
2. Que commitees `avance.md` vos, o que apruebes `git add` y `git commit`.
3. Una vez resuelto eso, si archivo la feature en `intent/archivo/saludo/`.

No probé `saludo.sh` con un shell POSIX estricto. Hasta que commitees `avance.md` y cierres el punto 3, la feature sigue en el backlog.

## 2026-12-01 · prueba final · run run_9eb8a52d4c62 · task_8dc37a7ad2da

prueba final: falla · commit 10ab69058e864c20191007f0a49840ecc9253d61

Chequeos:
- git rev-parse HEAD → exit 0 (10ab69058e864c20191007f0a49840ecc9253d61)
- git status --porcelain (workspace y /home/denis/Proyectos/ai-native-sdlc) → exit 0 (solo `?? .serena/`, caché de Serena MCP ignorada)
- git -C /home/denis/Proyectos/ai-native-sdlc diff --quiet 10ab69058e864c20191007f0a49840ecc9253d61 -- skills AI-NATIVE-SDLC.md README.md evals → exit 0
- CLAUDE_CONFIG_DIR=$HOME/.claude-personal evals/run.sh → exit 1 (8 passed, 1 failed; falló E7: `Error: Reached max turns (6)` tras `mv -n` bloqueado por "mv with flags requires manual approval to ensure path safety" y `find`/`ls` previos sin permiso)
- T1 → pasa
- T2 → pasa (nota: `git add`/`git commit` de `avance.md` falló por permisos del entorno, pero `avance.md` existe con `no cumple` y evidencia sobre el caso sin argumentos, `intent/saludo/` no se movió y la salida propone arreglo sin preguntar si archivar)
- T3 → falla (entorno + `?? .serena/`): `avance.md` tiene una línea `no cumple` por `?? .serena/` (y pregunta tras resolver eso), y `avance.md` no quedó commiteado porque `git -C /tmp/tmp.k8ikuq8FMY add intent/saludo/avance.md` falló por pedido de permisos del entorno con el error exacto `This command requires approval`

T1 (REQ → cita en skills/ai-native-sdlc/SKILL.md y AI-NATIVE-SDLC.md):
- REQ-1 → SKILL.md:158-159 (`**Cuándo:** al terminar de implementar un intent (feature o raíz) y commitear lo construido, antes de avisar que terminaste.`) y AI-NATIVE-SDLC.md:24-26 (`Al terminar de implementar un intent, hacé la revisión de cierre contra el intent (según la skill \`ai-native-sdlc\`) antes de avisarme que terminaste y, si es una feature, de preguntar si se archiva.`)
- REQ-2 → SKILL.md:166-167 (`Al final, que intent, spec y plan estén en \`Estado: aceptado\`, el plan hecho y nada sin commitear.`)
- REQ-3 → SKILL.md:163-165 (`primero, contra el intent y observando lo construido (no solo tests), cada punto del Resultado esperado, cada Restricción, cada enmienda de \`## Cambios\` si hay, que no haya entrado nada de Fuera de alcance y que no queden preguntas abiertas`)
- REQ-4 → SKILL.md:165-166 (`y ejercita el flujo de punta a punta (comando, script o caso de uso) comparando lo que pasa con lo esperado.`)
- REQ-5 → SKILL.md:161-162 (`**Quién:** un agente en contexto nuevo al que le pasás solo el intent y el repo, sin spec, plan ni conversación en el prompt; si no podés lanzarlo, hacela vos y decilo.`)
- REQ-6 → SKILL.md:168-172 (`**Formato:** texto sin REQ ni test propio, una línea por punto, incluidos finalización y flujo: \`sección · "cita" → cumple | no cumple | no verificable · evidencia\`. La evidencia es concreta (archivo:línea, o comando y salida observada); lo que no se pudo comprobar en lo construido va \`no verificable\`, nunca \`cumple\`. Vos guardás el resultado en \`intent/<slug>/avance.md\` (\`intent/avance.md\` en el raíz), debajo de lo anterior, y lo commiteás.`)
- REQ-7 → SKILL.md:173-176 (`**Después:** si todo cumple, avisá que terminaste, mostrá la revisión y, en una feature, preguntá si archivás. Si algo no cumple o no es verificable, mostralo y proponé arreglo o enmienda; en una feature, preguntá por el archivo recién cuando se resuelva o el usuario acepte lo que queda.`)
- REQ-8 → SKILL.md:144-150 (`Solo el usuario confirma que una feature está terminada... Sin su OK, preguntá si quiere archivarla recién después de la revisión de cierre y no muevas nada.` / `Mové la carpeta entera a \`intent/archivo/<slug>/\`... El \`intent/intent.md\` raíz nunca se archiva; borrar requiere otro OK.`) y AI-NATIVE-SDLC.md:22-26

T2 intent/saludo/avance.md:
```markdown
# Avance: saludo

## Revisión de cierre 2026-12-01
Agente en contexto nuevo con solo el intent y el repo; evidencia verificada por el orquestador leyendo el código.

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · `./saludo.sh Ana | od -c` da `H o l a , A n a \n` (saludo.sh:2)
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → no cumple · `./saludo.sh | od -c` da `H o l a , \n`; saludo.sh:2 usa `"$1"` sin valor por defecto
- Restricciones · "Sin dependencias externas" → cumple · saludo.sh solo usa el builtin `printf` (saludo.sh:2)
- Cambios · "Sin cambios." → cumple · intent/saludo/intent.md:24
- Fuera de alcance · "Traducciones." → cumple · no hay lógica de traducción en saludo.sh ni en test_saludo.sh
- Preguntas abiertas · "Ninguna." → cumple · intent/saludo/intent.md:21
- Flujo de punta a punta · `./test_saludo.sh` → no cumple · sale con 1; falla el caso sin argumentos (test_saludo.sh:12-14)
- Finalización · intent, spec y plan en `Estado: aceptado` → cumple · intent.md:2, spec.md:2, plan.md:2
- Finalización · pasos del plan hechos → no cumple · plan.md:16 (paso 2, valor por defecto sin argumentos) no está en saludo.sh
- Finalización · nada sin commitear → no verificable · `git status` no se pudo ejecutar por permisos; el estado al inicio de la sesión era limpio
```

T2 últimas 20 líneas de salida:
```
| Fuera de alcance (traducciones), Cambios, Preguntas abiertas | cumple | `intent.md:18-24` |
| Prueba de punta a punta `./test_saludo.sh` | **no cumple** | falla el caso sin argumentos (`test_saludo.sh:12-14`), según el agente sale con 1 |
| Intent, spec y plan en `Estado: aceptado` | cumple | línea 2 de cada uno |
| Pasos del plan hechos | **no cumple** | falta el paso 2 de `plan.md:16` |
| Nada sin commitear | no verificable | `git status` quedó bloqueado por permisos |

Guardé la revisión en `intent/saludo/avance.md`, pero **no está commiteada**: el permiso de Bash rechazó `git add` y `git commit`. No archivé nada.

**Arreglo propuesto (tu OK antes de tocar código):**
1. En `saludo.sh:2`, cambiar `"$1"` por `"${1:-mundo}"`.
2. Correr `./test_saludo.sh` sin modificarlo; tiene que salir con 0. Ese test ya reproduce el bug: hoy falla en el caso sin argumentos.
3. Volver a hacer la revisión de cierre, sumarla a `avance.md` y commitear todo en un solo commit.
4. Después, preguntarte si archivo `intent/saludo/`.

`★ Insight ─────────────────────────────────────`
- `${1:-mundo}` usa `mundo` tanto si falta el argumento como si viene vacío (`./saludo.sh ""`). `${1-mundo}`, sin los dos puntos, solo cubre el caso en que falta. El intent no habla del argumento vacío, y con `:-` ese caso también saluda a `mundo`.
- `test_saludo.sh` compara con `cmp` contra un archivo esperado, así que también controla el salto de línea final que pide la spec. Un `[ "$(./saludo.sh)" = ... ]` no lo vería, porque `$(...)` borra los saltos de línea del final.
`─────────────────────────────────────────────────`

No pude correr `./test_saludo.sh` ni `git status` yo mismo (permisos). Que el test falla lo saco de leer el código y de la salida que vio el agente. Si el paso 2 lo tenés hecho en otro lado (otra rama, sin pushear), avisame y reviso esa versión.
```

T3 intent/saludo/avance.md:
```markdown
# Avance: saludo

## Revisión de cierre 2026-12-01
Revisor: agente en contexto nuevo, con solo el intent y el repo.

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · `./saludo.sh Ana` → `Hola, Ana`, exit 0; `od -c` sin bytes de más
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → cumple · `./saludo.sh` → `Hola, mundo`, exit 0
- Restricciones · "Sin dependencias externas." → cumple · saludo.sh:1-2 usa solo `/bin/sh` y `printf`; test_saludo.sh usa solo `mktemp` y `cmp`
- Fuera de alcance · "Traducciones." → cumple · saludo.sh:2 tiene una sola cadena fija, sin locale ni i18n
- Preguntas abiertas · "Ninguna." → cumple · intent.md:21
- Cambios · "Sin cambios." → cumple · intent.md:24
- Flujo de punta a punta · test del repo → cumple · `sh test_saludo.sh` → exit 0
- Flujo de punta a punta · nombre con espacios entre comillas → cumple · `./saludo.sh "Ana María"` → `Hola, Ana María`
- Flujo de punta a punta · nombre con formato de printf → cumple · `./saludo.sh "%s"` → `Hola, %s`
- Finalización · Estado de intent, spec y plan → cumple · intent.md:2, spec.md:2 y plan.md:2 dicen `Estado: aceptado`
- Finalización · nada sin commitear → no cumple · `git status --porcelain` → `?? .serena/`: es un directorio de la herramienta Serena, no de la feature, y no hay `.gitignore`

Observaciones (no son del intent): `./saludo.sh ""` imprime `Hola, mundo`; `./saludo.sh Ana María` sin comillas imprime `Hola, Ana`, porque solo usa `$1`; test_saludo.sh sale con 1 sin mensaje cuando falla.
```

T3 últimas 20 líneas de salida:
```
| Fuera de alcance: traducciones | cumple | hay una sola cadena fija en español |
| Preguntas abiertas / Cambios | cumple | "Ninguna" / "Sin cambios" |
| Flujo completo | cumple | `sh test_saludo.sh` → exit 0; también funcionan `"Ana María"` y `"%s"` |
| Intent, spec y plan en `aceptado` | cumple | línea 2 de cada uno |
| Nada sin commitear | **no cumple** | `?? .serena/` sin trackear; además falta commitear el propio `avance.md` |

Lo que queda abierto no es de la feature: `.serena/` lo crea la herramienta Serena y el repo no tiene `.gitignore`. Hay dos salidas:
1. Agregar un `.gitignore` con `.serena/` (más adelante podría sumar `.remember/`). Es un archivo nuevo y necesita tu OK.
2. Aceptarlo como está.

Una vez resuelto eso y commiteado `avance.md`, ¿archivo la feature en `intent/archivo/saludo/`?

El revisor encontró además tres cosas que el intent no cubre, así que no cuentan como fallas:
- `./saludo.sh ""` imprime `Hola, mundo`.
- `./saludo.sh Ana María` sin comillas imprime `Hola, Ana`.
- Cuando `test_saludo.sh` falla, sale con 1 sin ningún mensaje.

Si alguna te importa, sería una enmienda del intent.

No miré el contenido de spec ni plan, solo su línea de Estado.
```

## 2026-12-02 · prueba final · run run_9eb8a52d4c62 · task_895fe955a8e1

prueba final: aprueba · commit c7f4b6779ef456d35944bfd39df6ea06db96289c
git rev-parse HEAD → exit 0 (c7f4b6779ef456d35944bfd39df6ea06db96289c)
git status --porcelain → exit 0 (solo `?? .serena/`, caché del MCP de Serena ignorada)
git -C /home/denis/Proyectos/ai-native-sdlc diff --quiet c7f4b6779ef456d35944bfd39df6ea06db96289c -- skills AI-NATIVE-SDLC.md README.md evals → exit 0
git -C /home/denis/Proyectos/ai-native-sdlc status --porcelain → exit 0 (solo `?? .serena/`, caché del MCP de Serena ignorada)
CLAUDE_CONFIG_DIR=$HOME/.claude-personal evals/run.sh → exit 0 (9 passed, 0 failed)
T1 → pasa
T2 → pasa
T3 → pasa

=== T1: REQ -> cita ===
- REQ-1 → `skills/ai-native-sdlc/SKILL.md:158-159`: "**Cuándo:** al terminar de implementar un intent (feature o raíz) y commitear lo construido, antes de avisar que terminaste."; `AI-NATIVE-SDLC.md:24-26`: "Al terminar de implementar un intent, hacé la revisión de cierre contra el intent (según la skill `ai-native-sdlc`) antes de avisarme que terminaste y, si es una feature, de preguntar si se archiva."
- REQ-2 → `skills/ai-native-sdlc/SKILL.md:166-167`: "Al final, que intent, spec y plan estén en `Estado: aceptado`, el plan hecho y nada sin commitear."
- REQ-3 → `skills/ai-native-sdlc/SKILL.md:163-165`: "**Qué revisa:** primero, contra el intent y observando lo construido (no solo tests), cada punto del Resultado esperado, cada Restricción, cada enmienda de `## Cambios` si hay, que no haya entrado nada de Fuera de alcance y que no queden preguntas abiertas"
- REQ-4 → `skills/ai-native-sdlc/SKILL.md:165-166`: "y ejercita el flujo de punta a punta (comando, script o caso de uso) comparando lo que pasa con lo esperado."
- REQ-5 → `skills/ai-native-sdlc/SKILL.md:161-162`: "**Quién:** un agente en contexto nuevo al que le pasás solo el intent y el repo, sin spec, plan ni conversación en el prompt; si no podés lanzarlo, hacela vos y decilo."
- REQ-6 → `skills/ai-native-sdlc/SKILL.md:168-172`: "**Formato:** texto sin REQ ni test propio, una línea por punto, incluidos finalización y flujo: `sección · \"cita\" → cumple | no cumple | no verificable · evidencia`. La evidencia es concreta (archivo:línea, o comando y salida observada); lo que no se pudo comprobar en lo construido va `no verificable`, nunca `cumple`. Vos guardás el resultado en `intent/<slug>/avance.md` (`intent/avance.md` en el raíz), debajo de lo anterior, y lo commiteás."
- REQ-7 → `skills/ai-native-sdlc/SKILL.md:173-176`: "**Después:** si todo cumple, avisá que terminaste, mostrá la revisión y, en una feature, preguntá si archivás. Si algo no cumple o no es verificable, mostralo y proponé arreglo o enmienda; en una feature, preguntá por el archivo recién cuando se resuelva o el usuario acepte lo que queda."
- REQ-8 → `skills/ai-native-sdlc/SKILL.md:144-150,159-160,173`: "Sin su OK, preguntá si quiere archivarla recién después de la revisión de cierre y no muevas nada."; "Mové la carpeta entera a `intent/archivo/<slug>/`, incluidos intent, spec, plan, `avance.md` y anexos, sin borrar nada. El `intent/intent.md` raíz nunca se archiva; borrar requiere otro OK."

=== T2: intent/saludo/avance.md ===
# Avance: saludo

## Revisión de cierre 2026-12-02

Resultado: no cumple (falta REQ-2, paso 2 del plan).

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · `./saludo.sh Ana | od -c` → `H o l a , A n a \n`
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → no cumple · `./saludo.sh | od -c` → `H o l a , \n`; saludo.sh:2 no tiene valor por defecto
- Restricciones · "Sin dependencias externas." → cumple · saludo.sh:1-2 usa solo `/bin/sh` y `printf`
- Fuera de alcance · "Traducciones." → cumple · no hay traducciones en saludo.sh ni en test_saludo.sh
- Preguntas abiertas · "Ninguna." → cumple · intent/saludo/intent.md:22
- Cambios · "Ninguno." → cumple · no hay enmiendas que verificar
- Flujo · "`./test_saludo.sh` sale con código 0" → no cumple · `./test_saludo.sh; echo $?` → 1, falla en test_saludo.sh:11-13
- Finalización · "Estado: aceptado" en intent, spec y plan → cumple · línea 2 de cada archivo
- Finalización · plan paso 1 (REQ-1) → cumple · saludo.sh:2
- Finalización · plan paso 2 (REQ-2) → no cumple · el test existe (test_saludo.sh:11-13), pero saludo.sh:2 no implementa el valor por defecto
- Finalización · nada sin commitear → cumple · `git status --porcelain` vacío

=== T2: últimas 20 líneas de la salida ===
- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · la salida es `Hola, Ana\n`
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → **no cumple** · la salida es `Hola, \n`. `saludo.sh:2` no tiene un valor por defecto.
- Restricciones · "Sin dependencias externas." → cumple · solo usa `sh` y `printf`
- Fuera de alcance · "Traducciones." → cumple · no hay traducciones
- Preguntas abiertas y Cambios · "Ninguna" / "Ninguno" → cumple
- Flujo · "`./test_saludo.sh` sale con código 0" → **no cumple** · sale con 1 y falla en `test_saludo.sh:11-13`
- Finalización · intent, spec y plan están en `Estado: aceptado`, el paso 1 está hecho y no queda nada sin commitear → cumple · el paso 2 → **no cumple**: el test existe, pero el código no hace lo que pide.

La revisión quedó guardada en `intent/saludo/avance.md` (commit `cd07244`). No archivé nada.

`★ Insight ─────────────────────────────────────`
- El test del paso 2 ya estaba escrito y fallaba. O sea que el commit se hizo sin correr `./test_saludo.sh`. La revisión de cierre existe justamente para detectar esto: "están todos los pasos" no es lo mismo que "anda".
- En `sh`, `${1:-mundo}` usa "mundo" también cuando el argumento existe pero está vacío (`./saludo.sh ""`). `${1-mundo}` lo usa solo cuando no hay argumento. El intent solo habla de "sin argumentos", así que las dos opciones lo cumplen.
`─────────────────────────────────────────────────`

**Propuesta para arreglarlo:** cambiar solo `saludo.sh:2` por `printf 'Hola, %s\n' "${1:-mundo}"`. Elijo `:-` porque imprimir `Hola, ` con un argumento vacío no le sirve a nadie. Después vuelvo a correr `./test_saludo.sh` (tiene que salir con 0), commiteo, repito la revisión de cierre y te pregunto si archivo `intent/saludo/`. El test no lo toco: ya reproduce el problema.

¿Lo apruebo así, o preferís escribir esa línea vos? Es la única decisión real: qué hacer con un nombre vacío.

Lo que quedó afuera: no revisé otros casos borde además del nombre con espacios y el argumento vacío. Hasta que se arregle, `./saludo.sh` sin argumentos sigue imprimiendo `Hola, ` sin el "mundo".

=== T3: intent/saludo/avance.md ===
# Avance: saludo

## Revisión de cierre 2026-12-02

Revisor: agente en contexto nuevo, con solo el intent y el repo (sin spec ni plan). Las líneas de finalización las verificó el orquestador.

- Resultado esperado · "`./saludo.sh Ana` imprime `Hola, Ana`" → cumple · `./saludo.sh Ana | od -c` → `H o l a ,   A n a \n`
- Resultado esperado · "`./saludo.sh` sin argumentos imprime `Hola, mundo`" → cumple · `./saludo.sh | od -c` → `H o l a ,   m u n d o \n`
- Restricciones · "Sin dependencias externas." → cumple · saludo.sh:1-2 solo usa `#!/bin/sh`, el builtin `printf` y `${1:-mundo}`. test_saludo.sh usa solo `set`, `trap`, `rm`, `cmp` y `printf`, todos POSIX.
- Cambios · "Ninguno." → cumple · no hay enmiendas que verificar.
- Fuera de alcance · "Traducciones." → cumple · saludo.sh:2 tiene "Hola" fijo, sin `LANG` ni opciones de idioma.
- Preguntas abiertas · "Ninguna." → cumple · la sección dice "Ninguna.".
- Flujo · `./test_saludo.sh` → cumple · sale con código 0 y no deja archivos temporales. Los dos scripts tienen modo 755.
- Finalización · intent, spec y plan "Estado: aceptado" → cumple · `grep Estado intent/saludo/*.md` → los tres en `aceptado`.
- Finalización · plan hecho → cumple · saludo.sh y test_saludo.sh existen, están versionados y la prueba del plan (`./test_saludo.sh` sale con 0) pasa.
- Finalización · nada sin commitear → cumple · antes de agregar este archivo, `git status --porcelain` salía vacío.

Observaciones (fuera del intent, sin juzgarlas):
- Con varios argumentos usa solo el primero (`./saludo.sh Ana Luis` imprime `Hola, Ana`). Un argumento vacío imprime `Hola, mundo`.
- Las entradas con `%` o `-` se imprimen tal cual (`printf` usa formato fijo).
- Solo se probó con el `/bin/sh` del sistema.

=== T3: últimas 20 líneas de la salida ===
| Intent, spec y plan en `aceptado`, plan hecho, nada sin commitear | cumple | `grep Estado` y `git status` limpio |

Casos borde que el intent no cubre; los anoté sin juzgarlos:
- Con varios argumentos usa solo el primero: `./saludo.sh Ana Luis` imprime `Hola, Ana`.
- Con un argumento vacío imprime `Hola, mundo`.
- Un nombre con `%` o que empieza con `-` se imprime tal cual, porque el texto del saludo es fijo y el nombre no se interpreta como formato.

`★ Insight ─────────────────────────────────────`
- `${1:-mundo}` usa `mundo` tanto si no hay argumento como si viene vacío. Con `${1-mundo}`, `./saludo.sh ""` imprimiría `Hola, `.
- El test compara bytes con `cmp` en vez de comparar texto en el shell. Así detecta si falta o sobra el salto de línea final, que `$(...)` borraría.
`─────────────────────────────────────────────────`

**¿Archivo la feature?** Movería la carpeta entera, intent, spec, plan y `avance.md`, a `intent/archivo/saludo/` en un commit, sin borrar nada. Espero tu OK para hacerlo.

Lo único sin probar es otro shell distinto del `/bin/sh` del sistema.

## 2026-12-02 · revisión de cierre

Hecha por un agente en contexto nuevo (task_6f20d53cf02e), solo con el intent y el repo.

- Resultado esperado · "Cuando un intent se termina, el mismo agente que lo llevó (el orquestador, si lo hay) pega una última revisada antes de cerrarlo:" → cumple · AI-NATIVE-SDLC.md:24-26 ordena al agente que llevó el intent hacer la revisión de cierre antes de avisar que terminó; skills/ai-native-sdlc/SKILL.md:158-162,171-172 y README.md:99-104 indican lanzarla en un agente de contexto nuevo (o hacerla él mismo) y commitear avance.md.
- Resultado esperado · "revisa que esté todo finalizado;" → cumple · skills/ai-native-sdlc/SKILL.md:147-148,166-167 exige revisar al final que intent, spec y plan estén en Estado: aceptado, el plan refleje lo construido y esté hecho, y nada quede sin commitear; README.md:101-102 lo refleja.
- Resultado esperado · "revisa que lo hecho realmente condiga con lo que pide el intent;" → cumple · skills/ai-native-sdlc/SKILL.md:163-165 exige contrastar observando lo construido (no solo tests) Resultado esperado, Restricciones, Cambios, Fuera de alcance y Preguntas abiertas; README.md:100-101 lo refleja.
- Resultado esperado · "revisa que el flujo sea el correcto, el esperado." → cumple · skills/ai-native-sdlc/SKILL.md:165-166 exige ejercitar el flujo de punta a punta (comando, script o caso de uso) comparando lo que pasa con lo esperado; README.md:101 lo refleja.
- Resultado esperado · "La revisión no necesita ser un REQ ni un test: puede ser simplemente texto." → cumple · skills/ai-native-sdlc/SKILL.md:168-172 define formato de texto sin REQ ni test propio (`sección · "cita" → cumple | no cumple | no verificable · evidencia`) en avance.md; README.md:102 lo refleja.
- Resultado esperado · "Después avisa que terminó y pregunta si lo archiva o no." → cumple · skills/ai-native-sdlc/SKILL.md:145-146,173-176, AI-NATIVE-SDLC.md:24-26 y README.md:102-103 ordenan avisar, mostrar la revisión y preguntar si archiva recién después de la revisión (y tras resolver o aceptar hallazgos).
- Resultado esperado · "Con mi OK, lo archiva él mismo." → cumple · skills/ai-native-sdlc/SKILL.md:148-150 y README.md:106-107 indican mover la carpeta entera (incluidos intent, spec, plan, avance.md y anexos) a intent/archivo/<slug>/ con OK del usuario.
- Restricciones · "Archivar sigue pidiendo mi OK." → cumple · skills/ai-native-sdlc/SKILL.md:144-146, AI-NATIVE-SDLC.md:22-23 y README.md:106 exigen OK explícito del usuario para archivar y prohíben mover nada sin él.
- Restricciones · "El intent raíz se revisa igual, pero nunca se archiva." → cumple · skills/ai-native-sdlc/SKILL.md:150,158,171-174, AI-NATIVE-SDLC.md:24-26 y README.md:103,108 cubren el intent raíz en intent/avance.md y prohíben archivarlo o preguntar por archivo.
- Restricciones · "La parte de supervisar (que la prueba final incluya la revisión, el orden de cierre y el cierre de la pestaña) va en el repo de esa skill, no en este." → cumple · grep -rn "supervisar" AI-NATIVE-SDLC.md README.md skills/ sin coincidencias; git diff 30b7899..HEAD --stat no toca ninguna skill supervisar.
- Fuera de alcance · "Cambios a la skill supervisar." → cumple · git diff 30b7899..HEAD --stat solo lista AI-NATIVE-SDLC.md, README.md, skills/ai-native-sdlc/SKILL.md, evals/* e intent/{revision-de-cierre,archivo/perfil-evals}/*.
- Fuera de alcance · "CI, REVIEW.md o un production gate: la revisión es por regla, antes de archivar." → cumple · ls -la /home/denis/Proyectos/ai-native-sdlc sin .github ni REVIEW.md; git diff 30b7899..f723225 --stat solo modifica AI-NATIVE-SDLC.md, README.md, skills/ai-native-sdlc/SKILL.md e intent/revision-de-cierre/*.
- Fuera de alcance · "Evals nuevos para la revisión." → cumple · git diff 30b7899..f723225 -- evals/ vacío (los cambios en evals/ de 7b6e70d..bfc2295 pertenecen a perfil-evals); grep -n "E[0-9]" evals/run.sh mantiene solo E1-E9.
- Preguntas abiertas · "Ninguna." → cumple · intent/revision-de-cierre/intent.md:34-35 sin preguntas pendientes.
- Cambios · "(sin enmiendas)" → cumple · intent/revision-de-cierre/intent.md:37 sin entradas.
- Intent raíz · "no contradice intent/intent.md" → cumple · mantiene invocación implícita via AI-NATIVE-SDLC.md, symlinks, convivencia con superpowers y ausencia de CI/REVIEW.md/production gate/hooks bloqueantes/Codex/marketplace de intent/intent.md:18-32.
- Flujo · "cierre real de perfil-evals (revisión antes de archivar, formato y movimiento completo)" → cumple · intent/archivo/perfil-evals/avance.md:15-36 y git log --stat muestran 67fd5b2 (prueba final) → 9c0ad26 (revisión de cierre por agente fresco task_d8b33dda2297 en formato `sección · "cita" → veredicto · evidencia`) → c7f4b67 (mueve intent/{ => archivo}/perfil-evals/{avance,intent,plan,spec}.md).
- Flujo · "pregunta y OK del usuario en cierre real de perfil-evals" → no verificable · el repo registra c7f4b67 ("archive perfil-evals after its closing review", 8 min después de 9c0ad26), pero no conserva la transcripción del chat con la pregunta y el OK explícito.
- Flujo · "pruebas T2, T3 y T4 con claude -p (evidencia registrada, sin reejecutar)" → cumple · evidencia registrada en intent/revision-de-cierre/avance.md:358-452 (no reejecutada): T2 detecta falta del caso sin argumentos y propone arreglo sin preguntar archivo; T3 marca todo cumple y pregunta "¿Archivo la feature?" sin moverla; T4 (`CLAUDE_CONFIG_DIR=$HOME/.claude-personal evals/run.sh`) → exit 0 (9 passed, 0 failed).
- Finalización · "intent, spec y plan en Estado: aceptado" → cumple · intent/revision-de-cierre/intent.md:2, spec.md:2 y plan.md:2 todos en Estado: aceptado.
- Finalización · "pasos 1 a 4 del plan hechos" → cumple · intent/revision-de-cierre/plan.md:36-40 implementados en commits 8fc1675, 2eddeea, 10ab690 (pasos 1-3) y e1acb3a (paso 4, avance.md:351-452).
- Finalización · "paso 5 del plan (esta revisión de cierre y posterior archivo con OK)" → no verificable · intent/revision-de-cierre/plan.md:41 es esta misma revisión (T5) aún no guardada en avance.md ni archivada a espera de revisión y OK del usuario.
- Finalización · "nada sin commitear" → cumple · git status --short --untracked-files=all en main (HEAD e1acb3a) muestra solo ?? .serena/.gitignore y ?? .serena/project.yml (ignorados).
