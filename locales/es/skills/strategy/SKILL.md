---
name: strategy
description: "Úsala cuando un producto necesita dirección o una decisión estratégica: escribir una visión, armar un lienzo de estrategia, diseñar una propuesta de valor o una curva de valor, elegir o comparar un modelo de negocio (Business Model Canvas, Lean Canvas, lienzo de startup), definir precios o monetización, analizar el entorno (SWOT, PESTLE, Cinco Fuerzas, opciones de crecimiento Ansoff), conducir una sesión de estrategia, asignar derechos de decisión o investigar una empresa o un competidor. Dirige hacia el método correcto, enuncia los principios que hacen útil a una estrategia (foco, concesiones, defendibilidad, hipótesis comprobables) y te dice qué referencia abrir."
---

# Estrategia

La estrategia es un conjunto de decisiones que se refuerzan entre sí: a quién sirves, qué les ofreces, qué no vas a hacer y por qué otros no pueden copiarte fácilmente. Esta skill dirige una pregunta de estrategia hacia un método, mantiene el resultado honesto (las hipótesis se etiquetan como hipótesis) y pasa la estafeta a las skills vecinas una vez definida la dirección.

## Principios

1. **Parte del problema del cliente, no del producto.** Los mercados se definen por problemas y trabajos por resolver (jobs to be done), no por datos demográficos.
2. **La estrategia es, en buena medida, lo que descartas.** Una lista explícita de concesiones es la prueba más barata de que existe una estrategia.
3. **Un segmento por propuesta de valor.** Mezclar segmentos produce mensajes vagos y curvas sin forma.
4. **Coherencia antes que exhaustividad.** Cada sección debe reforzar a las demás; la defendibilidad viene del conjunto de decisiones, no de una sola ventaja.
5. **Etiqueta la evidencia.** Cada afirmación es un hecho (con fuente y fecha), una inferencia o un supuesto por probar. Nunca presentes un supuesto como un hallazgo.
6. **La estrategia termina en experimentos.** Cierra todo resultado de estrategia con las hipótesis que deben cumplirse y la prueba más barata para cada una.
7. **Revisa con una cadencia.** Revisa cada trimestre o cuando el mercado cambie; la visión cambia despacio, la estrategia con más frecuencia.

## Enrutador

| Si la pregunta es... | Abre | Después, a menudo |
|---|---|---|
| "¿A qué aspiramos? Escribe una visión." | `references/vision-and-strategy.md` | propuesta de valor |
| "Construye la estrategia completa del producto." | `references/vision-and-strategy.md` | `references/strategy-flow.md` |
| "¿Por qué un cliente nos elegiría?" | `references/value-proposition.md` | curva de valor |
| "¿Cómo nos comparamos con las alternativas en lo que importa?" | `references/value-curve.md` | análisis de competidores en `/pm:market-research` |
| "¿Cuál es nuestro modelo de negocio?" | `references/business-model-and-canvases.md` | precios |
| "¿Cómo deberíamos cobrar? ¿Cómo ganamos dinero?" | `references/pricing-and-monetization.md` | modelo de negocio |
| "¿Qué está pasando a nuestro alrededor?" (factores internos y externos, macro) | `references/situation-analysis.md` | industria y crecimiento |
| "¿Qué tan atractiva es esta industria? ¿Dónde podemos crecer?" | `references/industry-and-growth.md` | análisis de situación |
| "¿Qué métodos, y en qué orden?" | `references/strategy-flow.md` | - |
| "Alinea a los líderes sobre la dirección en un taller." | `references/strategy-session.md` | derechos de decisión |
| "¿Quién decide qué?" | `references/decision-rights.md` | `/pm:stakeholders` |
| "Fija metas que bajen en cascada de la empresa a los equipos." | `references/okr-cascade.md` | `references/strategy-types.md` |
| "Planea el trimestre, los horizontes o decide sobre un pivote." | `references/strategic-planning.md` | `references/okr-cascade.md` |
| "Dame un resumen de una empresa o competidor." | `references/company-and-competitor-research.md` | `/pm:market-research` |

## Método de trabajo

