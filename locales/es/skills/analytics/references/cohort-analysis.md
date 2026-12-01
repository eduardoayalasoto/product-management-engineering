# Análisis de cohortes

Analiza la retención, el engagement y la adopción de funcionalidades por cohorte para encontrar tendencias de comportamiento y luego complementa los hallazgos con seguimientos cualitativos.

Úsalo cuando: estudies la retención por grupo de registro, la adopción de funcionalidades en el tiempo, patrones de churn o el efecto de un cambio en cohortes posteriores. El diagnóstico de la baja retención continúa en `references/retention-diagnostics.md`.

## Paso 1: Define el análisis

| Elección | Opciones |
|---|---|
| Cohorte | Semana o mes de registro, canal de adquisición, nivel de plan, primera funcionalidad usada, fecha de lanzamiento |
| Evento de retención | Una acción significativa (tarea principal, compra), no solo "inició sesión" |
| Granularidad | Diaria, semanal, mensual |
| Rango | Suficientes periodos para ver patrones; al menos tres o cuatro cohortes |

Con datos: acepta CSV, hoja de cálculo, JSON o resultados de una consulta con un id de usuario, fecha de cohorte, fecha de actividad y tipo de evento. Sin datos: diseña el marco y escribe la consulta (`references/sql-queries.md`) más una plantilla de hoja de cálculo.

## Paso 2: Valida los datos

Revisa la estructura y los valores faltantes; resume los tamaños de cohorte, los rangos de fechas y las métricas disponibles; señala duplicados, usuarios con actividad anterior al registro y los últimos periodos incompletos (no compares un periodo sin terminar con los terminados).

## Paso 3: Calcula

- Tasa de retención por cohorte por periodo = usuarios activos en el periodo / tamaño de la cohorte.
- Cambio periodo contra periodo y puntos de abandono.
- Tasa de adopción de funcionalidades por cohorte; tiempo al primer uso.
- Forma de la curva de retención: una caída temprana pronunciada seguida de una zona plana es saludable; un descenso continuo señala una brecha de valor.
- Compara cada cohorte con las líneas base.

Resultado: un mapa de calor de retención (cohortes por periodos), gráficas de líneas de las curvas, comparación de adopción. Guarda cualquier script usado para poder ejecutarlo de nuevo con datos nuevos.

## Paso 4: Encuentra patrones

Busca churn temprano en cohortes específicas, cambios en etapas tardías, agrupaciones de adopción, efectos estacionales. Destaca las sorpresas y las desviaciones.

## Paso 5: Da seguimiento

Cualitativo: entrevistas con usuarios que se fueron; encuestas a cohortes comprometidas; grabaciones de sesiones de flujos clave; comparación de ganados y perdidos entre grupos de alta y baja retención. Cuantitativo: más cortes por segmento, experimentos.

## Plantilla de reporte

```
## Análisis de cohortes: [descripción]   Cohorte: [..]   Evento de retención: [..]   Granularidad: [..]
Tabla de retención: Cohorte | Tamaño | P1 | P2 | P3 | ... 
Hallazgos clave: 1. [hallazgo, datos que lo respaldan] 2. ...
Comparación: mejor cohorte y por qué; peor y por qué; tendencia (mejora, empeora, estable)
Referencias: periodo | tu tasa | referencia | brecha (solo con una referencia citada)
Recomendaciones: [qué investigar o cambiar]
Consultas de seguimiento: [..]
```

## Precauciones

- Las primeras cohortes pueden diferir porque los primeros usuarios son atípicos.
- Los efectos estacionales pueden parecer tendencias; verifica si las diferencias siguen el calendario.
- Las cohortes pequeñas producen tasas ruidosas; muestra los tamaños.
- No inventes referencias de la industria; cita una u omítela.

## Cómo saber que funcionó

- El reporte declara la cohorte, el evento de retención y la granularidad, y muestra los tamaños de cohorte.
- Los periodos incompletos se excluyen o se marcan.
- Al menos un hallazgo se complementa con un seguimiento cualitativo o experimental.
