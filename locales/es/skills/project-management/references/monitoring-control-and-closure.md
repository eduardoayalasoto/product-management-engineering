# Monitoreo, control y cierre

Propósito: cómo mantener un proyecto en su línea base una vez congelado el plan (variación, tolerancia, acción correctiva, problemas y decisiones) y cómo cerrarlo bien.
Úsalo cuando: lleves el ciclo semanal de control, decidas qué hacer ante una variación o cierres un proyecto o una fase.

## Ciclo de control (semanal, el mismo día cada semana)

1. **Mide** contra las líneas base: cronograma (retraso de hitos, holgura de la ruta crítica, consumo del margen), costo (gastado, comprometido, pronóstico para terminar), alcance (entregables aceptados, cambios registrados), calidad (defectos, resultados de aceptación), riesgo (salud del registro), personas (utilización, bloqueos).
2. **Compara** con la tolerancia. Tolerancias sugeridas, por fijar en el acta: cronograma 5 por ciento verde, 5 a 15 ámbar, más de 15 rojo; costo 5 por ciento por encima verde, 5 a 15 ámbar, más de 15 rojo.
3. **Diagnostica** la causa de cada variación antes de elegir una respuesta (primero la causa, luego el efecto).
4. **Decide** una de estas: corregir (devolver el trabajo al plan), replanear (cambiar el pronóstico y, de ser necesario, la línea base mediante control de cambios), escalar (la decisión corresponde a un nivel superior), aceptar (registrado, con la persona que aceptó).
5. **Registra y avisa:** anota la decisión, actualiza el pronóstico, envía el reporte (`references/status-and-executive-reporting.md`).

Ritmo que funciona: revisión semanal del proyecto, insumo quincenal al comité directivo, revisión mensual del portafolio (`references/health-review.md`), revisión estratégica trimestral.

## Medidas de variación y pronóstico

- Variación de costo = valor ganado - costo real; variación de cronograma = valor ganado - valor planeado (valor en unidades de presupuesto, ganado por trabajo aceptado).
- Índice de desempeño de costo CPI = valor ganado / costo real; índice de desempeño de cronograma SPI = valor ganado / valor planeado. Por debajo de 1.0 hay retraso o sobrecosto.
- Estimado al término, según la tendencia: EAC = presupuesto al término / CPI. Estimado para terminar = EAC - costo real.
- Trátalas como señales, no como verdad: contrástalas con el conteo de entregables aceptados.

## Bitácoras de las que depende el ciclo de control

| Bitácora | Contenido mínimo | Rol dueño |
|---|---|---|
| Registro de riesgos | Consulta `/pm:risks`; se revisa con la cadencia según el nivel | Gerente del proyecto (cada fila tiene su propio dueño) |
| Bitácora de problemas | ID, descripción, causa, impacto, dueño, severidad, fecha límite, estado | Gerente del proyecto |
| Bitácora de supuestos | Supuesto, dueño de la validación, fecha | `/pm:capacity-changes` |
| Bitácora de dependencias | Proveedor, necesidad, fecha, confirmación | `/pm:dependencies` |
| Bitácora de cambios | Solicitud, impacto, decisión, autoridad, fecha | Gerente del proyecto |
| Bitácora de decisiones | Decisión, opciones, quién decidió, fecha, justificación | `/pm:records` |

RAID significa riesgos, supuestos, problemas y dependencias (risks, assumptions, issues, dependencies). Mantenlos en una sola vista para que un riesgo que se vuelve problema se mueva, no se vuelva a capturar.

## Manejo de problemas

La severidad guía quién resuelve y con qué rapidez: crítico (el gerente del proyecto es dueño, el líder técnico resuelve, el patrocinador está informado, el mismo día), alto (el líder técnico es dueño, 24 a 48 horas), medio (líder de equipo, dentro de la semana), bajo (integrante del equipo). Un problema abierto por más de 30 días recibe una decisión: corregir, diferir o cerrar con motivo. Escala por la ruta de `references/raci-and-contact-matrix.md`.

## Cierre

1. **Verifica la entrega:** cada entregable aceptado contra su criterio, por escrito; los no aceptados listados con una decisión.
2. **Traspaso:** instrucciones de operación, propiedad, contactos de soporte, pendientes, accesos y credenciales transferidos (`/pm:records`, `/pm:measure-operate`).
3. **Pendientes:** todo riesgo, problema, dependencia y cambio abierto se cierra o recibe un dueño nombrado en el equipo receptor.
4. **Cierre financiero:** costo final contra la línea base, contingencia no gastada devuelta, compromisos liberados.
5. **Plan de beneficios:** quién mide los beneficios del caso de negocio, cómo y cuándo (`references/business-case-and-roi.md`).
6. **Lecciones aprendidas:** una sesión con el equipo y los interesados clave; registra qué repetir, detener y cambiar; actualiza el historial de exactitud de estimaciones y de probabilidad de riesgos para que el siguiente proyecto arranque mejor (`/pm:cadence`).
7. **Archivo y liberación:** guarda las líneas base, las bitácoras y los reportes finales; libera a las personas y las herramientas; agradece al equipo.

Cierre anticipado (decisión de detener): los mismos pasos, más un motivo por escrito y qué es rescatable.

## Cómo saber que funcionó

- Cada revisión semanal termina con una decisión registrada por cada variación más allá de la tolerancia, con su causa.
- Los pronósticos y las líneas base están lado a lado y la línea base se cambió solo mediante la bitácora de cambios.
- Un proyecto cerrado tiene una aceptación firmada, un dueño nombrado para cada pendiente, un registro de lecciones aprendidas y un dueño de la medición de beneficios.
