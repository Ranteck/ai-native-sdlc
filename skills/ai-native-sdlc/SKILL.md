---
name: ai-native-sdlc
description: Plantillas y reglas de la cadena de artefactos del AI-Native SDLC (intent.md → spec.md → plan.md en intent/). Usar al escribir, actualizar o enmendar intent.md, spec.md o plan.md; cuando el usuario describe algo nuevo para construir (proyecto o feature grande); o cuando un pedido podría apartarse de la intención original del proyecto; o al cerrar, revisar contra el intent, archivar o reabrir una feature.
---

# AI-Native SDLC: cadena de artefactos

Basado en "The AI-Native SDLC Playbook" de Anthropic. Cada etapa deja un archivo versionado y
la siguiente arranca leyéndolo. `intent.md` es el norte del proyecto: todo lo demás deriva de él.

```
intent/
├── intent.md      qué se quiere, por qué y bajo qué restricciones (palabras del usuario)
├── spec.md        requisitos y comportamiento derivados del intent
├── plan.md        archivos, orden de trabajo, riesgos y cómo se prueba
├── avance.md      revisión de cierre contra el intent (también en <slug>/)
├── <slug>/        features grandes posteriores, mismo trío; no contradicen el intent raíz
└── archivo/       features terminadas, cada una en <slug>/
```

Antes de cada etapa, consultá `python3 <ruta absoluta de supervisar/scripts/nivel>` si la skill
supervisar está instalada. En segundo plano, usá su `assets/segundo-plano.md` para la tanda,
firmas, decisiones, frenos y cierre: sustituye las puertas de aprobación y uso de superpowers
de esta skill para features delegadas. En foco rigen las puertas habituales. En turno-noche
manda esa skill, que permite stories autónomas sin firma cuando no requieren decisiones.

Intent, spec y plan arrancan con `Estado: borrador`. En foco, mostrá cada uno al usuario y pedí aprobación
explícita antes de marcarlo `Estado: aceptado` y pasar de etapa: intent aceptado antes del spec,
spec aceptado antes del plan y plan aceptado antes de implementar. El silencio no es aprobación.

En foco, cuando corran brainstorming o writing-plans de superpowers, mandan sus formatos y puertas de
aprobación. Esta skill solo agrega la trazabilidad al intent y la ubicación en `intent/` o en
`intent/<slug>/`; no sustituye esos formatos ni sus revisiones. Las plantillas y límites de abajo
rigen cuando escribís los artefactos sin esas skills.

## Escribir intent.md

1. Escribilo a partir de lo que el usuario ya dijo, con sus palabras. Preguntá solo lo que falte
   para completar Problema, Resultado esperado y Fuera de alcance; no hagas un interrogatorio.
2. Lo que no se pudo responder va a "Preguntas abiertas"; no lo inventes.
3. Usá como máximo 400 palabras. Mostráselo y pedí confirmación; en foco, solo entonces `Estado: aceptado`; en segundo plano, mediante firma intent.

```markdown
# Intención: <nombre>
Autor: <nombre> · Estado: borrador · Fecha: <AAAA-MM-DD>

## Problema
<qué no se puede hacer hoy y a quién le cuesta>

## Resultado esperado
<cómo se ve "mejor", observable por un usuario; si se puede medir, con qué, el umbral y cuándo se mira>

## Usuarios y sistemas afectados
<quién y qué toca>

## Restricciones
<técnicas, de seguridad, tiempos, presupuesto, lo que no se negocia>

## Fuera de alcance
<lo que este proyecto NO es ni va a hacer>

## Preguntas abiertas
<lo que todavía no se sabe; marcá lo que hay que responder antes del spec; si no hay, solo `Ninguna.`>

## Cambios
<AAAA-MM-DD: qué cambió y por qué, con aprobación explícita del usuario>
```

## Escribir spec.md

Sale de un `intent.md` aceptado, con respuesta a las preguntas que marca como previas al spec;
las demás se responden en el spec o pasan a Concerns. Describí qué debe pasar, no cómo
implementarlo: sin archivos, estructura de código ni arquitectura. Usá como máximo 650 palabras y conservá Concerns.
Numerá los requisitos como `REQ-n` con MUST (obligatorio), SHOULD (recomendado) o MAY (opcional).
Cada REQ debe citar de dónde sale en el intent; si no sale de ahí, no lo incluyas: preguntá si
corresponde enmendar el intent. Cada capacidad lleva al menos un escenario GIVEN/WHEN/THEN.
Cada REQ lleva al menos un criterio de aceptación observable; un escenario puede cubrir varios REQ
si su THEN permite comprobar cada uno.
En foco, si viene de brainstorming, guardá su spec acá, respetando su formato y puertas de aprobación,
y agregá la trazabilidad de cada REQ al intent y su criterio de aceptación.

