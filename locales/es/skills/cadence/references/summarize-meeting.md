# Resumir una reunión

Propósito: convertir una transcripción, el resumen de una grabación o notas sueltas en una minuta estructurada con decisiones, dueños y fechas, con la que alguien que no estuvo pueda actuar en menos de un minuto.

Úsalo cuando: ya ocurrió una reunión y su resultado se debe compartir, dar seguimiento o convertir en tareas.

## Paso 1: Acepta el insumo en cualquier forma

Transcripción completa, notas sueltas, un resumen generado por una herramienta, o varios de ellos juntos. Si el insumo es escaso, trabaja con lo que hay y lista lo que falta en lugar de llenar los huecos.

## Paso 2: Lee con estas preguntas

- ¿Quiénes asistieron y con qué rol?
- ¿Cuál era la agenda o el tema principal?
- ¿Qué se decidió? ¿Qué solo se discutió?
- ¿Cuáles son los siguientes pasos, quién es dueño de cada uno, para cuándo?
- ¿Qué sigue abierto y quién puede responderlo?
- ¿Dónde discreparon o expresaron preocupación las personas?

## Paso 3: Extrae

| Elemento | Regla |
|---|---|
| Participantes | De las presentaciones, etiquetas de quien habla o menciones; roles en lugar de nombres salvo que el contexto necesite nombres |
| Temas | Hilos principales, en el orden en que importaron |
| Decisiones | Solo acuerdos explícitos; cita la redacción cuando importe |
| Acciones | Tarea, dueño, fecha límite; si no se dijo el dueño o la fecha, márcalo, nunca lo inventes |
| Preguntas abiertas | Con la persona o equipo que debe responder |
| Citas clave | Solo afirmaciones que valga la pena conservar textualmente |

Discutido no es decidido. Mantén ambos separados.

## Paso 4: Escribe el resumen

```
## Resumen de la reunión

**Fecha y hora**: [fecha, inicio-fin]
**Participantes**: [roles]
**Tipo**: [planning, review, 1:1, interesados, sesión de trabajo]
**Tema**: [título corto]

### Resumen
[3-5 oraciones: qué se cubrió y qué se concluyó]

### Decisiones
1. **[Decisión]** - [contexto y razón]

### Acciones
| # | Acción | Dueño | Fecha límite | Estatus |
|---|---|---|---|---|

### Puntos destacados de la discusión
**[Tema]**: puntos clave, opiniones distintas, conclusión.

### Preguntas abiertas
- [Pregunta] - requiere aporte de [rol o equipo]

### Siguientes pasos
- [Qué sigue]; próxima reunión: [fecha si se mencionó]
```

## Paso 5: Idioma y extensión

- Palabras sencillas; explica el argot o las siglas una vez.
- Objetivo: reporta lo que se dijo, no opiniones sobre ello. Usa "nosotros" para mantener la voz del equipo.
- Pon las decisiones y acciones antes que la narrativa.
- Para una reunión de más de una hora aproximadamente, agrega un resumen de tres líneas arriba del resumen completo.
- Reuniones grandes o mixtas: divide la discusión por tema.

## Paso 6: Guarda y da seguimiento

Guarda en Markdown, con nombre de fecha y tema. Luego ofrece, sin hacer nada de esto por iniciativa propia:

- Enviar las notas a los participantes.
- Crear tareas a partir de las acciones (cada una con su dueño y fecha).
- Redactar una actualización para interesados con base en las decisiones (`/pm:stakeholders`).
- Registrar las decisiones en el registro de decisiones y los riesgos o dependencias nuevos en sus registros (`/pm:records`, `/pm:risks`, `/pm:dependencies`).

Enviar o publicar espera la aprobación del usuario.

## Verificaciones de calidad

- Cada acción tiene dueño y fecha, o está marcada como que le falta uno.
- Cada decisión se puede rastrear a algo dicho en la reunión.
- Lo que no se dijo está listado como pregunta abierta, no afirmado como hecho.
- Una persona que faltó a la reunión puede saber qué cambia para ella.

## Cómo saber que funcionó

- Las decisiones y acciones aparecen antes que la narrativa.
- No se inventó ningún dueño ni fecha; los huecos están señalados.
- "Discutido" y "decidido" están separados.
- Las notas se guardaron y, donde corresponde, los seguimientos se propusieron en lugar de enviarse.
