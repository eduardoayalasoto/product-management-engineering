# Mapa del recorrido del cliente

Propósito: mapear la experiencia de punta a punta de una persona, desde el primer conocimiento hasta la recomendación, con emociones, dolores y oportunidades de mejora por etapa.
Úsalo cuando: diagnostiques problemas de conversión, onboarding o retención, o busques dónde invertir en experiencia. Insumos: transcripciones de entrevistas, datos de encuestas, analítica, tickets de soporte o un mapa existente.

## Pasos
1. **Define la persona**: una persona específica con un trabajo por resolver, no un usuario genérico (`references/user-personas.md`, o `references/proto-personas.md` marcada como hipótesis).
2. **Fija las etapas** (adáptalas al producto):

| Etapa | Pregunta |
|---|---|
| Conocimiento | ¿Cómo se enteran por primera vez de que el producto existe? |
| Consideración | ¿Qué evalúan; qué alternativas comparan? |
| Adquisición | ¿Cómo se registran o compran? |
| Onboarding | Primera experiencia; ¿cuánto tardan en llegar al primer valor? |
| Uso | Uso regular; formación de hábito |
| Retención | ¿Qué los mantiene; qué podría causar abandono? |
| Recomendación | ¿Cuándo y por qué lo recomiendan? |

3. **Para cada etapa registra**: puntos de contacto (sitio web, correo, dentro del producto, soporte, redes sociales, personas); acciones del usuario; pensamientos y preguntas ("¿vale la pena mi tiempo?"); emociones en una escala simple o con etiquetas (entusiasmado, confundido, frustrado, encantado); puntos de dolor (fricción, confusión, riesgos de abandono); oportunidades.
4. **Identifica los momentos críticos**: el momento aha (primera experiencia del valor central); los momentos de verdad (decisiones de comprometerse o irse); los detonantes de abandono (dónde la gente abandona con más frecuencia).
5. **Construye la tabla**:

`| Etapa | Punto de contacto | Acción del usuario | Emoción | Punto de dolor | Oportunidad |`

6. **Prioriza las mejoras**: qué dolores afectan más la conversión o la retención; victorias rápidas; inversiones más profundas con gran retorno. Ordena por impacto y esfuerzo.

## Reglas de evidencia
- Cada celda cita su fuente (número de entrevistas, tema de tickets, paso de analítica) o se etiqueta como supuesto.
- Acompaña las calificaciones de emoción con citas.
- Coloca las cifras del embudo (abandono por etapa) junto a la etapa cuando las tengas; ver `/pm:analytics`.
- Mapea primero el recorrido actual; diseña el recorrido futuro después.

## Resultado
Persona y meta; tabla de etapas; momentos críticos; lista de mejoras ordenada con sugerencias de responsables; evidencia y brechas. Guarda en markdown; para un mapa visual, dibújalo a partir de la tabla en cualquier herramienta de pizarra o de diagramas.

## Variaciones
- **B2B**: agrega una fila por rol (usuario, comprador, aprobador) y las transferencias entre ellos.
- **Servicio o fuera de línea**: agrega las acciones visibles (front-stage) y las de trasfondo (back-stage) y los sistemas detrás de cada punto de contacto.
- **Posventa**: extiéndelo más allá de la recomendación hasta la renovación y la expansión.

## Errores comunes
- Mapear el proceso que diseñaste y no lo que viven los clientes.
- Promediar muchas personas en un solo mapa que no le queda a nadie.
- Un póster hermoso sin acciones ordenadas.

## Siguientes pasos que puedes ofrecer
Priorizar los dolores como oportunidades de funciones (`/pm:definition`); analizar el sentimiento por etapa (`references/sentiment-analysis.md`); guiones de entrevista para la etapa más débil (`/pm:discovery`).

## Cómo saber que funcionó
- El mapa cubre una persona con nombre, y cada celda cita una fuente o está etiquetada como supuesto.
- Se identifican el momento aha, los momentos de verdad y los detonantes de abandono.
- El resultado termina con una lista ordenada de mejoras, dividida en victorias rápidas y apuestas mayores.
