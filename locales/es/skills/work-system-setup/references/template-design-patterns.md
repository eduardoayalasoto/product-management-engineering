# Patrones de diseño de plantillas

Patrones para construir plantillas que la gente llene correctamente: marcadores de posición, secciones condicionales, bloques compartidos, diseño, consistencia, versionado y catalogación.

Úsalo cuando: creas o revisas una plantilla, o una retrospectiva muestra que páginas y elementos llegan incompletos. La lista de plantillas está en `references/templates-library.md`; el ciclo de vida y los responsables en `references/template-governance.md`.

## Proceso de creación

1. Descubre: entrevista a quienes la van a usar.
2. Analiza los documentos existentes para encontrar el patrón que se repite.
3. Diseña la estructura y los marcadores de posición.
4. Constrúyela con los componentes de `references/doc-components.md`.
5. Pruébala con datos de ejemplo y revísala en la vista previa.
6. Escribe instrucciones de uso breves.
7. Publícala en el espacio o carpeta correctos.
8. Verifica la copia desplegada; vuelve a la versión anterior si hay errores.
9. Capacita a los usuarios, observa la adopción, itera.

## Marcadores de posición y variables

| Variable | Propósito | Valor por defecto |
|---|---|---|
| project name | Identificador | "Project name" |
| author | Quien escribe | nombre de un rol |
| date | Fecha de creación o fecha objetivo | YYYY-MM-DD |
| status | Estado del documento | Draft |
| version | Versión de la plantilla o del documento | 1.0 |
| owner | Rol responsable | nombre de un rol |
| reviewers | Participantes de la revisión | nombres de roles |

Reglas: nombres descriptivos en camelCase o con doble llave; siempre un valor por defecto con sentido; agrupa las variables relacionadas; escribe texto de instrucciones que el usuario deba reemplazar; haz que los marcadores de posición se distingan visualmente del contenido real. Las plantillas del plugin usan nombres con doble llave (`references/templates-library.md`).

Para plantillas de elementos de trabajo usa campos: texto para entrada estructurada, listas de opciones para vocabularios controlados, fechas para hitos, campos de persona para responsables, etiquetas para categorías.

## Secciones condicionales

| Patrón | Cómo |
|---|---|
| Por audiencia | Secciones tituladas «Para ingeniería», «Para diseño», «Para negocio», marcadas «eliminar si no aplica» |
| Por tamaño | «Obligatorio para todos», «Obligatorio para trabajo mediano (más de 2 semanas)», «Obligatorio para trabajo grande (más de un mes)»: revisión de arquitectura, revisión de seguridad, plan de reversión, plan de comunicación |
| Profundidad opcional | Detalle plegable para usuarios avanzados |

## Bloques compartidos

| Bloque | Contenido |
|---|---|
| Encabezado | Tabla: autor, estado, creado, última actualización, revisores, aprobador |
| Registro de decisiones | Número, decisión, fecha, quién decidió, justificación |
| Historial de cambios | Versión, fecha, autor, cambio |
| Acciones | `- [ ] tarea, responsable, fecha límite` |

## Componentes por tipo de plantilla

| Plantilla | Uso |
|---|---|
| Notas de reunión | Contenido (reuniones largas), lista de tareas, elementos vinculados, discusión plegable |
| Registro de decisión | Etiqueta de estado, bloque de metadatos, avisos de información y de advertencia, elementos vinculados |
| Plan de proyecto | Cronograma, consulta de elementos para épicas, lista de páginas hijas, gráfica de estado |
| Runbook | Bloques de código, avisos de advertencia para zonas de peligro, solución de problemas plegable, anclas |

## Diseño

Dos columnas: contenido principal (cerca del 60%) y datos laterales (40%: metadatos, enlaces rápidos, estado). Tarjetas para páginas de resumen: tres paneles iguales con título, resumen y enlace.

## Consistencia

- Niveles de encabezado: uno para el título, dos para secciones, tres para subsecciones.
- El mismo significado de avisos en todas partes; los mismos colores de estado.
- El mismo formato de fecha, voz y terminología (mantén un glosario).
- El mismo pie de página o bloque de metadatos en todas las plantillas.

## Versionado

| Cambio | Número | Ejemplo |
|---|---|---|
| Estructural: secciones agregadas o eliminadas | Mayor | 2.0 |
| Contenido o mejores instrucciones | Menor | 1.1 |
| Errata o formato | Parche | 1.0.1 |

Migración: publica la versión nueva junto a la anterior, anúnciala con una guía breve, deja que los documentos nuevos usen la nueva, migra los antiguos solo si sirve, declara obsoleta la anterior a los 90 días y archívala (nunca la elimines).

## Catálogo

Organiza por tipo de documento (reuniones, decisiones, planes, runbooks), equipo, ciclo de vida (planeación, ejecución, revisión, retrospectiva) y frecuencia (única vez, recurrente, según se necesite). Mantén una página índice de plantillas con una descripción y un enlace para cada una, etiqueta las plantillas de forma consistente, pon una sección «Cuándo usarla» en cada una y enlaza un ejemplo de un documento completado.

## Cómo saber que funcionó

- Una plantilla pasa una prueba de llenado por alguien que no la escribió, sin ninguna pregunta sobre qué significa un marcador de posición.
- Cada plantilla muestra responsable, versión y estado en su encabezado y tiene un historial de cambios.
- El índice del catálogo lista cada plantilla con una línea de «cuándo usarla».
