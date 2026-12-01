# Modelo de presupuesto

Propósito: armar un presupuesto aprobado que luego pueda seguirse renglón por renglón. El resultado es la primera versión del registro.

Úsalo cuando: se esté redactando un acta de constitución, empiece una fase o una solicitud de fondos necesite una estructura.

## Pasos

1. **Fija el marco.** Moneda, periodo, techo total y quién aprueba.
2. **Lista las categorías.** Elige las que apliquen; no agregues categorías vacías.

| Categoría | Contenido típico |
|---|---|
| Personas | Esfuerzo interno a una tarifa declarada, contratistas |
| Servicios | Especialistas externos, revisiones, auditorías |
| Software e infraestructura | Licencias, alojamiento, entornos, cargos por uso |
| Hardware y equipo | Dispositivos, equipo de pruebas |
| Capacitación y habilitación | Cursos, material de incorporación |
| Legal y cumplimiento | Revisiones, certificaciones |
| Mercadotecnia y lanzamiento | Comunicación, eventos, materiales |
| Otros | Viajes, varios; mantenlo pequeño |

3. **Divide por fase.** Usa las fases del plan (por ejemplo planeación, construcción, pruebas, lanzamiento, operación). Cada partida pertenece a una sola fase para poder comparar el gasto con el avance.
4. **Estima cada partida.** Escribe la base (cantidad x tarifa, cotización, proyecto anterior). Una partida sin base es una suposición; márcala.
5. **Agrega contingencia.** Una línea aparte, no repartida dentro de las partidas. Puntos de partida: 5-10% cuando el trabajo es bien conocido, 15-20% cuando es nuevo, más cuando quedan dependencias desconocidas. Declara la regla para liberarla.
6. **Separa lo único de lo recurrente.** Los costos recurrentes continúan después del cierre y pertenecen al presupuesto de operación (`/pm:measure-operate`).
7. **Aprueba.** El aprobador y la fecha van en la bitácora de revisiones del registro. Después de la aprobación, la columna Planeado cambia solo mediante control de cambios.

## Reglas para los cambios

| Cambio | Quién aprueba | Registro |
|---|---|---|
| Mover un monto entre partidas dentro de una categoría | Líder del proyecto | Bitácora de revisiones |
| Mover entre categorías o fases | Aprobador del presupuesto | Bitácora de revisiones y decisión |
| Usar la contingencia | Aprobador del presupuesto | Decisión |
| Aumentar el total | Patrocinador | Decisión y acta de constitución actualizada |

## Cómo saber que funcionó

- Cada partida tiene una categoría, una fase, una base de la estimación y un dueño.
- La contingencia es una línea propia con una regla de liberación por escrito.
- El aprobador y la fecha están en el registro.
- Los costos recurrentes posteriores al cierre están listados por separado.
