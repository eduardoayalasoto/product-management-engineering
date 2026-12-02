# Convención de nombres

Una sola convención para carpetas y archivos, de modo que los nombres se ordenen, se enlacen y se lean igual en todas partes. Úsala cuando: nombras algo, o una auditoría marca un nombre.

## Carpetas

`<NN>-<slug>` para lugares y categorías, `<NN.NN>-<slug>` para carpetas con ID. El slug va en minúsculas, palabras unidas con guiones, sin acentos, sin espacios, sin fechas ni versiones. Di qué trabajo es: `riesgos-y-dependencias`, no `cosas` ni `docs-equipo`.

## Archivos

Patrón: `<tipo>-<tema>` o `<fecha>-<tipo>-<tema>`, todo en minúsculas, con guiones, sin espacios ni acentos, solo ASCII.

| Documento | Patrón | Ejemplo |
|---|---|---|
| Nota de reunión | `YYYY-MM-DD-meeting-<tema>` | `2026-12-02-meeting-sprint-review.md` |
| Decisión | `decision-<NNN>-<tema>` | `decision-014-proveedor-de-pagos.md` |
| Reporte | `YYYY-MM-DD-report-<tipo>` | `2026-12-04-report-weekly.md` |
| Página de sprint | `sprint-<NN>-planning`, `sprint-<NN>-retrospective` | `sprint-07-planning.md` |
| Especificación o diseño | `design-<tema>`, `spec-<tema>` | `design-flujo-de-pago.md` |
| Guía de interfaz | `guide-<integracion>` | `guide-api-de-pagos.md` |
| Registro | `<tipo>` | `risks.md` |

## Fechas y versiones

- Las fechas son ISO: `2026-12-02`. Van primero para que los archivos se ordenen por tiempo.
- Un documento vivo conserva un solo nombre; su historia está en el control de versiones o en una línea de cambios dentro del documento. No nombres archivos `final`, `final2` ni `nuevo`.
- Un documento que deba conservar versiones lado a lado termina en `-v02`, con dos dígitos.

## Palabras que se evitan en los nombres

Nombres de personas, `varios`, `otros`, `temp`, `viejo`, `copia`, nombres de herramientas. La persona va en la columna de responsable del índice.

## Idioma

Los nombres de carpetas y archivos siguen el idioma del producto (el idioma del perfil); se omiten los acentos (`planeacion`, `descripcion`). El título dentro de un archivo sí puede llevar acentos.

## Cómo saber que funcionó

- `audit` no reporta errores de nombres.
- Ordenar una carpeta por nombre ordena las reuniones y los reportes por fecha.
- Nadie tiene que abrir un archivo para saber qué tipo de documento es.
