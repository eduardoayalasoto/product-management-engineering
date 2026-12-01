# Caso de negocio, retorno y cálculos de costo

Propósito: los cálculos detrás de un caso de negocio y de una revisión de beneficios: retorno de la inversión, valor presente neto, recuperación, valor ajustado por riesgo, variación y pronóstico de costo, y qué mostrar a un patrocinador.
Úsalo cuando: un proyecto necesite aprobación, haya que comparar una inversión con otra o se verifiquen los beneficios después de la entrega.

Todos los montos van en una sola moneda y una sola base de precios; indica la tasa de descuento y el horizonte junto a cada resultado.

## Contenido del caso de negocio

1. Problema u oportunidad y el costo de no actuar.
2. Opciones consideradas, incluida «no hacer nada», con la razón por la que cada una se conservó o se descartó.
3. Costos por categoría (personas, licencias, infraestructura, servicios externos, capacitación, costo de operación después de la entrega) con contingencia (`references/risk-quantification.md`).
4. Beneficios, cuantificados donde sea posible (ingresos, ahorros, pérdida evitada, tiempo ahorrado) y descritos donde no (satisfacción, capacidad); cada uno con un dueño que lo medirá y una fecha de medición.
5. Métricas de retorno (abajo), riesgos y supuestos, recomendación, decisión necesaria y para cuándo.

Separa los beneficios en efectivo de los intangibles en los totales; repórtalos en renglones distintos.

## Fórmulas

- Retorno de la inversión: ROI = (beneficio total - costo total) / costo total x 100.
- Valor presente neto: NPV = suma sobre los periodos t de (beneficio_t - costo_t) / (1 + r)^t, donde r es la tasa de descuento y t cuenta periodos desde cero.
- Periodo de recuperación: el tiempo hasta que el beneficio neto acumulado se vuelve positivo (interpola entre periodos).
- Tasa interna de retorno: la tasa r que hace el NPV igual a cero (encuéntrala por iteración).
- Razón beneficio-costo = valor presente de los beneficios / valor presente de los costos; por encima de 1 se recupera.
- Presupuesto ajustado por riesgo = presupuesto base x (1 + prima de riesgo), prima = puntaje de riesgo del portafolio x factor de tolerancia.
- NPV ajustado por riesgo = NPV x (1 - puntaje de riesgo x tasa de penalización); penalización por punto de puntaje 0.8 por ciento conservador, 0.5 moderado, 0.2 agresivo.
- Valor esperado de un evento de riesgo: probabilidad x impacto; la suma es la contingencia que se debe llevar.

Ejemplo resuelto (unidades monetarias): costo 100 en el tiempo cero, beneficios de 40 en cada uno de los años 1 a 3, tasa de descuento de 10 por ciento. NPV = -100 + 40/1.1 + 40/1.21 + 40/1.331 = -0.5; ROI = (120 - 100)/100 = 20 por ciento sin descontar. El proyecto está en punto de equilibrio una vez descontado: dilo y revisa si los beneficios continúan después del año 3.

## Seguimiento del costo durante el proyecto

- Presupuesto al término (BAC), valor planeado (PV), valor ganado (EV, valor presupuestado del trabajo aceptado), costo real (AC).
- Variación de costo = EV - AC; variación de cronograma = EV - PV; CPI = EV / AC; SPI = EV / PV.
- Estimado al término = BAC / CPI (si continúa la eficiencia actual); estimado para terminar = EAC - AC; variación al término = BAC - EAC.
- Tolerancia de costo para calificar la salud: 5 por ciento por encima, verde; de 5 a 15, ámbar; más de 15, rojo (`references/health-review.md`).
- Los pronósticos se actualizan en cada revisión; la línea base cambia solo mediante control de cambios (`references/charter-and-scope-baseline.md`).

## Revisión de beneficios después del cierre

1. En la fecha que prometió el caso, mide cada beneficio con su dueño y su método.
2. Compara con el caso: logrado, parcialmente, no logrado; da la causa antes que el efecto.
3. Lleva el resultado a la siguiente estimación: si los beneficios se sobrestiman de forma rutinaria, descuéntalos con la tasa de realización que observaste.
4. Reporta la proporción de proyectos que cumplen sus proyecciones dentro de 12 meses (`references/portfolio-kpis.md`).

## Presentar a un patrocinador

Una página: la decisión que se pide, las opciones con costo, beneficio y riesgo, la recomendación y por qué, y qué pasa si no se decide antes de la fecha. Pon los supuestos con mayor efecto sobre el resultado junto al número y muestra un caso bajo y uno alto en lugar de una sola cifra. Formato del reporte: `references/status-and-executive-reporting.md`; reglas de voz con interesados: `/pm:stakeholders`. Estructura del presupuesto: `/pm:budget`.

## Cómo saber que funcionó

- Cada resultado indica la tasa de descuento, el horizonte y la base monetaria, y hay una opción de no hacer nada.
- Cada beneficio tiene un dueño, una medida y una fecha de revisión.
- La variación de costo y el pronóstico al término aparecen en cada revisión, calculados a partir del trabajo aceptado.
