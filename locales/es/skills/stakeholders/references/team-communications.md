# Comunicaciones internas del equipo: enrutamiento y reglas compartidas

Propósito: elegir el formato correcto para un mensaje interno, reunir los hechos y redactarlo para que el lector reciba primero el punto principal.

Úsalo cuando: alguien pida cualquier texto interno (actualización, estatus, resumen, FAQ, anuncio, nota de incidente, mensaje de liderazgo). Para el reporte weekly de un producto usa `references/executive-report.md`; para escalamientos y notas de comité directivo usa `references/executive-communication.md`.

## Paso 1: Enruta por tipo

Lee la referencia correspondiente antes de escribir cualquier cosa.

| Tipo | Frases que lo activan | Referencia |
|---|---|---|
| Actualización de avances, planes y problemas | "3P", "actualización semanal del equipo", "qué entregamos" | `references/three-p-updates.md` |
| Boletín | "boletín", "resumen", "resumen para toda la empresa", "actualización mensual" | `references/internal-newsletter.md` |
| FAQ | "preguntas comunes", "qué está preguntando la gente", "confusión sobre" | `references/faq-answers.md` |
| Cualquier otra cosa interna | anuncio, nota de incidente, mensaje de liderazgo, cambio de política | `references/general-communications.md` |

Si el tipo es ambiguo, haz una pregunta aclaratoria en lugar de adivinar.

## Paso 2: Reúne los insumos

- Usa las fuentes conectadas (chat, correo, documentos, calendario) para obtener datos reales; prefiere los elementos con muchas reacciones, respuestas o vistas, porque muestran lo que le importa a la gente.
- Si no hay fuentes conectadas: pide al usuario que pegue viñetas o contexto en bruto. Dar formato y afilar el texto sigue siendo valioso; menciona qué fuentes mejorarían el siguiente borrador.
- Los resultados de reuniones pueden alimentar las actualizaciones: `/pm:cadence` extrae decisiones y acciones de las transcripciones.

## Paso 3: Confirma el alcance

Nombre del equipo o grupo, periodo, audiencia, elementos por incluir o excluir. Pregunta "¿quién va a leer esto?" cuando no se indique: los mismos hechos se leen distinto en una actualización de equipo y en un mensaje para toda la empresa.

## Paso 4: Redacta y presenta

Sigue el formato de la referencia al pie de la letra y no inventes uno nuevo. Presenta el borrador y pregunta qué agregar, quitar o reformular. Enviar o publicar espera la aprobación del usuario.

## Estilo compartido

- Primera persona del plural: quien escribe forma parte de la organización.
- Voz activa; tiempo presente para el avance, tiempo futuro para los planes. "El equipo X entregó la funcionalidad" reconoce el trabajo; "la funcionalidad fue entregada" lo oculta.
- La información más importante primero; titular y luego de tres a cinco viñetas.
- Cada oración aporta información; elimina el relleno y la jerga corporativa.
- Incluye métricas cuando el usuario o una fuente las dio. Nunca inventes cifras ni logros.
- Aplica las reglas de voz del proyecto de `/pm:stakeholders`: roles en lugar de nombres y siglas explicadas la primera vez que se usan, salvo que el perfil diga otra cosa.

## Antipatrones

| Antipatrón | Por qué falla | En su lugar |
|---|---|---|
| Redactar antes de leer el formato | El lector tiene que reformatearlo | Carga primero la referencia |
| Métricas inventadas | La confianza se pierde al primer descubrimiento | Usa solo datos proporcionados o recuperados |
| Estatus en muro de texto | Los líderes escanean y los datos clave se pierden | Titular más tres a cinco viñetas |
| Enviar sin revisar la audiencia | Nivel de detalle equivocado | Confirma quién lo lee |

## Cómo saber que funcionó

- El borrador sigue exactamente un formato de referencia.
- Cada número y logro se rastrea hasta el usuario o una fuente recuperada.
- La primera línea le dice al lector el punto principal.
- La audiencia y el periodo se confirmaron antes de redactar.
