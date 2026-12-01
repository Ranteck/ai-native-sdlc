# Spec: revisión de cierre contra el intent (desde intent.md 2026-12-01)
Estado: aceptado

## Requisitos
- REQ-1 MUST: cuando termina de implementar un intent (de feature o raíz), antes de avisar que
  terminó, el agente que lo llevó hace la revisión de cierre. Origen: Resultado esperado, "pega
  una última revisada antes de cerrarlo".
- REQ-2 MUST: la revisión verifica que esté finalizado: intent, spec y plan en `Estado:
  aceptado`, todos los pasos del plan hechos y nada sin commitear. Origen: Resultado esperado,
  "revisa que esté todo finalizado".
- REQ-3 MUST: la revisión contrasta lo construido con cada punto del intent: cada parte del
  Resultado esperado observando lo construido, no solo los tests; cada Restricción; que nada de
  Fuera de alcance haya entrado; cada enmienda de `## Cambios`; y que no queden preguntas
  abiertas. Origen: Resultado esperado, "lo hecho realmente condiga con lo que pide el intent".
- REQ-4 MUST: la revisión ejercita de punta a punta el flujo que describe el intent (corre el
  comando, el script o el caso de uso) y compara lo que pasa con lo esperado. Origen: Resultado
  esperado, "el flujo sea el correcto, el esperado".
- REQ-5 SHOULD: la revisión la hace un agente en contexto nuevo que recibe solo el intent y el
  repo, sin spec, plan ni conversación; si no se puede lanzar uno, la hace el mismo agente y lo
  dice. Origen: Resultado esperado, "realmente condiga"; Problema, "lo que realmente están
  pidiendo".
- REQ-6 MUST: el resultado es texto, sin REQ ni test propio: una línea por punto revisado,
  `sección · "cita" → cumple | no cumple | no verificable · evidencia`, guardada y commiteada en
  el `avance.md` de la feature (`intent/avance.md` si es el raíz). Origen: Resultado esperado,
  "puede ser simplemente texto".
- REQ-7 MUST: si todo cumple, el agente avisa que terminó, muestra la revisión y pregunta si
  archiva. Si algo no cumple o no es verificable, lo muestra y propone arreglarlo o enmendar el
  intent, y pregunta por el archivo solo cuando eso se resuelve o el usuario acepta lo que queda.
  Origen: Resultado esperado, "avisa que terminó y pregunta si lo archiva o no".
- REQ-8 MUST: el mismo agente archiva solo con OK del usuario, moviendo la feature entera como
  hoy; sin OK no mueve nada, y el intent raíz se revisa pero nunca se archiva. Origen: Resultado
  esperado, "Con mi OK, lo archiva él mismo"; Restricciones.

## Capacidades y escenarios
### Cierre con todo cumplido (REQ-1 a REQ-4, REQ-6, REQ-7)
- GIVEN una feature con todos los pasos del plan hechos y commiteados
- WHEN el agente termina la implementación
- THEN antes de decir "terminé" registra en `avance.md` una línea por punto del intent, todas
  `cumple`, la commitea, la muestra y pregunta si archiva

### Algo no cumple (REQ-3, REQ-7)
- GIVEN tests en verde, pero el intent pide un paso que lo construido no hace
- WHEN corre la revisión
- THEN la línea de ese punto dice `no cumple` con evidencia y el agente propone el arreglo o la
  enmienda, sin preguntar por el archivo
- GIVEN algo de Fuera de alcance quedó implementado
- THEN la revisión lo marca `no cumple`

### Revisor fresco (REQ-5)
- GIVEN el agente puede lanzar subagentes
- THEN el revisor recibe solo el intent y el repo

### Archivar (REQ-8)
- GIVEN la revisión mostrada y el usuario responde que sí
- THEN el agente mueve la feature entera a `intent/archivo/<slug>/`; sin ese sí, no mueve nada
- GIVEN se revisó el intent raíz
- THEN no se propone archivarlo

## Concerns
- El intent dice que revisa "el mismo agente"; REQ-5 propone que la encargue a uno fresco, para
  no compartir sus puntos ciegos. Si no, REQ-5 se va.
- "Flujo" lo interpreto como el comportamiento de punta a punta (REQ-4); el orden intent → spec
  → plan ya lo cubre REQ-2.
- Cada cierre cuesta un agente más, y es por regla: sin eval, nada impide saltearla.
- Si `supervisar` suma la revisión a su prueba final, conviene que use este formato.
- No es retroactiva: lo ya archivado no se revisa.
