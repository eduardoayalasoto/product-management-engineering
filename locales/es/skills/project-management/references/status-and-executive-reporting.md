# Estado y reportes ejecutivos

Propósito: una estructura fija para el reporte de estado del proyecto y el reporte ejecutivo (de portafolio), con el vocabulario de estado, el bloque de decisiones y el ritmo de comunicación.
Úsalo cuando: redactes el reporte semanal o mensual, prepares un insumo para el comité directivo o verifiques que un reporte pida decisiones en lugar de solo describir.

La voz y el reporte ejecutivo fijo del plugin están en `/pm:stakeholders` (usa la estructura de esa skill para los correos ejecutivos). Este archivo agrega el contenido a nivel de portafolio.

## Vocabulario de estado

- **Verde:** en curso según lo previsto en alcance, tiempo, presupuesto y calidad.
- **Ámbar:** desviaciones pequeñas, manejables con acciones estándar.
- **Rojo:** problema significativo; necesita intervención o una decisión por encima del proyecto.

Deriva el estado a partir de evidencia con `references/health-review.md`. Muestra la tendencia junto al estado (mejorando, estable, empeorando) y el estado del periodo anterior.

## Reporte de estado del proyecto (semanal, una página)

1. **Titular:** estado, tendencia y una frase sobre el porqué.
2. **Avance contra el plan:** hitos logrados y siguientes, con las fechas de la línea base y del pronóstico lado a lado; consumo del margen (`references/schedule-and-critical-path.md`).
3. **Salud:** las cinco dimensiones como puntajes o colores.
4. **Riesgos y problemas:** los cinco principales, causa primero, dueño, siguiente acción y fecha (`/pm:risks`).
5. **Cambios:** solicitudes recibidas y decisiones (`references/charter-and-scope-baseline.md`).
6. **Decisiones necesarias:** cada una con opciones, recomendación, fecha límite y el rol que decide.
7. **Foco del siguiente periodo:** tres elementos como máximo.

## Reporte ejecutivo del portafolio (mensual o trimestral)

| Sección | Contenido |
|---|---|
| Resumen y mensajes clave | Estado general; número de proyectos activos e inversión total; proporción en curso, en riesgo, críticos; dos o tres logros con su impacto; una o dos decisiones necesarias |
| Impacto estratégico | Por prioridad: avance, nivel de riesgo, valor entregado |
| Tablero del portafolio | Por proyecto: prioridad, estado, presupuesto usado frente al presupuesto, avance del cronograma, nivel de riesgo, valor |
| Tendencia | Proporciones de verde, ámbar y rojo durante seis meses |
| Financiero | Presupuesto, real, comprometido, disponible, variación y pronóstico; inversión por categoría; retorno esperado, valor entregado, valor en riesgo, opciones de aceleración |
| Logros | Hitos completados con su impacto de negocio, estratégico y en los interesados |
| Problemas críticos y decisiones | Por problema: proyecto, impacto, causa, opciones con costo, tiempo y riesgo, recomendación, fecha de decisión, quien decide |
| Solicitudes | Peticiones de inversión o de recursos con justificación, monto, retorno esperado, fecha de decisión |
| Riesgos y oportunidades | Los cinco principales riesgos (probabilidad, impacto, estado de la mitigación, dueño, fecha de acción); oportunidades; apetito frente a exposición; concentración; cobertura de la mitigación |
| Recursos y capacidad | Utilización por departamento, conflictos, brechas de habilidades, dependencia de personas clave, perspectiva del siguiente trimestre |
| Factores externos | Cambios de mercado, competencia, regulación y tecnología que afectan las prioridades |
| Mirada hacia adelante | Prioridades del siguiente trimestre con métricas de éxito; recomendaciones (justificación, impacto, inversión, riesgo de demora); opciones de optimización (reasignación, ajustes de alcance, aceleración, giros) |
| KPI | Tabla con este periodo, el anterior, el acumulado del año, la meta y la tendencia (`references/portfolio-kpis.md`) |
| Apéndice | Reportes de proyecto, detalle financiero, registro completo de riesgos, matriz de recursos, comentarios de los interesados |

Cierra con quién lo preparó y lo revisó, la fecha del siguiente reporte y los temas previstos para el siguiente.

## Ritmo

| Audiencia | Necesita | Formato | Frecuencia | Dueño |
|---|---|---|---|---|
| Patrocinadores | Estado, riesgos, decisiones | Tablero y reunión corta | Semanal | Gerente del proyecto |
| Comité directivo | Avance, problemas, solicitudes de cambio | Reporte y reunión | Cada dos semanas a mensual | Gerente del proyecto |
| Equipo | Tareas, bloqueos | Revisión breve en vivo y notas escritas | Diaria | Líder técnico |
| Interesados | Avance, necesidades de prueba | Boletín o nota | Cada dos semanas | Dueño de producto |

Reemplaza las reuniones de difusión de estado con actualizaciones escritas breves (avances, planes, problemas) y reserva el tiempo en vivo para las decisiones. Quién recibe qué: `references/raci-and-contact-matrix.md`.

## Reglas de redacción

- Empieza con lo que el lector debe decidir o saber; el detalle después.
- La causa antes que el efecto; nombra el rol que decide y la fecha límite.
- Cada número lleva su fuente y fecha; cada sigla se explica la primera vez.
- Reporta rangos en los pronósticos, no una sola fecha (`references/flow-forecasting.md`).
- No escondas un rojo: un rojo tardío cuesta más que uno temprano.

## Cómo saber que funcionó

- Cada reporte abre con el estado, la tendencia y las decisiones necesarias, y cada decisión nombra un rol y una fecha límite.
- Las fechas de la línea base y del pronóstico aparecen juntas, y todo rojo o ámbar tiene una causa y un dueño.
- Los lectores no necesitaron preguntar por la fuente de un número.
