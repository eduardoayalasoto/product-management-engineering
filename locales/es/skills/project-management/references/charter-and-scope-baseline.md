# Acta de constitución del proyecto y línea base del alcance

Propósito: los campos de un acta de constitución, cómo congelar el alcance en una línea base y el ciclo de control de cambios que la protege.
Úsalo cuando: autorices un proyecto, redactes o revises un acta, definas qué entra y qué no en el alcance o atiendas una solicitud de cambio.

## Acta de constitución: doce secciones

Un acta es breve, está firmada y es la referencia para toda discusión posterior sobre el alcance.

| # | Sección | Campos por llenar |
|---|---|---|
| 1 | Identidad y resumen | Nombre, identificador, autor, fecha, versión; una frase sobre qué se entrega y su valor principal |
| 2 | Alineación estratégica | El objetivo o meta de negocio al que sirve; prioridad con justificación; encaje en el portafolio |
| 3 | Propósito y caso de negocio | Planteamiento del problema; impacto financiero (retorno, ahorros, ingresos); beneficio estratégico; el costo de no actuar (`references/business-case-and-roi.md`) |
| 4 | Alcance | Dentro del alcance, cada elemento con un criterio de aceptación; fuera del alcance, explícito (evita la deriva); elementos diferidos y fases posteriores; tabla de entregables clave (entregable, descripción, criterio de aceptación, fecha de entrega) |
| 5 | Criterios de éxito | De tres a cinco criterios principales con valores meta; tabla de KPI (indicador, línea base, meta, método de medición, frecuencia de revisión); puertas de calidad por hito |
| 6 | Organización | Comité directivo (patrocinador, dueño de negocio, dueño técnico) con responsabilidades; equipo central con roles; interesados ampliados con interés e influencia; un RACI para las decisiones clave (`references/raci-and-contact-matrix.md`) |
| 7 | Cronograma | Fases con inicio, fin, entregables, dependencias; hitos de la ruta crítica; dependencias externas (qué, dueño, fecha en que se necesita); restricciones de recursos y su mitigación |
| 8 | Presupuesto y recursos | Presupuesto por categoría (personas, licencias, infraestructura, servicios externos) con montos planeados, de contingencia y autorizados; tabla de recursos (rol, porcentaje de tiempo, duración, habilidades, confirmado o no); fuente de financiamiento, quién puede gastar, ritmo de reporte, control de cambios del presupuesto |
| 9 | Riesgos | Evaluación por categoría (técnico, de recursos, de cronograma, de negocio) con probabilidad, impacto y puntaje; los cinco mayores riesgos con su mitigación; cómo se encuentran, califican, atienden y monitorean los riesgos (`/pm:risks`) |
| 10 | Comunicación y gobierno | Audiencia, necesidad de información, formato, frecuencia, dueño; tipos de decisión y derechos; ruta de escalamiento; bitácora de decisiones; proceso de control de cambios |
| 11 | Calidad | Estándares técnicos, de negocio y de proceso; plan de aseguramiento (revisión, estrategia de pruebas, puertas, manejo de defectos) |
| 12 | Supuestos y restricciones | Supuestos sobre personas, tecnología, dependencias y entorno (regístralos: `/pm:capacity-changes`); restricciones de tiempo, presupuesto, recursos, tecnología, regulación |

Bloque de aprobación: firman el patrocinador, el dueño de negocio, el gerente del proyecto y el dueño técnico. Firmar significa que aceptan el alcance, los criterios de éxito, los recursos y el presupuesto, los compromisos de cronograma, la aceptación de riesgos y las reglas de gobierno. Después de la aprobación: distribuye, realiza el arranque, inicia la planeación detallada, configura el seguimiento y los reportes.

Verificaciones de calidad del acta: el problema se plantea sin nombrar la solución; cada elemento dentro del alcance tiene un criterio de aceptación; lo que queda fuera del alcance tiene al menos tantas líneas como solicitudes que el equipo pueda imaginar; cada criterio de éxito es medible.

## Línea base del alcance

La línea base del alcance son tres artefactos congelados juntos:

1. **Enunciado del alcance:** entregables, criterios de aceptación, exclusiones, restricciones, supuestos.
2. **Estructura de desglose del trabajo (WBS):** el árbol orientado a entregables hasta los paquetes de trabajo (`references/schedule-and-critical-path.md`).
3. **Diccionario de la WBS:** para cada paquete de trabajo: descripción, criterio de aceptación, dueño, estimación, dependencias, habilidades requeridas.

Reglas: la regla del 100 por ciento (los hijos de un nodo suman exactamente el padre, ni más ni menos); un dueño por paquete de trabajo; pon en línea base solo lo acordado con el rol responsable final.

## Priorizar el alcance

Etiqueta los requisitos con un esquema debe / debería / podría / no (must / should / could / won't) y vigila la mezcla: si los «debe» superan cerca de 60 por ciento del esfuerzo, el alcance es demasiado grande; si los «debería» superan cerca de 30 por ciento, hay riesgo de crecimiento descontrolado; si los «podría» superan cerca de 20 por ciento, las prioridades no están claras (`references/prioritization-models.md`).

## Control de cambios

1. **Solicitud:** quién la pide, qué cambia, por qué y qué pasa si se rechaza.
2. **Evaluación de impacto:** efecto en alcance, cronograma, costo, calidad, riesgo y dependencias; el gerente del proyecto la redacta, los especialistas la revisan.
3. **Decisión por autoridad:** el gerente del proyecto decide dentro de la tolerancia (sugerencia: movimientos pequeños de alcance, hasta 2 semanas, hasta 10 por ciento del presupuesto, según indique el acta); más allá decide el patrocinador; los cambios estratégicos van al comité directivo.
4. **Implementar y comunicar:** actualiza la versión de la línea base, el plan, el registro de riesgos y la bitácora de decisiones; avisa a todos los afectados en un plazo de 24 horas.
5. **Registrar:** toda solicitud, aprobada o no, queda en la bitácora de cambios con su decisión y fecha (`/pm:capacity-changes`).

Nunca absorbas un cambio en silencio: el cambio sin registrar es la principal causa de una variación sin explicación.

## Cómo saber que funcionó

- El acta tiene las doce secciones, un bloque de aprobación firmado y al menos una línea de fuera del alcance por cada entregable importante.
- Cada entregable tiene un criterio de aceptación, una fecha de entrega y un dueño.
- Todo cambio desde la línea base aparece en la bitácora de cambios con una evaluación de impacto y una decisión de la autoridad correcta.
