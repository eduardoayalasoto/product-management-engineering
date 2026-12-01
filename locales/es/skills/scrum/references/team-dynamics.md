# Etapas de desarrollo del equipo en Scrum

Propósito: reconocer en qué etapa está un equipo (formación, conflicto, normalización, alto desempeño, cierre), qué hace distinto el scrum master en cada una y qué métricas e intervenciones convienen.
Úsalo cuando: la conducta o los números de un equipo no coinciden con su proceso, o debes elegir entre hacer coaching, facilitar o hacerte a un lado. Seguridad, conflicto y chequeos de salud: `references/team-safety-and-conflict.md`.

## Principios

1. El desarrollo no es lineal: un integrante nuevo, un producto nuevo o una reorganización pueden hacer retroceder a un equipo una etapa.
2. Cada etapa tiene valor; el conflicto es productivo cuando es seguro.
3. La facilitación se adapta: dirigir, luego hacer coaching, luego apoyar, luego delegar.
4. La seguridad psicológica es el cimiento; sin ella ningún equipo llega a un alto desempeño.
5. Mide para guiar las intervenciones, no para calificar al equipo.

## Etapas de un vistazo

| Etapa | Conducta en términos de Scrum | Estilo del scrum master | Números típicos |
|---|---|---|---|
| Formación | Cortés, trabajo individual, dependencia del scrum master, los eventos se sienten forzados, poca producción | Dirigir: estructura, enseñar, construir confianza | Asistencia 60 a 80%; CV de velocidad por encima de 40%; seguridad 2.0 a 3.5 de 5 |
| Conflicto | Desacuerdo abierto sobre el enfoque y la prioridad, resistencia al proceso, grupitos, producción despareja | Coaching: facilitar el conflicto, cuidar la seguridad, adaptar los eventos | Asistencia 70 a 90%; CV 25 a 40%; seguridad 2.5 a 4.0 |
| Normalización | Responsabilidad compartida, ajustes de proceso autoorganizados, más trabajo en parejas, entrega más estable | Apoyar: hacerse a un lado, remover impedimentos externos, hacer coaching de mejora | Asistencia 80 a 90%; CV 15 a 25%; seguridad 3.5 a 4.5 |
| Alto desempeño | Autogestión, anticipación, innovación, los integrantes desarrollan a otros | Delegar: facilitación estratégica, mentoría de futuros coaches | Producción alta y estable, CV por debajo de 15%; seguridad 4.0 a 5.0 |
| Cierre | El trabajo o el equipo termina; traspaso; sentimientos encontrados | Cierre: legado, transición, apoyo | No es una etapa de desempeño |

## Formación

Características: enfoque individual, cortesía, dependencia del scrum master, eventos incómodos, velocidad baja.
El scrum master hace: enseña el marco con el porqué de cada práctica, establece una estructura clara, construye relaciones, aclara los roles.
Intervenciones: un acta constitutiva del equipo con acuerdos de trabajo y valores; un inventario de habilidades para ver las brechas; trabajo en parejas y en grupo (mob); tiempo social informal; educación intensiva sobre el proceso.
Señales de éxito: asistencia por encima del 85 por ciento; la gente hace preguntas sobre el proceso; existen los primeros acuerdos de trabajo; empieza algo de colaboración multifuncional.

## Conflicto

Características: desacuerdo sobre el enfoque técnico y las prioridades; tensión por la autoridad; se cuestionan las prácticas de Scrum; subgrupos; velocidad fluctuante.
El scrum master hace: hace coaching sin dictar las respuestas; se mantiene neutral; cuida la seguridad para que el conflicto siga siendo sobre el trabajo; flexibiliza los eventos según las necesidades del equipo.
Intervenciones: sesiones estructuradas de conflicto; retrospectivas centradas en las dinámicas; coaching individual; revisar de nuevo los acuerdos de trabajo; un facilitador externo para conflictos profundos.
Señales de éxito: el conflicto se plantea abiertamente en lugar de evitarse; el equipo tiene una forma de procesar el desacuerdo; los eventos se sienten más auténticos; la velocidad empieza a asentarse.

## Normalización