1. **Enmarca.** Pregunta qué hace el producto, para quién es, en qué etapa está (idea, MVP, crecimiento, madurez) y qué detonó la necesidad (producto nuevo, pivote, ciclo de planeación, financiamiento, cambio de precios). Lee primero los documentos que te hayan dado.
2. **Elige el método más ligero que responda la pregunta.** Prueba rápida de hipótesis: Lean Canvas. Producto nuevo que necesita estrategia y modelo: lienzo de startup. Negocio maduro o material para inversionistas: Business Model Canvas. Mensajes o ajuste: propuesta de valor.
3. **Llena con especificidad.** Cada sección lleva contenido de este producto, no consejos genéricos. Las secciones de etapas tempranas que sean conjeturas se marcan como hipótesis.
4. **Revisa la coherencia.** ¿Encajan entre sí el segmento, la propuesta de valor, las concesiones, el crecimiento y la defendibilidad?
5. **Saca a la luz hipótesis y experimentos.** Lista lo que debe ser cierto, ordenado por riesgo, con una prueba de poco esfuerzo para cada una.
6. **Guarda y entrega.** Guarda en markdown. Ofrece el siguiente paso (ver Traspasos).

## Convenciones de salida

- Fecha, producto, etapa y estado de la evidencia al inicio.
- Tablas para segmentos, concesiones, capacidades y métricas; prosa breve para la visión y la defendibilidad.
- Una versión condensada de una página cuando la audiencia es ejecutiva.
- Fuentes y fechas de lectura junto a cada cifra externa; "no se encontró fuente" en lugar de una estimación.

## Traspasos

| Después de la estrategia puede hacerte falta | Usa |
|---|---|
| Evidencia de segmentos, personas, dimensionamiento, datos de competidores, encuestas | `/pm:market-research` |
| Validación del problema con clientes | `/pm:discovery` |
| Convertir la estrategia en objetivos y un roadmap | `/pm:definition` |
| Lanzamiento, posicionamiento y canales | `/pm:go-to-market` |
| Métricas e instrumentación para la North Star | `/pm:analytics` |
| Riesgos y dependencias estratégicas | `/pm:risks`, `/pm:dependencies` |
| Alinear a patrocinadores y tomadores de decisión | `/pm:stakeholders` |

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/vision-and-strategy.md` | Escribas una visión o el lienzo de estrategia de nueve secciones |
| `references/value-proposition.md` | Diseñes la propuesta de valor de seis partes y sus enunciados |
| `references/value-curve.md` | Compares ofertas sobre las necesidades de un segmento y elijas dónde ser único |
| `references/business-model-and-canvases.md` | Elijas o llenes el Business Model Canvas, el Lean Canvas o el lienzo de startup |
| `references/pricing-and-monetization.md` | Elijas modelos de monetización, diseñes niveles o estimes la disposición a pagar |
| `references/situation-analysis.md` | Ejecutes un SWOT o un PESTLE, o un análisis combinado del entorno |
| `references/industry-and-growth.md` | Evalúes las Cinco Fuerzas o elijas movimientos de crecimiento con la Matriz de Ansoff |
| `references/strategy-flow.md` | Elijas el orden de los métodos y los flujos de comandos de punta a punta |
| `references/strategy-session.md` | Facilites una sesión de estrategia de producto |
| `references/decision-rights.md` | Acuerdes quién recomienda, decide, consulta y es informado |
| `references/company-and-competitor-research.md` | Produzcas un resumen de investigación sobre una empresa o un competidor |
| `references/okr-cascade.md` | Vincules objetivos de la empresa, del producto y de los equipos, puntúes la alineación y mantengas el ritmo trimestral |
| `references/strategy-types.md` | Elijas el énfasis principal (crecimiento, retención, ingresos, innovación, operativo) y derives metas a partir de él |
| `references/strategic-planning.md` | Corras el ciclo trimestral, un roadmap de varios horizontes o un análisis estructurado de pivote |
| `references/scripts.md` | Revises una cascada de objetivos con el script de alineación |

## Cómo saber que funcionó

- Cada sección de la estrategia contiene contenido específico del producto, y todo lo no comprobado está etiquetado como hipótesis.
- La lista de concesiones nombra cosas que el equipo no hará, y la propuesta de valor nombra la alternativa que los clientes usan hoy.
- El resultado termina con hipótesis ordenadas, cada una con una prueba barata y una fecha de revisión.
- Cada cifra externa muestra una fuente y una fecha de lectura, o "no se encontró fuente".
