# Supuestos: identificar y priorizar

Propósito: sacar a la luz las creencias de las que depende una idea y luego decidir cuáles probar primero. Los buenos equipos esperan que al menos tres cuartas partes de sus ideas no rindan como se esperaba, así que el trabajo es encontrar cuál cuarta parte importa.
Úsalo cuando: pongas a prueba una idea, prepares un registro de supuestos o elijas qué probar antes de construir.

## 1. Identificar (abogado del diablo)

Piensa desde tres asientos por qué la idea podría fallar: producto (viabilidad, ajuste al mercado, estrategia), diseño (usabilidad, barreras de adopción), ingeniería (factibilidad, rendimiento, integración). Sé minucioso y constructivo; el objetivo es fortalecer la idea.

| Área de riesgo | Pregunta | Aplica a |
|---|---|---|
| Valor | ¿Creará valor? ¿Resuelve un problema real? ¿Lo seguirán usando? | todos los productos |
| Usabilidad | ¿La gente lo entenderá por sí sola? ¿El onboarding es lo bastante rápido? ¿Agrega carga cognitiva? | todos |
| Viabilidad | ¿Podemos venderlo, monetizarlo, financiarlo, darle soporte, escalarlo y mantenerlo en cumplimiento? ¿Vale lo que cuesta? ¿Pueden respaldarlo marketing, ventas, finanzas y legal? | todos |
| Factibilidad | ¿Podemos construirlo con la tecnología actual? ¿La integración es posible? ¿Es eficiente y escalable? | todos |
| Ética | ¿Deberíamos hacerlo siquiera? ¿Pone en riesgo a los clientes? | productos nuevos (agrégala en los existentes cuando aplique) |
| Salida al mercado | ¿Tenemos canales? ¿Los clientes lo probarán? ¿El mensaje es el correcto para el canal, y el momento y el enfoque de lanzamiento son los adecuados? | productos nuevos |
| Estrategia y objetivos | ¿Son estos los mejores problemas por resolver? ¿Otros pueden copiar la estrategia? ¿Se consideraron los factores políticos, económicos, legales, tecnológicos y ambientales? | productos nuevos |
| Equipo | ¿Las personas y las herramientas correctas? ¿El equipo se quedará el tiempo suficiente? | productos nuevos |

Los productos existentes usan las primeras cuatro; los productos nuevos usan las ocho. Para cada supuesto registra: qué podría salir mal, confianza (alta, media, baja) y una prueba sugerida.

## 2. Priorizar (impacto x riesgo)

Califica cada supuesto en dos ejes:

- **Impacto:** el valor que se gana al validarlo y el número de clientes afectados (en términos de ICE: puntaje de oportunidad x clientes).
- **Riesgo:** (1 - confianza) x esfuerzo de probarlo o de construirlo.

| Cuadrante | Decisión |
|---|---|
| Impacto bajo, riesgo bajo | Posponer; probar después de los de mayor prioridad |
| Impacto alto, riesgo bajo | Avanzar a construir; hay poco que aprender |
| Impacto bajo, riesgo alto | Rechazar la idea; no vale la inversión |
| Impacto alto, riesgo alto | El salto de fe: diseña un experimento ahora |

Agrupa los supuestos que un solo experimento puede probar en conjunto. Para cada supuesto que necesite prueba, diseña un experimento que maximice el aprendizaje con el mínimo esfuerzo, mida comportamiento y tenga una métrica y un umbral (ver `references/ideas-and-experiments.md`). Preséntalo como una tabla o matriz priorizada: `# | supuesto | categoría | impacto | riesgo | decisión | experimento`.

## 3. Llevar un registro

Registra cada supuesto en el registro de supuestos del proyecto (`/pm:capacity-changes`) con categoría, responsable, evidencia, prueba y fecha. Los críticos que fallan se convierten en riesgos (`/pm:risks`).

## Cómo saber que funcionó

- Cada idea tiene supuestos en todas las áreas de riesgo aplicables, no solo en valor.
- Los supuestos de salto de fe están nombrados y cada uno tiene un experimento con un umbral.
- Los elementos de impacto bajo y riesgo alto se descartaron de forma explícita en lugar de quedarse en la lista.
