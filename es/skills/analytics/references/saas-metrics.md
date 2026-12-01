# Métricas de negocios de ingresos recurrentes

Fórmulas y guía de lectura para negocios de tipo suscripción: ingresos, retención, economía unitaria y eficiencia. Indica siempre el periodo, la definición de "cliente" y la fuente de datos.

Úsalo cuando: construyas la capa de negocio de un dashboard, dimensiones el crecimiento, juzgues la economía de un canal o de un plan, o prepares una revisión de producto de estilo financiero.

## Ingresos y crecimiento

| Métrica | Fórmula |
|---|---|
| Ingresos recurrentes mensuales (MRR) | Suma de las cuotas mensuales normalizadas de suscripción de los clientes activos |
| Ingresos recurrentes anuales (ARR) | MRR x 12 |
| MRR nuevo | MRR de los clientes nuevos de este mes |
| MRR de expansión | Aumento de los clientes existentes (mejoras de plan, asientos extra, uso) |
| MRR de contracción | Disminución de los clientes existentes |
| MRR perdido (churned) | MRR perdido por clientes cancelados |
| MRR neto nuevo | Nuevo + expansión - contracción - perdido |
| Tasa de crecimiento del MRR | (MRR actual - MRR anterior) / MRR anterior |

## Retención

| Métrica | Fórmula |
|---|---|
| Tasa de churn de logos | Clientes perdidos en el periodo / clientes al inicio |
| Retención bruta de ingresos | (MRR inicial - contracción - perdido) / MRR inicial (no puede superar 100%) |
| Retención neta de ingresos | (MRR inicial + expansión - contracción - perdido) / MRR inicial (por encima de 100% significa que los clientes existentes crecen) |
| Vida del cliente (simple) | 1 / tasa de churn por periodo |

Mide sobre una cohorte fija de clientes que existían al inicio, para que los clientes nuevos no la contaminen.

## Economía unitaria

| Métrica | Fórmula |
|---|---|
| Ingreso promedio por cuenta (ARPA) | MRR / clientes activos |
| Margen bruto | (Ingresos - costo de entregar el servicio) / ingresos |
| Costo de adquisición de clientes (CAC) | Gasto de ventas y marketing del periodo (cargado, incluidos salarios) / clientes nuevos del periodo |
| Valor de vida del cliente (LTV), simple | ARPA x margen bruto / tasa de churn por periodo |
| Razón LTV a CAC | LTV / CAC; alrededor de 3 o más es una meta común, tómala como una heurística |
| Recuperación del CAC (meses) | CAC / (ARPA x margen bruto) |

El LTV con una tasa de churn muy baja se dispara; limita el horizonte (por ejemplo 3-5 años) y muestra la sensibilidad.

## Eficiencia

| Métrica | Fórmula |
|---|---|
| Burn multiple | Efectivo neto quemado / ARR neto nuevo |
| Magic number | Cambio en los ingresos trimestrales x 4 / gasto de ventas y marketing del trimestre anterior |
| Quick ratio | (MRR nuevo + de expansión) / (contracción + perdido); por encima de 4 suele leerse como crecimiento saludable |
| Regla del 40 | % de crecimiento de ingresos + % de margen de utilidad |
| Eficiencia de ventas | ARR neto nuevo / gasto de ventas y marketing |

## Razones ligadas al producto

Tasa de activación, conversión de prueba a pago, asientos activados / asientos comprados, adopción de funcionalidades entre cuentas de pago, costo de soporte por cuenta.

## Guía de lectura

- Segmenta antes de promediar: por plan, tamaño, canal y cohorte. Los promedios ocultan los segmentos buenos y malos.
- Vigila el rezago: el churn se muestra meses después de la causa; da seguimiento a indicadores adelantados (caída de uso, tickets sin resolver).
- Usa un calendario consistente y trata los planes anuales normalizándolos a mensual.
- Nunca presentes una razón sin su numerador, denominador y periodo.
- Los umbrales citados aquí son heurísticas; fija los tuyos a partir de tu propio historial y contexto.

## Resultado

Una tabla de métricas con valor, periodo anterior, cambio, enlace a la definición (`references/metric-definitions.md`) y una nota sobre la calidad de los datos.

## Cómo saber que funcionó

- Cada cifra lista numerador, denominador, periodo y fuente.
- La retención se mide sobre una cohorte inicial, y el LTV muestra su horizonte y su sensibilidad.
- Los resultados están segmentados y las heurísticas se etiquetan como tales.
