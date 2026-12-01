# Crear un documento de requisitos de producto (PRD)

Propósito: escribir el documento más corto que permita a un equipo decidir y empezar: qué construir primero, para quién, por qué y cómo se mide el éxito.
Úsalo cuando: una funcionalidad o un producto necesite un acuerdo escrito sobre el problema, los segmentos, el valor y la primera versión, o cuando un documento de requisitos existente necesite revisión. Omítelo cuando el perfil defina el producto mediante otros artefactos; el alcance, el éxito y los casos de uso aun así deben vivir en algún lugar.

## Ligero por defecto

Cerca de una a dos páginas (aproximadamente 600 a 1,000 palabras); con dos o tres segmentos puede alargarse, pero cada sección se mantiene tan corta como se pueda. Más largo solo si se pide.

- Completo significa que no hay ninguna brecha que bloquee una decisión sobre la primera versión, no que todas las preguntas estén respondidas. Las indicaciones de abajo son una lista de verificación de la que elegir.
- Una sección con poco que decir recibe una o dos líneas. Omite Contactos por completo si se desconocen. Nunca rellenes ni escribas "por definir".
- Los segmentos de mercado y las propuestas de valor siempre se incluyen: son la columna vertebral.
- No inventes. Lo que no sabes va a los supuestos y las preguntas abiertas, marcado como tal.

## Procedimiento

1. **Parte de lo que se dio.** Lee los archivos proporcionados. Si falta el problema, los usuarios objetivo o la medida de éxito, detente y pregunta: como máximo tres preguntas cortas en un solo mensaje, sin PRD en esa respuesta. Pregunta solo lo que únicamente el usuario sabe (evidencia del problema, los usuarios, la métrica de éxito); investiga lo que las fuentes públicas puedan responder. Si el usuario dice que continúes, marca las brechas como supuestos. Las restricciones, los antecedentes y la preferencia de alcance solo se preguntan para la versión detallada.
2. **Investiga cuando afine una decisión** (mercado, alternativas, regulación, cambio reciente) y cita la fuente junto a la afirmación. Un hallazgo entra al documento solo si cambia una decisión; el resto va en tu respuesta.
3. **Piensa primero, fuera del documento:** ¿qué problema, para quién, cómo lo sabremos, cuál es la primera versión más pequeña que lo pone a prueba?
4. **Escribe las ocho secciones.**

| # | Sección | Contenido |
|---|---|---|
| 1 | Resumen | 2-3 frases: qué, para quién, por qué ahora |
| 2 | Contactos (opcional) | Roles y comentario de los interesados clave |
| 3 | Antecedentes | Contexto; por qué ahora; qué cambió o se volvió posible |
| 4 | Objetivo | Qué y por qué importa a los clientes y a la empresa; una línea sobre la alineación con la visión y la estrategia; 1-3 resultados clave medibles |
| 5 | Segmento(s) de mercado | Segmentos definidos por problemas o trabajos, no por demografía; dos o tres como máximo para la versión uno; restricciones |
| 6 | Propuesta(s) de valor | Una por segmento, en seis partes (abajo) más una declaración de una o dos frases |
| 7 | Solución | 7.1 UX o prototipos (flujo clave o enlace); 7.2 funcionalidades clave (imprescindibles de la versión uno, una o dos líneas cada una); 7.3 tecnología (solo si es relevante); 7.4 supuestos y preguntas abiertas |
| 8 | Liberación | Qué entra en la versión uno, qué viene después, qué explícitamente no se hace; plazos relativos, no fechas exactas |

**Propuesta de valor de seis partes:** Quién (el segmento); Por qué (el trabajo y el problema que se interpone); Qué había antes (cómo lo hacen hoy y qué duele); Cómo (cómo la solución hace el trabajo: la capacidad clave); Qué hay después (resultado mejorado, qué se vuelve posible); Alternativas (qué usarían sin nosotros y por qué nos elegirían). La versión detallada puede agregar una curva de valor frente a las alternativas (`/pm:strategy`).

Verificación de alineación: la Solución entrega el "Cómo"; los resultados clave miden el "Qué hay después". Si no coinciden, corrígelo antes que nada.

5. **Lenguaje:** accesible, frases cortas, sin jerga, escrito para un lector ajeno al equipo.
6. **Encabezado:** nombre de la funcionalidad, autor, fecha, estado (borrador). **Guarda** como un documento con el nombre del producto.
7. **Di lo que dejaste fuera** en la respuesta, en una línea (por ejemplo análisis competitivo, flujos detallados, plan de despliegue), y ofrece: versión detallada, alcance más ajustado, una pasada de red team (`/pm:discovery`), historias para ingeniería (`references/user-stories.md`).

## Revisar un PRD existente

Devuelve primero las brechas y luego los recortes. Verifica: ¿falta algo que bloquee una decisión de la versión uno? ¿Hay segmentos? ¿Una propuesta de valor de seis partes por segmento? ¿La solución entrega el Cómo y los resultados clave miden el Qué hay después? ¿Los supuestos están marcados? ¿Qué se puede recortar sin perder nada que el equipo necesite?

## Reglas prácticas

- Ten opinión sobre el alcance; si la idea es grande, hazla por fases y especifica solo la fase uno.
- Un número o un grupo de usuarios nombrado vale más que un adjetivo. "Mejorar el NPS" es débil; "subir el NPS de 32 a 45 dentro de los 90 días posteriores al lanzamiento" es verificable.
- Los no objetivos importan tanto como los objetivos. Las preguntas abiertas deben estar genuinamente sin resolver.
- Integra la investigación en los Antecedentes con su atribución.

## Cómo saber que funcionó

- Un lector nuevo puede enunciar el problema, el segmento y el alcance de la primera versión después de una sola lectura.
- Cada resultado clave mide un "Qué hay después" nombrado, y todo supuesto está marcado como tal.
- La sección de liberación enumera lo que la versión uno no hará.
