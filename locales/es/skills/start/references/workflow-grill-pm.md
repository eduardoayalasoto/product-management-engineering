# Flujo: grill-pm (interrogar un plan de entrega antes de ejecutarlo)

Propósito: cuestionar un plan de entrega una decisión a la vez, con una respuesta recomendada para cada una, hasta fijar el resultado, las medidas, la responsabilidad, el riesgo y los límites; nada se ejecuta antes de eso.
Úsalo cuando: un plan o una meta esté difuso ("mejorar la entrega", "volver a encarrilar el proyecto") y estés por iniciar el ciclo del proyecto o una revisión de salud.

Método detrás: `/pm:project-management` (pronóstico de flujo, gobierno de entrega con agentes, manual del ciclo de PM) y `/pm:risks` (pre-mortem).

## Reglas de la entrevista

1. Una pregunta por turno.
2. Da siempre una respuesta recomendada y la razón.
3. Busca en el espacio de trabajo antes de preguntar: un reporte guardado, un registro o una exportación de tareas puede ya responderlo.
4. Recorre el árbol de decisiones en profundidad primero; anota qué respuestas dependen de las anteriores.
5. Lleva las preguntas respondidas en una lista corta para que ninguna se repita.
6. No ejecutes nada durante la entrevista.

Formato del turno:

```
Pregunta i de n: <una pregunta precisa>
Recomendado: <respuesta, con la razón>
(¿Confirmas o lo cambias?)
```

## Árbol de decisiones

| Rama | Pregunta | Respuesta recomendada |
|---|---|---|
| 1 Resultado | ¿Qué único resultado observable significa terminado, y qué verificación lo prueba? | Un artefacto nombrado más una verificación que pase o falle contra él |
| 2 Medición | ¿Estás midiendo el flujo (trabajo en curso, rendimiento, tiempo de ciclo, antigüedad de los elementos) antes de pronosticar? | Mide primero; un pronóstico sobre un flujo no medido es ruido (`/pm:project-management`) |
| 3 Honestidad del pronóstico | ¿Alguna fecha de este plan es una promesa de un solo punto? | Reemplázala por un rango y una confianza; rechaza pronósticos con menos de 10 elementos terminados |
| 4 Responsabilidad | Para cada tarea que ejecutará un agente, ¿quién es el responsable humano y quién revisa? | Nombra a ambos ahora; la compuerta del ciclo rechaza el plan en caso contrario |
| 5 Derechos de decisión | ¿Quién responde por cada entregable y decisión, y a quién te diriges primero? | Llena el RACI y el directorio (`/pm:project-management`, matriz RACI y de contactos) |
| 6 Riesgo | ¿Se ha hecho un pre-mortem de este plan? | Treinta minutos: "fracasó; ¿por qué?"; convierte los grupos principales en riesgos con responsable (`/pm:risks`) |
| 7 Dependencias | ¿Qué insumos externos necesita la ruta crítica, y están fechados y confirmados? | Lista cada uno con proveedor y fecha (`/pm:dependencies`) |
| 8 Presupuestos | ¿Cuáles son los topes de reintentos e iteraciones, y quién revisa los escalamientos? | 3 intentos por tarea, 12 iteraciones por meta, una persona nombrada |
| 9 Estatus derivado | ¿El estatus se autorreporta o se deriva de señales? | Derívalo y compáralo con el reporte para encontrar sandías (verde por fuera, rojo por dentro) |

Adapta las ramas al plan: una pregunta puramente de planeación puede detenerse tras las ramas 1 a 3 y 5 a 7.

## Condiciones de parada

- Todas las ramas resueltas: pasa las decisiones fijadas al flujo correcto: una pregunta va a la revisión de salud (`references/workflow-project-health.md`), una meta va al ciclo (`references/workflow-pm-loop.md`).
- El usuario dice que pares y ejecutes: continúa con las ramas sin resolver listadas como supuestos abiertos (`/pm:capacity-changes`).
- Abandonado: ofrece guardar la lista parcial de preguntas y respuestas para después, y escríbela solo con aprobación.

## Cómo saber que funcionó

- Cada rama tiene una respuesta confirmada o modificada, o está listada como supuesto abierto.
- El traspaso nombra el resultado fijado, su verificación, los responsables y los límites.
- Ningún paso del plan se ejecutó antes de que terminara la entrevista.
