# Derechos de decisión

Propósito: acordar, por tipo de decisión de producto, quién recomienda, quién decide, a quién se consulta y a quién se informa, para que las decisiones ni se atoren ni se rehagan.
Úsalo cuando: la propiedad de las decisiones no esté clara, una decisión siga regresando, se incorpore un equipo o patrocinador nuevo, o antes de una sesión de estrategia.

## Roles
| Letra | Rol | Significado |
|---|---|---|
| **D** | Decide | Una persona; tiene la última palabra; responde por el resultado |
| **R** | Recomienda | Prepara las opciones y una recomendación; pueden ser varias personas |
| **C** | Consultado | Aporta su opinión antes de la decisión; en ambos sentidos |
| **I** | Informado | Se entera después de la decisión; en un solo sentido |
| **V** | Veto (opcional) | Puede bloquear por una razón declarada, como legal, de seguridad o de protección |

Regla: exactamente una D por decisión. Dos D significa que no hay D. Mantén los V poco frecuentes y nómbralos con su razón.

(La variante RACI usa Responsable, Aprobador (Accountable), Consultado, Informado; la forma D/R/C/I de arriba se prefiere para decisiones porque nombra a quien realmente decide.)

## Matriz de decisiones de producto (plantilla)

| Decisión | Producto | Ingeniería | Diseño | Datos | Patrocinador del negocio | Legal o riesgos | Clientes o usuarios |
|---|---|---|---|---|---|---|---|
| Visión y estrategia | R | C | C | C | D | C | I |
| Qué segmento primero | R | C | C | C | D | I | C |
| Objetivos trimestrales | R | C | C | C | D | I | I |
| Orden del roadmap dentro de los objetivos | D | C | C | C | C | I | I |
| Alcance de un lanzamiento | D | R | C | I | I | C | I |
| Enfoque técnico | C | D | C | C | I | V | I |
| Dirección de diseño | C | C | D | I | I | I | C |
| Precios y empaquetado | R | I | I | C | D | C | C |
| Definición de métricas y metas | R | C | I | D | C | I | I |
| Go o no-go de lanzamiento | R | C | C | C | D | V | I |
| Detener o retirar una función | R | C | C | C | D | C | C |
| Excepción a una política o estándar | R | C | I | I | C | D | I |

Adapta las columnas a tu organización; reemplaza los roles por equipos. No nombres a personas en la plantilla; asigna los roles a personas en una lista aparte.

## Procedimiento
1. **Lista las decisiones** que se repiten o se han estancado; usa casos reales del último trimestre.
2. **Ordénalas por reversibilidad e impacto.** Las decisiones irreversibles y de alto impacto reciben derechos explícitos; las reversibles pasan al nivel competente más bajo.
3. **Llena la matriz** en una sesión de trabajo; encuentra cualquier fila con cero o dos D y resuélvela.
4. **Pruébala con ejemplos**: pasa tres decisiones pasadas por la matriz; verifica si habría cambiado o confirmado el resultado.
5. **Acuerda las reglas**: cuánto dura la consulta (un plazo declarado), qué pasa si una parte consultada guarda silencio (se procede), cómo se escala el desacuerdo (a la siguiente D superior, con ambas posturas por escrito).
6. **Publica y registra**: guárdala donde trabaja el equipo; registra las decisiones relevantes con `/pm:records`; revísala cada trimestre o al reorganizar.

## Campos del registro de decisión
Decisión, fecha, D, recomendación y alternativas consideradas, a quién se consultó y sus posturas, razón, reversibilidad, fecha de revisión.

## Escalamiento
Escala cuando D y un V no coincidan, cuando la decisión exceda la autoridad de la D (presupuesto, riesgo) o cuando dos equipos reclamen la D. Escala con un resumen de una página: opciones, recomendación, qué se necesita y para cuándo. Involucra a los patrocinadores mediante `/pm:stakeholders`.

## Errores comunes
- El consenso como opción predeterminada: oculta a la D y vuelve lentas las decisiones.
- Consultar a todos: la C es para quienes su opinión puede cambiar el resultado.
- Informar tarde: I significa avisar con prontitud, no que se enteren por su cuenta.
- Una matriz que se escribe una vez y nunca se usa.

## Cómo saber que funcionó
- Cada fila de decisión tiene exactamente una D, y cualquier V tiene una razón declarada.
- Tres decisiones pasadas reproducidas con la matriz coinciden con lo que el equipo considera hoy el dueño correcto.
- La siguiente decisión en disputa se resuelve señalando la matriz, y se escribe un registro de decisión.