```markdown
# Spec: <nombre> (desde intent.md <fecha>)
Estado: borrador

## Requisitos
- REQ-1 MUST: <comportamiento observable>. Origen: <sección y cita del intent>.
- REQ-2 SHOULD: <comportamiento recomendado>. Origen: <sección y cita del intent>.
- REQ-3 MAY: <comportamiento opcional>. Origen: <sección y cita del intent>.

## Capacidades y escenarios
### <capacidad> (REQ-<n>)
- GIVEN <contexto inicial>
- WHEN <acción o evento>
- THEN <resultado observable>
<repetí por capacidad; incluí rechazos relevantes>

## Concerns
<riesgos de seguridad, cumplimiento, UX o técnicos para que el usuario decida>
```

## Escribir plan.md

Sale de un spec aceptado, antes de tocar código. Usá como máximo 750 palabras y no incluyas código.
Verificá qué archivos existen antes de nombrarlos; diferenciá los que vas a crear y nunca inventes
archivos existentes. Conservá archivos, orden de trabajo, riesgos y prueba.
La tabla "Tests a escribir" vincula cada test con los REQ que cubre: todo REQ MUST necesita al
menos un test. `Señal para volver atrás:` se fija antes de entregar, y todo lo de `Antes de la prueba final:` tiene que poder
comprobarse en el commit; lo que cambia la máquina va en `Después del merge:`.
En foco, si writing-plans produce el plan, manda su formato, incluidos los detalles que
pida, y se guarda acá; el plan igual debe llevar la trazabilidad REQ → test y la aprobación
explícita del usuario antes de implementar.

```markdown
# Plan: <feature> (desde spec.md <fecha> e intent.md <fecha>)
Estado: borrador

## Archivos que cambian
<archivos existentes verificados y archivos nuevos identificados como tales>

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| <test> | REQ-<n> |
<incluí al menos un test por cada REQ MUST del spec>

## Orden de trabajo
1. <paso y REQ que implementa>

## Riesgos
<qué se puede romper>

## Entrega y vuelta atrás
Antes de la prueba final: <pasos que se comprueban en el commit>
Después del merge: <pasos sobre lo que cambia la máquina>
Comprobación: <qué observar para dar cada paso por bueno>
Señal para volver atrás: <qué observación obliga a deshacer>
Cómo deshacer: <pasos exactos>
<o una sola línea `No aplica: <motivo>`>

## Prueba
<comandos, tests y chequeos manuales; qué resultado demuestra cada REQ>
```

## Registrar decisiones

Cuando el spec o el repo no resuelven una decisión cara de revertir (límites entre componentes,
contratos, modelos de datos, tecnología nueva), registrala en
`intent/<slug>/decisiones/<n>-<tema>.md` desde `assets/decision.md`. «Enfoques» del spec, si lo tiene,
remite a ese registro en vez de repetirla.

## Guarda contra el desvío

Antes de proponer un plan o un cambio, compará el pedido con `intent/intent.md` raíz y con
`intent/<slug>/intent.md` de la feature relevante, o `intent/archivo/<slug>/intent.md` si está
archivada. Si no está claro qué feature aplica, preguntá.
- Encaja → seguí, respetando las aprobaciones de etapa.
- Toca "Fuera de alcance" o cambia el concepto → frená y decilo con la cita concreta del intent.
  Opciones: descartarlo, o enmendar el intent correspondiente (entrada en `## Cambios` con fecha y
  motivo). Solo se enmienda con OK explícito del usuario; nunca en silencio ni contradiciendo
  el intent raíz.

## Cerrar y reabrir una feature

Todo lo que está en `intent/` fuera de `intent/archivo/` es el backlog, incluidos los borradores.
Un artefacto preparado por otro agente queda en `Estado: borrador` hasta la aprobación que
corresponda al nivel. `archivo` es un nombre reservado: si una feature nueva se llamaría así, elegí otro
slug y decilo.

- Si al terminar la implementación `plan.md` no refleja lo construido, actualizalo antes de la
  revisión de cierre (o, si archivás sin revisión, en el mismo commit del archivo). Mové la
  carpeta entera a `intent/archivo/<slug>/`, incluidos intent, spec, plan, `avance.md` y anexos,
  sin borrar nada. El `intent/intent.md` raíz nunca se archiva; borrar requiere otro OK.
- Después del merge y antes de archivar (en el intent raíz, antes de avisar que terminaste), hacé
  los pasos de `Después del merge:` del plan y su `Comprobación:`, y
  anotalos en `avance.md`. Ante la `Señal para volver atrás:`, deshacé según el plan, anotalo y
  preguntá antes de cerrar.
- Si un pedido toca una feature archivada, leé `intent/archivo/<slug>/` para contrastarlo.
  Si hay que modificarla, proponé reabrirla y devolvela a `intent/<slug>/` solo con OK del usuario.
