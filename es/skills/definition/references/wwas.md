# Elementos porqué-qué-aceptación (WWA)

Propósito: escribir elementos del backlog que lleven su razón estratégica, una descripción breve y criterios de aceptación de alto nivel, para que el equipo pueda decidir con contexto de negocio y mantener el elemento negociable.
Úsalo cuando: comuniques la intención estratégica a un equipo multifuncional, escribas incrementos de producto o descompongas funcionalidades en elementos de trabajo donde la razón deba viajar con el elemento.

## Formato

| Parte | Contenido | Límite |
|---|---|---|
| Título | Lo que se entregará | una línea |
| Porqué | Conexión con el contexto estratégico y los objetivos del equipo | 1-2 frases |
| Qué | Descripción breve y enlace al diseño; un recordatorio de la discusión, no una especificación | 1-2 párrafos |
| Aceptación | Resultados observables de alto nivel, no una especificación detallada | 3-5 viñetas |

## Procedimiento

1. Define el porqué estratégico: vincula el trabajo con los objetivos del negocio y del equipo (meta, resultado clave o hito).
2. Describe el qué de forma concisa y referencia los diseños.
3. Escribe los criterios de aceptación a nivel de resultado.
4. Asegura la independencia: los elementos se pueden construir en cualquier orden.
5. Mantenlos negociables: invita a la conversación en lugar de fijar restricciones; el detalle surge mientras se construye.
6. Haz que cada elemento sea valioso: entrega valor medible al usuario o al negocio.
7. Asegura la capacidad de prueba: los resultados son observables y verificables.
8. Dimensiona para la estimación de un sprint; divide si no cabe (`references/epic-hypothesis-and-breakdown.md`).

## Plantilla

```
Título: <qué se entrega>
Porqué: <contexto estratégico, 1-2 frases, nombrando el objetivo>
Qué: <descripción breve, enlace al diseño; las especificaciones detalladas surgen en la conversación>
Aceptación:
- <resultado observable>
- <resultado observable>
- <resultado observable>
```

## Ejemplo (solo la forma)

Título: seguimiento de gasto en tiempo real. Porqué: los usuarios necesitan retroalimentación inmediata para tomar decisiones conscientes sobre su presupuesto; respalda la meta de mejorar la conciencia financiera. Qué: agregar un seguimiento que se actualice al registrar gastos y muestre la semana actual frente al presupuesto. Aceptación: los totales se actualizan dentro de los dos segundos posteriores al registro; el avance del presupuesto se muestra con una barra; el presupuesto restante es visible de un vistazo; se manejan correctamente varias categorías.

## Cuándo preferir otro formato

Usa historias de usuario cuando el rol sea la variable clave (`references/user-stories.md`); usa job stories cuando la situación guíe el diseño (`references/job-stories.md`). Un elemento WWA es un buen envoltorio para un elemento técnico o habilitador cuyo valor solo se ve a través de su razón.

## Cómo saber que funcionó

- El porqué de cada elemento nombra una meta que existe en el plan.
- Las viñetas de aceptación son resultados que un revisor puede observar, no pasos de implementación.
- Los elementos se pueden reordenar sin que unos rompan a otros.