Características: responsabilidad colectiva, refinamiento del proceso autoorganizado, más trabajo en parejas y de intercambio de conocimiento, eventos enfocados, velocidad que se estabiliza.
El scrum master hace: se hace a un lado y apoya; atiende los bloqueos externos y los temas de la organización; hace coaching de mejora continua; protege al equipo de las perturbaciones.
Intervenciones: entregar la facilitación de los eventos; desarrollo de habilidades; ayudar al equipo a definir sus propias medidas de éxito; construir relaciones con otros equipos; fijar un ritmo regular de mejora.
Señales de éxito: los integrantes facilitan algunos eventos; los impedimentos se encuentran y resuelven de forma proactiva; velocidad estable y predecible; retrospectivas con acciones que se cumplen.

## Alto desempeño

Características: supera las expectativas de forma constante; respuesta rápida al cambio; mínima dirección externa; soluciones creativas; los integrantes se enseñan entre sí.
El scrum master hace: delega; se enfoca en la capacidad de largo plazo; ayuda al equipo a influir en la organización más amplia; da mentoría a los integrantes hacia el coaching.
Intervenciones: metas ambiciosas y problemas difíciles; desarrollo de liderazgo; enseñar a otros equipos; vincular las fortalezas del equipo con las metas de la organización; proteger tiempo para experimentos.
Señales de éxito: alta calidad con pocos defectos; otros equipos adoptan sus prácticas; se busca a los integrantes como coaches; contribuciones a la mejora de la organización.

## Cierre

Haz una retrospectiva final de todo el recorrido; documenta las prácticas efectivas; transfiere el conocimiento a los sucesores; celebra los logros; mantén viva la red; reconoce los sentimientos sobre el final.

## Evaluar la etapa

Listas de conductas (marca lo que observes a lo largo de varios sprints):

- Formación: fuerte dependencia del scrum master para las decisiones; intercambios corteses y superficiales; preferencias de trabajo individual; confusión o resistencia al proceso; poca participación en los eventos.
- Conflicto: desacuerdo abierto sobre el enfoque; cuestionamiento del proceso establecido; subgrupos; desempeño inconsistente; reacción emocional a la retroalimentación.
- Normalización: resolución colaborativa de problemas; proceso adaptado por el equipo; responsabilidad compartida; retroalimentación constructiva; desempeño estable.
- Alto desempeño: autoorganización; problemas anticipados; experimentos; mentoría a otros equipos; resultados sólidos de manera constante.

Contrasta con números: ejecuta `scripts/retro_analyzer.py` para una estimación de madurez y el evaluador de salud para las dimensiones (`references/scripts.md`). Si la etapa es de formación o de conflicto, atiende la seguridad y el conflicto antes de afinar el proceso.

## Transiciones

| Paso | Enfoque |
|---|---|
| De formación a conflicto | Actividades de confianza, reglas para un conflicto seguro, educación más profunda sobre el proceso, coaching individual para preparar el desacuerdo |
| De conflicto a normalización | Habilidades de conflicto, acuerdos de trabajo actualizados, celebrar el avance a través de conversaciones difíciles, empezar a entregar la facilitación |
| De normalización a alto desempeño | Metas ambiciosas, habilidades de coaching, tiempo para experimentos, oportunidades de influir en otros equipos |

## Medir por etapa

| Etapa | Vigila |
|---|---|
| Formación | Asistencia, proporción de trabajo individual frente al conjunto, apego al proceso, primera línea base de seguridad |
| Conflicto | Frecuencia del conflicto y tiempo para resolverlo, calidad de la participación en los eventos, volatilidad de la velocidad, satisfacción |
| Normalización | Indicadores de autoorganización, frecuencia de la mejora del proceso, intercambio de conocimiento, satisfacción de los interesados |
| Alto desempeño | Tasa de experimentos, influencia externa y mentoría, resultados excepcionales, líderes desarrollados |

Ritmo: observación semanal de la calidad de los eventos; velocidad y calidad por sprint; pulso de seguridad mensual; evaluación completa de desarrollo trimestral.

## Cómo saber que funcionó

- La etapa del equipo se nombra con al menos tres conductas observadas y un número, no con una sensación.
- El estilo del scrum master cambió cuando cambió la etapa (por ejemplo, la facilitación pasó al equipo en la normalización).
- Un retroceso tras un cambio en el equipo se reconoció como tal y se respondió con las intervenciones de la etapa anterior.
- Existe una reevaluación trimestral y se compara con la anterior.