- Para migrar un proyecto existente, proponé las candidatas y archivá solo el conjunto que
  el usuario confirme; no deduzcas que están terminadas porque dicen `Estado: aceptado`.

### Revisión de cierre

- **Cuándo:** al terminar de implementar un intent (feature o raíz) y commitear lo construido,
  antes de avisar que terminaste. Solo si el usuario confirma explícitamente que una feature ya
  implementada está terminada y pide archivarla, como único pedido, archivá sin revisión.
- **Quién:** un agente en contexto nuevo al que le pasás solo el intent y el repo, sin spec, plan
  ni conversación en el prompt; si no podés lanzarlo, hacela vos y decilo.
- **Qué revisa:** primero, contra el intent y observando lo construido (no solo tests), cada
  punto del Resultado esperado, cada Restricción, cada enmienda de `## Cambios` si hay, que no
  haya entrado nada de Fuera de alcance y que cada pregunta abierta esté respondida o en Concerns; y ejercita el flujo
  de punta a punta (comando, script o caso de uso) comparando lo que pasa con lo esperado. Al
  final, que intent, spec y plan estén en `Estado: aceptado`, el plan hecho y nada sin commitear.
  Por cada falla de `avance.md` cuya línea de causa falte o no cumpla «Causa», agregá
  `causa: falta en «<falla>»: <qué falta>`: no frena el cierre, y quien guarda `avance.md` la completa.
- **Formato:** texto sin REQ ni test propio, una línea por punto, incluidos finalización y flujo:
  `sección · "cita" → cumple | no cumple | no verificable · evidencia`. La evidencia es concreta
  (archivo:línea, o comando y salida observada); lo que no se pudo comprobar en lo construido va
  `no verificable`, nunca `cumple`. Vos guardás el resultado en `intent/<slug>/avance.md`
  (`intent/avance.md` en el raíz), debajo de lo anterior, y lo commiteás.
- **Deuda:** el revisor agrega una línea por ítem que quede pendiente,
  `deuda · <tipo> · impacto <n> · riesgo <n> · esfuerzo <n> · <ítem>`, con tipo `código`,
  `arquitectura`, `pruebas`, `dependencias`, `documentación` o `infraestructura` y escala de 1 a 5.
  Quien guarda `avance.md` las suma con `python3 <carpeta de esta skill>/scripts/deuda agregar
  --archivo intent/deuda.md --item "<ítem>" --tipo <tipo> --impacto <n> --riesgo <n> --esfuerzo <n>
  --origen intent/<slug>/`. Un ítem se vuelve intent solo si el usuario lo elige; entonces
  `python3 <carpeta de esta skill>/scripts/deuda vincular --archivo intent/deuda.md --item "<ítem>"
  --intent intent/<slug>/intent.md`.
- **Causa:** debajo de cada falla anotada en `avance.md` va, en un solo renglón que empieza con `causa:`, sin viñeta,
  `causa: <qué la produjo> · capa: <control|test|regla|ninguna|pendiente> · cambio: <qué cambiamos para que no se repita>`;
  si la causa pide trabajo, también va a la deuda.
  - **Capa:** lo más fuerte que podía atrapar la falla: `control` (bloquea o avisa solo), `test`,
    `regla` (obligación escrita que un agente lee) o `ninguna`, con su motivo. Es la que debió
    atraparla, no la del arreglo: el cambio va ahí y, si va a una más débil o no hay, la capa queda igual
    y decís por qué.
  - **Causa confirmada:** una reproducción falla antes del arreglo y pasa después; sin test posible,
    citá la evidencia que la muestra. Si falta, no propongas control, test ni regla:
    `causa: sin confirmar, <hipótesis> · capa: pendiente · cambio: <cómo confirmarla>`.
  - **Control o test:** entra con la primera falla. El cambio nombra la corrida que falla antes y
    pasa después, y los casos sanos que no marca.
  - **Regla nueva por iniciativa propia:** solo si ningún control ni test puede atrapar la causa y esa
    misma causa, confirmada, aparece en dos tareas distintas, sin commit culpable ni PR en común (un
    síntoma parecido no alcanza), o en una sola si es crítica (pierde datos, toca dinero o seguridad, o
    deja `main` inutilizable), y lo aclara. Buscala antes en los otros `avance.md`, también en
    `intent/archivo/`; si es el primer caso y no es crítica, va `capa: regla · cambio: sin regla, primer caso`.
    La regla dice cuándo aplica y cubre solo esos casos; el cambio los cita y agrega «sin contrastar».
    Corregir un texto ambiguo no es una regla nueva.
- **Después:** si todo cumple, archivá la feature y avisá con la revisión. Para el intent raíz,
  mostrá la revisión al avisar que terminaste. Si algo `no cumple` o es `no verificable`,
  mostralo y proponé arreglo o enmienda. Archivá la feature cuando se resuelva o el usuario
  acepte lo pendiente.
