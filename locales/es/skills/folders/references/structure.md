# Estructura: qué va dónde

Cómo decidir dónde vive algo. Úsalo cuando: creas la carpeta de un producto, agregas una iniciativa o alguien pregunta "¿dónde pongo esto?".

## Por qué esta forma

| Idea | Fuente | Qué te da |
|---|---|---|
| Organizar por accionabilidad y ciclo de vida: Proyectos, Áreas, Recursos, Archivo | Método PARA | Un proyecto pasa al archivo cuando cierra; nada se pierde y nada estorba |
| Áreas, categorías e IDs numerados, máximo diez por nivel, un índice maestro | Johnny.Decimal | Cualquier carpeta se cita con un ID corto y estable |
| La estructura dice qué trabajo es, no qué herramientas se usaron | Screaming architecture | Quien llega lee los nombres y entiende el producto |

## Los cuatro lugares

| Lugar | Prueba | Ejemplos |
|---|---|---|
| `10-proyectos` | Tiene un resultado y una fecha de cierre | Un lanzamiento, una migración, una ronda de descubrimiento, una integración |
| `20-areas` | Estándar continuo que mantener, sin fecha de cierre | Gobierno (registros, RACI), presupuesto, operación y soporte, interesados |
| `30-recursos` | Referencia que reutilizas, no trabajo en curso | Plantillas, investigación de mercado, glosario, guía de voz |
| `90-archivo` | Cerrado, solo lectura | Iniciativas terminadas, áreas retiradas |

`00-inbox` es una sala de espera, no un lugar para vivir. Lo que siga sin clasificar tras siete días se archiva en su carpeta o se borra (primero como propuesta).

Un "proyecto" sin fecha de cierre es un área. Una meta como "mejorar en X" no es un proyecto.

## Dentro de una iniciativa

Cada iniciativa `1N-<nombre>` tiene ocho carpetas con ID y números fijos, de modo que el mismo ID significa lo mismo en todas las iniciativas.

| ID | Carpeta | Contiene | Skill |
|---|---|---|---|
| `1N.01` | descubrimiento | Entrevistas, planteamiento del problema, supuestos | `/pm:discovery` |
| `1N.02` | definicion | Alcance, criterios de éxito, historias, hitos | `/pm:definition` |
| `1N.03` | planeacion | Plan, planeación semanal y de sprint | `/pm:cadence` |
| `1N.04` | riesgos-y-dependencias | Registros de riesgos y dependencias | `/pm:risks`, `/pm:dependencies` |
| `1N.05` | reuniones | Notas de reunión con fecha | `/pm:records` |
| `1N.06` | decisiones | Bitácora de decisiones, registro de cambios | `/pm:records` |
| `1N.07` | calidad-y-lanzamiento | QA, aprobaciones, checklist de lanzamiento | `/pm:quality-launch` |
| `1N.08` | reportes | Reportes semanales y ejecutivos | `/pm:writing` |

Agrega más IDs desde el `.09` con `next-id`. Quita una carpeta sin usar solo si nunca tuvo contenido.

Las áreas guardan lo continuo: `21-gobierno` (registros compartidos por todas las iniciativas y la RACI; `.pm/` se queda en la raíz del producto), `22-presupuesto`, `23-operacion-y-soporte`, `24-interesados`.

## Límites que lo mantienen legible

- Máximo 9 iniciativas y 9 categorías por área (IDs `11` a `19`). Si se llena, archiva o divide el producto.
- Máximo 99 IDs por categoría.
- Profundidad: producto / lugar / categoría / ID / archivo. Cuatro niveles bajo el producto.

## Agregar una iniciativa

1. `next-id --area 10` da el número. 2. Crea las ocho carpetas con ID. 3. Agrega cada fila a `INDEX.md`. 4. Registra el responsable.

## Equivalencia con el scaffold

`scripts/scaffold.py` crea la estructura plana anterior (`registers/`, `meetings/`, `ceremonies/`). Consérvala en productos pequeños, o adopta este estándar moviendo: `registers/` a `21-gobierno` o al `04` de la iniciativa, `meetings/` al `05`, `ceremonies/` al `03`, `archive/` a `90-`. Los movimientos se proponen, se listan y se aprueban primero, y las `paths` del perfil se actualizan al mismo tiempo.

## Cómo saber que funcionó

- Cada carpeta del producto responde "¿es trabajo con fecha de cierre, una responsabilidad permanente, referencia o algo cerrado?" con exactamente un lugar.
- El mismo sufijo de ID (`.04`, `.06`) significa el mismo tipo de contenido en todas las iniciativas.
- Ninguna carpeta se llama como un tipo de archivo ni como una persona.
