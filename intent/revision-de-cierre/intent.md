# Intención: revisión de cierre contra el intent
Autor: Denis · Estado: aceptado · Fecha: 2026-12-01

## Problema
El intent representa el pedido; puede tener un spec, un plan, etc. Pero cuando un intent se
termina, nadie se asegura de que lo hecho realmente condiga con lo que pide antes de cerrarlo y
archivarlo. Quiero asegurarme de que se está cumpliendo lo que realmente están pidiendo.

## Resultado esperado
- Cuando un intent se termina, el mismo agente que lo llevó (el orquestador, si lo hay) pega una
  última revisada antes de cerrarlo:
  - revisa que esté todo finalizado;
  - revisa que lo hecho realmente condiga con lo que pide el intent;
  - revisa que el flujo sea el correcto, el esperado.
- La revisión no necesita ser un REQ ni un test: puede ser simplemente texto.
- Después avisa que terminó y pregunta si lo archiva o no.
- Con mi OK, lo archiva él mismo.

## Usuarios y sistemas afectados
Yo y los agentes que llevan intents en mis proyectos: la skill `ai-native-sdlc` (cerrar y
archivar una feature) y el `README.md` de este repo.

## Restricciones
- Archivar sigue pidiendo mi OK.
- El intent raíz se revisa igual, pero nunca se archiva.
- La parte de `supervisar` (que la prueba final incluya la revisión, el orden de cierre y el
  cierre de la pestaña) va en el repo de esa skill, no en este.

## Fuera de alcance
- Cambios a la skill `supervisar`.
- CI, `REVIEW.md` o un production gate: la revisión es por regla, antes de archivar.
- Evals nuevos para la revisión.

## Preguntas abiertas
- Ninguna.

## Cambios
