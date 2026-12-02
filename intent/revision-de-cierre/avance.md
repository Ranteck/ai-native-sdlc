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
