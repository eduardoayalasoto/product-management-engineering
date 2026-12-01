---
name: analytics
description: "Úsala cuando una decisión de producto dependa de datos: analizar el resultado de una prueba A/B, hacer análisis de cohortes o de retención, escribir o revisar SQL a partir de una pregunta de negocio, diseñar un dashboard de métricas, especificar una métrica, calcular la economía unitaria de un SaaS, diseñar un experimento o investigar por qué se movió una métrica. Dirige hacia métodos específicos con plantillas, fórmulas y verificaciones, e impone consultas de solo lectura, definiciones precisas de métricas y un manejo de datos de usuarios que cuide la privacidad."
---

# Analytics

La analítica convierte una pregunta en una decisión que alguien puede defender. El trabajo está sobre todo en la pregunta y en la definición, luego en la consulta y después en la interpretación. Esta skill es un enrutador más un conjunto de principios; cada método vive en un archivo de referencia.

## Principios

1. **Define antes de calcular.** "Usuario activo" no significa nada hasta que se escriben el evento, la ventana y el denominador (`references/metric-definitions.md`).
2. **Primero la decisión.** Parte de la decisión que informa el número y de qué resultado la cambiaría.
3. **Compara, no tomes una foto fija.** Las razones, las tasas y las tendencias en el tiempo revelan más que los totales.
4. **Lo estadístico no es lo práctico.** Un aumento significativo puede ser demasiado pequeño para importar; un aumento grande en una muestra diminuta puede ser ruido.
5. **Revisa los datos antes del resultado.** Valores faltantes, duplicados, zonas horarias y desajustes de razones rompen las conclusiones en silencio.
6. **La cantidad necesita calidad.** Los números dicen qué; las entrevistas y las grabaciones dicen por qué.
7. **Etiqueta la certeza.** Separa los valores medidos, las estimaciones y los supuestos.

## Reglas de seguridad

- **Consulta en solo lectura.** Usa sentencias select contra una réplica o un almacén de datos; nunca ejecutes escrituras, borrados ni cambios de esquema como parte del análisis. Muestra una consulta a su responsable antes de ejecutarla en un sistema de producción.
- **Privacidad.** Usa el mínimo de datos personales necesario; prefiere agregados e identificadores seudónimos; no pegues datos personales ni que identifiquen a clientes en documentos compartidos ni en prompts; sigue las reglas de retención y consentimiento de la organización; suprime los grupos muy pequeños al reportar.
- **Reproducibilidad.** Guarda la consulta o el script y su rango de fechas junto con el resultado.

## Qué método usar y cuándo

| Pregunta | Empieza con |
|---|---|
| ¿Ganó la prueba y lo lanzamos? | `references/ab-test-analysis.md` |
| ¿Cómo debemos diseñar el experimento? | `references/experiment-design.md` |
| ¿Cómo varía la retención por grupo y en el tiempo? | `references/cohort-analysis.md`, `references/retention-diagnostics.md` |
| Tengo una pregunta de negocio y necesito una consulta | `references/sql-queries.md` |
| ¿Qué debe mostrar el dashboard y cuándo alertar? | `references/metrics-dashboard.md` |
| ¿Cómo se define exactamente esta métrica, quién es su responsable y cuáles son sus umbrales? | `references/metric-definitions.md` |
| ¿Es saludable la economía unitaria? | `references/saas-metrics.md` |
| ¿Por qué se movió esta métrica? | `references/usage-data-investigation.md` |
| ¿Qué métrica única muestra el valor entregado? | Método de north star en `/pm:go-to-market` |
| ¿Qué significan el valor p, el intervalo, la potencia y el MDE para mi decisión? | `references/experiment-statistics.md` |
| ¿Qué marco e indicadores se ajustan a nuestra etapa y cómo defino la adopción? | `references/metric-frameworks.md` |

## Flujo típico

1. Declara la decisión y la métrica (definición, fuente, responsable).
2. Revisa la calidad y el tamaño de los datos.
3. Analiza (consulta, cohorte, prueba).
4. Interpreta con significancia práctica y salvedades.
5. Recomienda y nombra la siguiente pregunta o experimento.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/ab-test-analysis.md` | Evalúes un experimento: validez, significancia, salvaguardas, lanzar/extender/detener |
| `references/experiment-design.md` | Planees la hipótesis, el tamaño de muestra, las salvaguardas y las reglas de término |
| `references/cohort-analysis.md` | Construyas tablas y curvas de retención y comparaciones de adopción de funcionalidades |
| `references/retention-diagnostics.md` | Diagnostiques por qué la retención es baja o cambió |
| `references/sql-queries.md` | Conviertas una pregunta de negocio en una consulta legible y segura |
| `references/metrics-dashboard.md` | Diseñes capas de métricas, la disposición del dashboard, la cadencia y las alertas |
| `references/metric-definitions.md` | Escribas una especificación de métrica con fuente, responsable y umbrales |
| `references/saas-metrics.md` | Calcules métricas de ingresos recurrentes, retención y eficiencia |
| `references/usage-data-investigation.md` | Investigues paso a paso el movimiento de una métrica |
| `references/product-instrumentation.md` | Instrumentes un producto ya lanzado: qué medir, cómo mantenerlo sin cookies y privado, y cómo leer los datos de vuelta |
| `references/delivery-metrics.md` | Midas la entrega y el flujo del equipo: tendencia de velocidad, rendimiento, tiempo de ciclo y de entrega, escape de defectos |
| `references/experiment-statistics.md` | Expliques valores p, intervalos, MDE y potencia; tipos de prueba, trampas de detención, ordenar experimentos, lista de lanzamiento y reporte de resultados |
| `references/metric-frameworks.md` | Elijas un marco de embudo, de experiencia o de north star; indicadores por etapa; adopción de funcionalidades; lectura de curvas de retención |
| `references/scripts.md` | Corras la calculadora de tamaño de muestra o las tablas de retención, cohortes y embudo |

## Skills relacionadas

`/pm:go-to-market` para el método de north star y el trabajo de crecimiento, `/pm:measure-operate` para la medición posterior al lanzamiento, `/pm:discovery` para el lado cualitativo, `/pm:risks` cuando las brechas de datos amenacen un plan, `/pm:records` para registrar las decisiones que respalda el análisis.

## Cómo saber que funcionó

- Cada número del resultado tiene una definición escrita, una fuente y un rango de fechas.
- Las consultas se ejecutaron en solo lectura y los datos personales se minimizaron o se agregaron.
- La recomendación indica la significancia práctica, las salvedades y el siguiente paso.
