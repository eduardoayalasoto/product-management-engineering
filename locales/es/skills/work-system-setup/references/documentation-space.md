# Espacio de documentación

Dale al proyecto un solo lugar donde vivan los documentos, con estructura, nomenclatura y responsables predecibles.
Úsalo cuando: arranca un proyecto, las páginas son difíciles de encontrar, o los documentos y los elementos del tracker no coinciden.

## Estructura

| Sección | Contiene | Responsable |
|---|---|---|
| Resumen | Objetivo, alcance, equipo, roles, enlaces, estado actual | Líder del proyecto |
| Especificaciones | Especificaciones de producto, diseños técnicos | Autor de la especificación |
| Interfaces | Guías de integración e interfaces | Líder técnico |
| Notas de reunión | Una página por reunión, con fecha | Facilitador |
| Sprints | Página de planeación y retrospectiva de cada sprint | Facilitador del sprint |
| Decisiones | Una entrada por decisión (`/pm:records`) | Responsable de la decisión |
| Reportes | Reportes semanales y ejecutivos | Líder del proyecto |
| Archivo | Material cerrado, solo lectura | Líder del proyecto |

## Nomenclatura

`YYYY-MM-DD-topic` para páginas con fecha (reuniones, reportes); `sprint-NN-planning`, `sprint-NN-retrospective`; `design-<topic>`; `guide-<integration>`. Minúsculas, guiones, sin espacios.

## Responsabilidad

Cada página tiene un responsable y una fecha de última revisión en el encabezado. Las páginas sin responsable pasan al líder del proyecto. Revisa las páginas vivas en cada hito.

## Vínculos con el tracker

- Cada elemento del tracker enlaza a su especificación; cada especificación lista sus elementos por id.
- Las páginas de planeación y retrospectiva listan ids de elementos, nunca copias del texto de los elementos.
- Las acciones de las reuniones llevan el id del tracker una vez creadas.
- El resumen muestra el sprint actual y enlaza a su tablero.

## Plantillas

Crea las páginas a partir de las plantillas de `assets/`; consulta `references/templates-library.md`.

## Permisos

Lectura para los interesados, edición para el equipo, administración solo para el líder del proyecto. Consulta `references/access-and-permissions.md`.

## Versión con archivos simples

Una carpeta `docs/` que refleja las secciones anteriores, con un archivo índice que lista las páginas vigentes y sus responsables.

## Cómo saber que funcionó

- Un miembro nuevo encuentra el plan del sprint vigente, la última decisión y el último reporte en menos de dos minutos.
- Cada página muestra responsable y fecha de última revisión.
- Cada especificación y sus elementos se enlazan en ambos sentidos.
