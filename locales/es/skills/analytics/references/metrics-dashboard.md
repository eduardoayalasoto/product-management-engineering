# Dashboard de métricas

Diseña un dashboard de métricas de producto con las métricas correctas, definiciones, visualizaciones, cadencia de revisión y umbrales de alerta.

Úsalo cuando: crees un dashboard, definas indicadores clave de desempeño (KPI), configures la analítica de producto o construyas un plan de monitoreo. El método de north star está en `/pm:go-to-market`; los detalles de la especificación de métricas están en `references/metric-definitions.md`.

## Términos

- **Métricas**: todo lo medible. **KPI**: unas pocas métricas cuantitativas clave que se siguen durante un periodo más largo. **North-star metric**: un KPI centrado en el cliente que lidera el éxito del negocio.

## Cuatro criterios de una buena métrica

1. Comprensible: crea un lenguaje común.
2. Comparativa: se muestra en el tiempo o frente a un grupo, no como una foto fija.
3. Una razón o tasa: más reveladora que un conteo bruto.
4. Que cambie el comportamiento: si una métrica no cambia lo que haces, es una mala métrica.

## Tipos de métricas

| Par | Significado |
|---|---|
| De vanidad vs accionable | Solo las métricas accionables cambian el comportamiento |
| Cualitativa vs cuantitativa | La cuantitativa dice qué, la cualitativa dice por qué; sigue hablando con los clientes |
| Exploratoria vs de reporte | Explora los datos en busca de sorpresas; reporta sobre métricas conocidas |
| Rezagada vs adelantada | Los indicadores adelantados (por ejemplo, quejas antes del churn) dan un aprendizaje más rápido |

## Cinco acciones

1. Audita las métricas actuales contra los cuatro criterios.
2. Actualiza los dashboards para que las métricas clave sean buenas.
3. Identifica las métricas de vanidad y úsalas con cuidado.
4. Clasifica los indicadores adelantados y rezagados.
5. Elige un problema y profundiza en sus datos.

## Paso 1: Capas

| Capa | Contenido |
|---|---|
| North star | La métrica única de entrega de valor |
| Entradas (3-5) | Palancas que la impulsan |
| Salud | Salvaguardas: latencia, tasa de errores, satisfacción, volumen de soporte |
| Negocio | Ingresos, costo, economía unitaria (`references/saas-metrics.md`) |

## Paso 2: Especifica cada métrica

| Métrica | Definición (numerador, denominador, ventana) | Fuente de datos | Visualización | Meta | Umbral de alerta |
|---|---|---|---|---|---|

## Paso 3: Disposición

```
[ NORTH STAR: métrica, valor, tendencia vs periodo anterior ]
[ Sparkline de entrada 1 ] [ Sparkline de entrada 2 ]
[ Sparkline de entrada 3 ] [ Sparkline de entrada 4 ]
[ SALUD: latencia | tasa de errores | satisfacción ]
[ NEGOCIO: ingresos recurrentes | costo de adquisición | valor de vida | churn ]
```

Pon arriba la pregunta que debe responder quien lo ve; muestra la meta y el periodo anterior junto al valor; usa tasas y tendencias en lugar de números aislados; marca los periodos incompletos.

## Paso 4: Cadencia de revisión

| Frecuencia | Contenido |
|---|---|
| Diaria | Salud operativa: errores, latencia, flujos críticos |
| Semanal | Métricas de entrada y tendencias de engagement |
| Mensual | North star, métricas de negocio, avance de objetivos |
| Trimestral | Revisión estratégica y recalibración de métricas |

## Paso 5: Alertas

Define qué umbrales disparan una investigación, a quién se alerta y por qué canal, y el tiempo de respuesta esperado. Prefiere pocas alertas con sentido; parte de un rango normal visto en el historial, no de una suposición. Liga cada alerta a un primer paso de diagnóstico (`references/usage-data-investigation.md`).

## Paso 6: Herramientas

Elige según el contexto: una herramienta de analítica de producto para el comportamiento, una herramienta de dashboards basada en SQL para las tablas de negocio, una herramienta de monitoreo de operaciones para la salud. Elige la que el equipo ya opera.

## Resultado

Una especificación en markdown con la tabla de métricas, la disposición, la cadencia y las reglas de alerta.

## Cómo saber que funcionó

- Cada métrica tiene una definición, una fuente, una meta y un umbral de alerta.
- Cada métrica pasa la prueba de cambiar el comportamiento, con un responsable con nombre.
- La cadencia de revisión y los destinatarios de las alertas están escritos.
