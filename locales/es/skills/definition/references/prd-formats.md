# Formatos de documentos de requisitos y ciclo de revisión

Propósito: elegir el tamaño correcto de documento de requisitos para el trabajo (completo, una página, resumen, épica) y correr la revisión para que cada función revise lo que le corresponde.
Úsalo cuando: el documento ligero de ocho secciones de `references/create-prd.md` es demasiado pequeño para una construcción entre equipos o demasiado grande para un cambio pequeño, o necesitas una lista de revisión lista para usar. Empieza todo formato con el problema, nunca con la solución.

## Elige el formato

| Formato | Úsalo para | Plazo típico | Extensión |
|---|---|---|---|
| Documento completo | Trabajo complejo entre equipos con partes técnicas y de salida al mercado | 6-8 semanas de trabajo | Varias páginas |
| Una página | Un cambio simple a cargo de un solo equipo | 2-4 semanas | Una página |
| Resumen de funcionalidad | Exploración, antes de comprometerse | Alrededor de 1 semana | Media página |
| Épica | Entrega en iteraciones cortas | Continuo | Una tabla más criterios |

## Documento completo (secciones)

1. **Resumen ejecutivo:** problema (2-3 oraciones), solución propuesta (2-3), impacto de negocio (3 viñetas), cronograma en hitos, recursos, 3-5 medidas de éxito.
2. **Definición del problema:** quién, qué, cuándo, dónde, por qué (causa raíz), costo de no resolverlo; tamaño del mercado, crecimiento y alternativas competidoras; por qué ahora; potencial de ingresos, ahorros, valor estratégico, riesgo de no hacer nada.
3. **Visión general de la solución:** descripción, capacidades clave, flujo de punta a punta, diferenciación; **dentro del alcance** con una prioridad por elemento; **fuera del alcance** como una lista explícita más ideas futuras y dependencias de otros equipos; **primera versión**: funcionalidades centrales, qué significa «funcionando», fecha de entrega, qué debe enseñar.
4. **Historias y requisitos:** historias con criterios de aceptación (`references/user-stories.md`); una tabla de requisitos funcionales (id, requisito, prioridad P0/P1/P2, notas); requisitos no funcionales de velocidad, crecimiento, seguridad, confiabilidad, usabilidad y accesibilidad, y regulación.
5. **Diseño y experiencia:** principios, pantallas y flujos clave, estructura de la información.
6. **Esquema técnico (déjalo en un apéndice si es largo):** arquitectura y puntos de integración, interfaces (endpoints, formatos, autenticación, límites), modelo de datos y migración, seguridad y manejo de datos personales.
7. **Lanzamiento:** lanzamiento suave y lanzamiento completo, soporte y documentación, enfoque de precios, tabla de éxito (métrica, meta, cómo se mide).
8. **Riesgos:** probabilidad, impacto, mitigación; las entradas típicas son deuda técnica, adopción, crecimiento del alcance.
9. **Cronograma:** hito, fecha, entregables, criterio de éxito.
10. **Equipo y presupuesto:** roles (no nombres), tamaño del equipo, líneas de costo.
11. **Apéndice:** datos de investigación, análisis de competidores, diagramas, notas legales y de cumplimiento.

Mantén también un **encabezado del documento** (rol del autor, estado borrador/en revisión/aprobado, fechas de creación y actualización, revisores, versión objetivo de lanzamiento), una **bitácora de decisiones** (decisión, fecha, rol que decidió, razón) y un **historial de cambios** (versión, fecha, cambio).

## Una página

Problema y quién lo tiene; solución en 2-3 oraciones; por qué ahora (hasta tres razones); tabla de éxito (métrica, actual, meta); alcance dentro y fuera; el flujo del usuario como una cadena de una línea; riesgos con una mitigación cada uno; cronograma por fase; recursos; preguntas abiertas.

## Resumen de funcionalidad

Contexto (por qué lo consideramos); una hipótesis con la forma «Creemos que [cambio] para [usuarios] logrará [resultado]; sabremos que tenemos razón cuando [la métrica se mueva]; sabremos que estamos equivocados cuando [refutador]»; el enfoque en pocas líneas; tamaño (XS a XL) y confianza; siguientes pasos (investigación, exploración de diseño, spike técnico, revisión con las partes interesadas).

## Épica

Id, tema, periodo, estado (discovery, en curso, completa); planteamiento del problema; metas; métricas de éxito; historias (id, título, prioridad, tamaño, estado); dependencias; criterios de término (todas las historias de máxima prioridad terminadas, metas de desempeño cumplidas, revisión de seguridad aprobada, documentación actualizada).

## Ciclo de revisión

| Función revisora | Revisa |
|---|---|
| Ingeniería | Factibilidad, esfuerzo, dependencias, costo operativo |
| Diseño | Huecos de experiencia, accesibilidad, consistencia |
| Equipos comerciales | Ajuste al mercado, precios, mensajes |
| Soporte y operaciones | Impacto en tickets, capacitación, runbooks |
| Legal y privacidad | Manejo de datos y promesas (`/pm:legal-privacy`) |

Después: registra las concesiones y los cambios de alcance como decisiones (`/pm:records`); consigue la aprobación de quien corresponde; incorpora el trabajo a la planeación (`/pm:cadence`); anúncialo al equipo en general.

## Después del lanzamiento

Compara las medidas reales con las metas; corre sesiones de retroalimentación; anota qué funcionó y qué no; actualiza la precisión de las estimaciones; comparte los aprendizajes (`/pm:measure-operate`).

## Reglas de redacción

Empieza con el problema; pon al frente las medidas de éxito; enumera de forma explícita lo que queda fuera del alcance; usa diagramas para los flujos; deja el detalle técnico en el apéndice; versiona cada cambio.

## Cómo saber que funcionó

- El formato elegido corresponde al tamaño del trabajo y ninguna sección es relleno.
- Los elementos fuera de alcance y la tabla de éxito están presentes en todos los formatos.
- Cada función revisora aprobó sus propias revisiones, y las concesiones están en la bitácora de decisiones.
