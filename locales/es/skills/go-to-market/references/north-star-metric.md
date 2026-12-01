# North-star metric

Define una north-star metric (NSM) centrada en el cliente y de tres a cinco métricas de entrada que formen una constelación de métricas. Clasifica primero el juego del negocio y luego valida contra siete criterios.

Úsalo cuando: elijas la métrica clave, configures un marco de métricas, decidas qué medir o corrijas una métrica que se siente equivocada (por ejemplo, actividad contada como valor). Para dashboards y especificaciones de métricas consulta `/pm:analytics`.

## Qué es y qué no es

- **Es:** un único indicador centrado en el cliente del valor que los clientes obtienen, y un indicador adelantado del éxito del negocio a largo plazo. Los resultados clave pueden expresar el cambio esperado en ella.
- **No es:** varias métricas, una cifra de ingresos o de valor de vida del cliente (los ingresos son un indicador rezagado y no están centrados en el cliente), un conjunto de objetivos y resultados clave (OKR) (eso es una técnica de metas), ni una estrategia (aunque elegirla es una decisión estratégica).

## Paso 1: Clasifica el juego del negocio

| Juego | Pregunta central | Forma típica de la métrica |
|---|---|---|
| Atención | ¿Cuánto tiempo pasan los clientes con el producto? | Tiempo o sesiones que cuentan como uso significativo |
| Transacción | ¿Cuántas transacciones ocurren entre los clientes y la plataforma? | Transacciones completadas de un tipo definido |
| Productividad | ¿Con qué eficiencia terminan las personas su trabajo o alcanzan sus metas? | Tareas o resultados completados por periodo |

El juego decide qué tipo de north star tiene sentido.

## Paso 2: Propón dos o tres candidatas y valida

| # | Criterio | Significado |
|---|---|---|
| 1 | Fácil de entender | Todos en la organización pueden explicarla |
| 2 | Centrada en el cliente | Refleja el valor entregado, no solo ingresos o actividad bruta |
| 3 | Valor sostenible | Señala hábito y engagement a largo plazo |
| 4 | Alineación con la visión | Se mueve con el avance hacia la misión |
| 5 | Cuantitativa | Numérica, claramente medida |
| 6 | Accionable | Los equipos pueden moverla mediante producto, marketing y operaciones |
| 7 | Indicador adelantado | Predice el éxito futuro del negocio y los ingresos |

Rechaza también las candidatas que sean métricas de vanidad o fáciles de manipular sin entregar valor. Recomienda la más fuerte con el razonamiento.

## Paso 3: Métricas de entrada

Define de tres a cinco entradas que impulsen más directamente la north star. Cada una debe ser más fácil de mover en el corto plazo, contribuir directamente al resultado, mostrar dónde enfocarse, poder ser de un solo equipo y, en conjunto, explicar el movimiento de la north star sin traslaparse.

## Plantilla de resultado

```
## Marco north-star: [producto]   Juego: [atención / transacción / productividad]
Métrica: [nombre preciso]   Definición: [numerador, denominador, ventana]
Por qué esta métrica: [valor, adelantada, accionable]   Actual: [valor o desconocido]   Meta: [objetivo]
Validación: criterio | ¿cumple? | notas   (siete filas más no es vanidad y no es manipulable)
Entradas: métrica | impulsa la north star mediante | responsable | actual | meta
Constelación: north star -> entradas -> acciones de los equipos (árbol)
Contramétricas: métrica | de qué protege
Opciones rechazadas: por qué no usuarios activos diarios, ingresos u otras elecciones comunes similares
```

## Reglas

- Mide el valor entregado, no la actividad; los usuarios activos diarios cuentan solo si el uso activo equivale a valor.
- Las contramétricas protegen contra la manipulación (cuando una métrica se vuelve una meta deja de ser una buena medida).
- Revísala cada año o cuando el modelo de negocio cambie de forma importante.
- Siguientes pasos: un dashboard completo y especificaciones de métricas (`/pm:analytics`), resultados clave a partir de estas métricas (`/pm:strategy`), las consultas para calcularlas.

## Cómo saber que funcionó

- Se nombra una métrica con una definición exacta y una clasificación de juego.
- Cada uno de los siete criterios tiene un cumple o no cumple con su razón, y las tres a cinco entradas tienen responsables.
- Se registran al menos una contramétrica y una elección común rechazada.
