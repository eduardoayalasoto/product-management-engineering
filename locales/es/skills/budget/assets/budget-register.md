# Registro de presupuesto

Moneda: <indícala, por ejemplo EUR>. Los montos son números simples. Fecha del registro: <AAAA-MM-DD>. Presupuesto total aprobado: <número>. Reserva de contingencia: <número>.

Valores de estado: Planeada, Comprometida, Gastada, Cancelada. Variación = Planeado - Pronóstico (negativa significa que se excede el presupuesto).

| ID | Partida | Categoría | Fase | Planeado | Comprometido | Gastado | Pronóstico | Variación | Dueño | Estado | Notas |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B-001 | Ejemplo: revisión de diseño externa | Servicios | Construcción | 4000 | 4000 | 1500 | 4200 | -200 | Líder del proyecto | Comprometida | El alcance creció una sesión; aprobado en D-007 |

## Resumen por fase y total

| Fase | Planeado | Comprometido | Gastado | Pronóstico | Variación | Restante (Planeado - Gastado) |
|---|---|---|---|---|---|---|
| Planeación | | | | | | |
| Construcción | 4000 | 4000 | 1500 | 4200 | -200 | 2500 |
| Lanzamiento | | | | | | |
| Total | 4000 | 4000 | 1500 | 4200 | -200 | 2500 |

## Bitácora de revisiones

| Fecha | Cambio | Motivo | Aprobado por |
|---|---|---|---|
