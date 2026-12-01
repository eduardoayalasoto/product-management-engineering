# Flujo: discover (de las ideas a las apuestas validadas)

Propósito: llevar una idea de producto u oportunidad desde el pensamiento divergente, pasando por los supuestos, hasta un plan de descubrimiento con experimentos y reglas de decisión. También cubre la variante más ligera de "solo lluvia de ideas".
Úsalo cuando: debes decidir qué construir, descartar o investigar y todavía no has validado la demanda, o quieres ideas o experimentos para un producto existente.

Tiempo: de 15 a 30 minutos de trabajo estructurado. Dilo desde el principio. En cada punto de control el usuario puede redirigir, saltarse el paso o profundizar.

## Datos que hay que pedir (primero los más críticos)

- Etapa: **producto existente** (usuarios reales, datos de uso disponibles) o **producto nuevo** (sin demanda validada; deseabilidad antes que factibilidad).
- Qué se está explorando, qué se sabe ya (investigación, retroalimentación, datos) y qué decisión alimenta esto (construir, descartar, priorizar, pivotar).
- Restricciones (capacidad, deuda técnica, límites de la plataforma), qué se intentó antes, supuestos más riesgosos. Acepta archivos, texto pegado o conversación.

## Pasos

| # | Paso | Skill | Salida | Compuerta |
|---|---|---|---|---|
| 1 | Enmarcar el contexto y la decisión | `/pm:discovery` | Etapa, pregunta, decisión que se va a informar | La decisión tiene nombre |
| 2 | Divergir: ideas desde tres perspectivas (producto, diseño, ingeniería); por idea da nombre, descripción, impacto en el usuario, factibilidad, impacto y esfuerzo (A/M/B); las 10 mejores con su razón; marca las victorias rápidas frente a las apuestas estratégicas | `/pm:discovery` | Lista de ideas | **Punto de control:** el usuario elige de 3 a 5 ideas para ponerlas a prueba, o las lleva todas |
| 3 | Sacar a la luz los supuestos de cada idea por categoría de riesgo: valor, usabilidad, factibilidad, viabilidad, más salida al mercado para productos nuevos; usa las perspectivas de abogado del diablo; únelos en una sola lista maestra | `/pm:discovery` | Lista de supuestos | Cada supuesto tiene una categoría |
| 4 | Priorizar los supuestos por impacto contra incertidumbre; marca los "actos de fe" (impacto alto, incertidumbre alta); agrupa los supuestos que se pueden probar juntos | `/pm:discovery`, `/pm:definition` | Supuestos ordenados | **Punto de control:** el usuario confirma qué validar primero |
| 5 | Diseñar de 1 a 2 experimentos por supuesto crítico. Producto existente: prueba A/B, puerta falsa, prototipo, mago de Oz, concierge, spike, análisis de datos. Producto nuevo: hipótesis con la forma "X% de Y hará Z en S", pretotipos (página de aterrizaje, video explicativo, preventa, MVP concierge). Da criterios de éxito, esfuerzo, plazo; ordena por dependencia y esfuerzo | `/pm:discovery` | Tabla de experimentos | Cada experimento tiene un umbral de seguir o descartar |
| 6 | Compilar el plan de descubrimiento (abajo) y registrar supuestos y decisiones | `/pm:records` | Archivo del plan | Guardado en el documento vivo que nombra el perfil |
| 7 | Ofrecer los siguientes pasos: redactar un PRD, preparar un guion de entrevista, configurar métricas, estimar esfuerzo y escribir historias | ver Siguientes flujos | | |

## Variante solo de lluvia de ideas

Haz dos preguntas si faltan: ¿ideas o experimentos? ¿producto existente o nuevo? Luego corre el paso 2 (ideas) o el paso 5 (experimentos).

- Ideas: ordena las 5 mejores con la razón y una marca de victoria rápida. Secciones: una lista por perspectiva, tabla de las 5 mejores (posición, idea, por qué, victoria rápida), siguientes pasos.
- Experimentos: ordénalos por aprendizaje por esfuerzo. Secciones: hipótesis, tabla de experimentos (experimento, hipótesis que se prueba, método, esfuerzo, plazo), detalles (preparación, criterios de éxito, riesgos, qué aprenderás).
- Ofrece: detallar una idea en una especificación, identificar supuestos, diseñar experimentos, priorizar contra el backlog (`/pm:definition`).
- Primero amplio, luego profundo. Si el usuario comparte investigación o una transcripción, extrae las conclusiones antes de la lluvia de ideas.

## Plantilla del plan de descubrimiento

Fecha, etapa del producto, pregunta de descubrimiento; ideas exploradas; ideas seleccionadas con su razón; tabla de supuestos críticos (número, supuesto, categoría, impacto, incertidumbre, prioridad); tabla de experimentos de validación (número, supuesto que se prueba, método, criterios de éxito, esfuerzo, plazo); detalle de los experimentos (hipótesis, preparación, medición, criterios de decisión); cronograma (semana 1 experimentos, semana 2 experimentos, semana 3 análisis y decisión); marco de decisión ("si X funciona, pasar a Y; si falla, pivotar, descartar o investigar"). Mantenlo como documento vivo y actualízalo conforme corran los experimentos.

## Siguientes flujos

`references/workflow-write-prd.md`, `references/workflow-research-users.md`, `references/workflow-setup-metrics.md`, `references/workflow-write-stories.md`.

## Cómo saber que funcionó

- El plan nombra la decisión que alimenta, y cada supuesto crítico tiene un experimento con un umbral numérico.
- Se hicieron los dos puntos de control (pasos 2 y 4) y las elecciones del usuario quedaron registradas.
- Para un producto existente, se revisaron los datos de uso antes de escribir los supuestos; para uno nuevo, los riesgos de deseabilidad van antes que los de factibilidad.
