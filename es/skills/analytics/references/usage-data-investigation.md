# Investigación de datos de uso

Un método paso a paso para responder "¿por qué se movió esta métrica?" sin saltar a una historia. El objetivo es una lista corta de causas verificadas y la siguiente acción.

Úsalo cuando: una métrica del dashboard cayó o se disparó, un interesado pregunta qué pasó o se activó una alerta.

## Paso 1: Replantea la pregunta con exactitud

¿Qué métrica, qué definición (`references/metric-definitions.md`), qué periodo, frente a qué comparación (periodo anterior, mismo periodo del año pasado, pronóstico) y qué tan grande es el cambio en relación con la variación normal? Revisa primero el historial: un movimiento dentro del rango habitual no es un evento.

## Paso 2: Revisa los datos

| Verificación | Por qué |
|---|---|
| ¿Está completo el último periodo? | Los días parciales o las cargas rezagadas parecen caídas |
| Cambios en el pipeline o en el rastreo, caídas, despliegues | Las fallas de instrumentación imitan cambios de comportamiento |
| Cambios de definición o de filtros | Una regla cambiada mueve el número sin cambiar el comportamiento |
| Duplicados, cuentas de prueba, bots | Inflan o distorsionan los conteos |
| Zona horaria y calendario (días festivos, fines de semana, duración del mes) | Falsas alarmas comunes |

Si los datos están mal, corrígelos y detente aquí.

## Paso 3: Descompón

Divide la métrica en sus partes y observa cuál se movió.

- Aritmética: una tasa = numerador / denominador; revisa cuál cambió. Un total = usuarios x frecuencia x valor por uso; revisa cada uno.
- Embudo: ¿qué paso cambió?
- Dimensiones: segmenta por canal, plataforma, región, plan, cohorte, nuevo frente a recurrente, versión. Encuentra el segmento con la mayor contribución al cambio (cambio en el tamaño del segmento x tasa, más cambio en la tasa x tamaño).
- Mezcla frente a tasa: ¿cambió la mezcla de segmentos o cambió la tasa dentro de los segmentos? Los cambios de mezcla son comunes después de campañas.

## Paso 4: Alinea la línea de tiempo

Coloca los eventos en el mismo eje de tiempo: versiones, experimentos, campañas, cambios de precio, incidentes, movimientos de competidores, estacionalidad, caídas. Busca la fecha más temprana en que comenzó el movimiento y qué cambió justo antes.

## Paso 5: Prueba las explicaciones

| Causa candidata | Predicción si es cierta | Verificación | Resultado |
|---|---|---|---|
| La versión X rompió el flujo Y | Caída solo en la versión afectada; tasa de errores al alza | Segmentar por versión; registros de errores | |
| Una campaña trajo usuarios de baja intención | Cambio de mezcla; tasa menor en el canal nuevo | División por canal | |

Prefiere explicaciones que predigan algo que puedas verificar. Marca cada causa como confirmada, descartada o sin comprobar; no presentes una sin comprobar como un hecho.

## Paso 6: Dimensiona y decide

Estima el impacto en la métrica y en términos de negocio (un rango, etiquetado como estimación). Recomienda: monitorear, corregir, revertir, ejecutar una prueba o aceptarlo como normal. Nombra un responsable y una fecha.

## Paso 7: Evita que se repita

Agrega una alerta o una vista de descomposición al dashboard (`references/metrics-dashboard.md`) y registra el hallazgo en la bitácora de decisiones o de lecciones (`/pm:records`).

## Plantilla de reporte

```
Pregunta | Definición de la métrica | Movimiento y rango normal
Revisiones de datos | problemas encontrados y corregidos
Descomposición | qué partes se movieron | contribuciones por segmento
Línea de tiempo | eventos cercanos al inicio
Causas | confirmadas / descartadas / sin comprobar, con evidencia
Estimación de impacto (rango) | Recomendación, responsable, fecha
Prevención | alerta o vista agregada
```

## Privacidad

Trabaja con agregados; evita extraer datos personales a nivel de usuario salvo que sea necesario, y mantenlos fuera de las notas compartidas.

## Cómo saber que funcionó

- Se verificó la validez de los datos antes de proponer cualquier causa.
- Las causas están etiquetadas como confirmadas, descartadas o sin comprobar, con evidencia.
- El reporte termina en una recomendación con responsable, fecha y un paso de prevención.
