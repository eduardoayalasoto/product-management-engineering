# Árbol de oportunidades y soluciones

Propósito: estructurar el discovery para que el equipo mapee el espacio del problema antes de elegir soluciones. El árbol vincula un resultado deseado con oportunidades de los clientes, soluciones candidatas y los experimentos que las prueban.
Úsalo cuando: haya un resultado objetivo y muchas ideas, cuando las ideas salten directo a funcionalidades o cuando debas decidir qué construir a continuación.

## Los cuatro niveles

| Nivel | Qué va ahí | Reglas |
|---|---|---|
| Resultado deseado (arriba) | Un resultado medible de producto o de negocio, por ejemplo "subir la retención a 7 días a 40%". Viene de las metas o de la estrategia | Un resultado por árbol. Si tienes tres, dibuja tres árboles |
| Oportunidades | Necesidades, dolores o deseos de los clientes encontrados en la investigación. Escritas desde el lado del cliente: "Me cuesta...", "Ojalá pudiera..." | Son problemas, no funcionalidades. Agrupa las relacionadas; divide las grandes en hijas |
| Soluciones | Formas posibles de atender una oportunidad | Al menos tres por oportunidad antes de elegir. Todo el trío de producto (producto, diseño, ingeniería) idea; con frecuencia ingeniería tiene las mejores ideas |
| Experimentos | Pruebas rápidas y baratas del supuesto más riesgoso detrás de una solución | Prefiere pruebas donde el participante arriesga algo (tiempo, dinero, reputación) sobre pruebas de opinión. Ver `references/assumptions.md` y `references/ideas-and-experiments.md` |

## Procedimiento

1. **Fija el resultado.** Confirma un único resultado medible. Si es vago, reescríbelo con una métrica, una línea base y una ventana.
2. **Mapea las oportunidades.** A partir de entrevistas, analítica, soporte y solicitudes, enumera de 3 a 7 oportunidades. Agrupa los duplicados. Redacta cada una como lo diría el cliente.
3. **Prioriza las oportunidades.** Califica con el puntaje de oportunidad (importancia x (1 - satisfacción), ambas normalizadas a 0-1) cuando tengas datos de encuesta; si no, ordena de forma cualitativa. Detalles en `/pm:definition`. Conserva las dos o tres primeras.
4. **Genera soluciones.** Para cada oportunidad conservada, tres o más soluciones desde los puntos de vista de producto, diseño e ingeniería. No te comprometas con la primera idea.
5. **Diseña experimentos.** Para las soluciones más prometedoras, uno o dos experimentos con hipótesis, método, métrica y umbral de éxito.
6. **Dibuja el árbol** como una jerarquía con sangría:

```
Resultado: <métrica, línea base -> meta, ventana>
+- Oportunidad A (puntaje, evidencia)
|  +- Solución A1
|  |  +- Experimento: <hipótesis | método | métrica | umbral>
|  +- Solución A2
|  +- Solución A3
+- Oportunidad B
   +- ...
```

## Principios de operación

- Oportunidades, no funcionalidades: los clientes describen necesidades; el equipo diseña la solución.
- Compara y contrasta: elegir entre tres supera aceptar una.
- El discovery no es lineal: cuando un experimento falla, descarta la solución, vuelve a la oportunidad y explora otra rama.
- Actualízalo cada semana conforme llegan entrevistas, analítica y experimentos; un árbol que no se edita está muerto.
- Vincula cada oportunidad con la evidencia de la que salió (entrevista, consulta, ticket).

## Cómo saber que funcionó

- El árbol tiene exactamente un resultado y cada oportunidad cita su evidencia.
- Cada oportunidad priorizada tiene al menos tres soluciones y la elegida tiene un experimento en curso o planeado.
- El árbol cambió desde la última revisión (se agregó, se descartó o se promovió una rama).
