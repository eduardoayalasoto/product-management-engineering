# Flujo: sprint (plan, retrospectiva, notas de versión)

Propósito: cubrir el ciclo de vida del sprint en tres modos: planeación basada en capacidad, una retrospectiva estructurada y notas de versión para los usuarios. Los modos se encadenan: plan, ocurre el sprint, retro, notas de versión.
Úsalo cuando: un sprint o iteración está por empezar, acaba de terminar, o se entregó algo que los usuarios deben conocer.

## Modo A: plan

1. **Reúne el contexto:** duración (una o dos semanas), composición y disponibilidad del equipo (ingeniería, diseño, QA), meta o enfoque del sprint, elementos candidatos del backlog, pendientes del sprint anterior, interrupciones conocidas (feriados, guardias, reuniones). (`/pm:cadence`, `/pm:capacity-changes`)
2. **Estima la capacidad:** horas o puntos disponibles después de reuniones, guardias y ausencias; aplica un ajuste de velocidad según el historial si se proporciona, y si no, supón alrededor de 70% de la capacidad teórica; muestra un desglose por persona. Protege un colchón de 20% para trabajo no planeado; los equipos que planean al 100% siempre fallan.
3. **Selecciona y ordena:** recomienda las historias que caben; señala las cadenas de dependencia (A antes que B); señala los riesgos (historias poco especificadas, dependencias externas, falta de insumo de diseño); equilibra las victorias rápidas con los elementos más grandes; asegúrate de que cada historia tenga criterios de aceptación (`/pm:definition`). Da seguimiento a las dependencias externas en `/pm:dependencies`.
4. **Salida:** nombre y fechas del sprint, meta del sprint en una oración, equipo y disponibilidad; tabla de capacidad (integrante, días disponibles, puntos u horas, notas), capacidad total y compromiso recomendado con colchón; tabla de historias seleccionadas (historia, puntos, dueño, dependencias, riesgo); riesgos del sprint, cada uno con una mitigación (`/pm:risks`); definición de terminado (código revisado, pruebas aprobadas, desplegado en preproducción, QA aprobó, documentación actualizada donde aplique).

## Modo B: retrospectiva

1. **Reúne la retroalimentación:** retroalimentación del equipo (encuesta, chat, documento compartido), métricas del sprint (velocidad, errores, incidentes), las observaciones del usuario. Pregunta el formato: **iniciar/detener/continuar** (rápido), **lo que gustó, lo que se aprendió, lo que faltó, lo que se anhela**, o **velero** (el viento ayuda, el ancla frena, las rocas son riesgos, la isla es la meta).
2. **Analiza:** acomoda la retroalimentación en el formato elegido; encuentra temas y patrones; separa los síntomas de las causas raíz; destaca los logros que vale la pena celebrar.
3. **Salida:** sprint, fecha, formato, participantes si se conocen; qué salió bien (temas con evidencia); qué no (temas con causa raíz); dos o tres conclusiones clave; tabla de acciones (acción, dueño, fecha límite, prioridad); tabla de métricas (este sprint, sprint anterior, tendencia). Elige dos o tres acciones de alto impacto, no diez que nadie hará. Lleva las acciones a la siguiente planeación (`/pm:cadence`).

## Modo C: notas de versión

1. **Acepta el contenido:** tickets o historial de cambios, documentos de requerimientos o especificaciones de funcionalidades, mensajes de commit o descripciones de cambios, el resumen interno del equipo.
2. **Transforma:** traduce el lenguaje técnico en beneficio para el usuario; clasifica en funcionalidades nuevas, mejoras, corrección de errores; escribe con la voz del producto (pregunta por el tono si no está claro); abre con el cambio de mayor impacto. (`/pm:quality-launch`)
3. **Salida:** versión o fecha; aspectos destacados (una o dos oraciones); funcionalidades nuevas (nombre y el beneficio en lenguaje llano); mejoras (qué es mejor ahora); corrección de errores ("Se corrigió [problema] que causaba [impacto en el usuario]"); adelanto opcional de "próximamente". Ofrece reformatear para otros canales (artículo, dentro de la app, correo, anuncio en chat). Plantea siempre los cambios como beneficios, nunca como implementación. Las notas de versión son un borrador hasta que el usuario las apruebe; nada se publica por ti.

## Cómo saber que funcionó

- El plan compromete menos que la capacidad total, nombra un colchón, y cada historia seleccionada tiene criterios y una nota de riesgo o dependencia.
- La retrospectiva termina con dos o tres acciones, cada una con un dueño y una fecha, y aparecen en la siguiente planeación.
- Las notas de versión expresan beneficios para el usuario en lenguaje llano y no incluyen ningún elemento sin lanzar.
