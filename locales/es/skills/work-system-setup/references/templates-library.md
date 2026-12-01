# Biblioteca de plantillas

Mantén un conjunto pequeño de plantillas para que cada elemento y cada página empiecen con la misma forma.
Úsala cuando: configuras un proyecto, o una retrospectiva muestra que los elementos llegan incompletos.

## Biblioteca

| Plantilla | Archivo | La usa | Se guarda como |
|---|---|---|---|
| Historia de usuario | `assets/user-story.md` | Producto, equipo | Plantilla de elemento |
| Reporte de error | `assets/bug-report.md` | Cualquiera | Plantilla de elemento |
| Spike | `assets/spike.md` | Equipo | Plantilla de elemento |
| Planeación del sprint | `assets/sprint-planning.md` | Facilitador del sprint | Plantilla de página |
| Retrospectiva del sprint | `assets/sprint-retrospective.md` | Facilitador del sprint | Plantilla de página |
| Diseño técnico | `assets/technical-design-doc.md` | Líder técnico | Plantilla de página |
| Guía de integración | `assets/api-integration-guide.md` | Líder técnico | Plantilla de página |
| Notas de reunión | `assets/meeting-notes.md` | Facilitador | Plantilla de página |
| Paquete de traspaso | `assets/handoff-package.md` | Líder del proyecto | Plantilla de página |
| Registro de impedimentos | `assets/impediment-register.md` | Facilitador del sprint | Un archivo vivo |
| Registro de sprints | `assets/sprint-register.md` | Facilitador del sprint | Un archivo vivo |
| Épica | `assets/epic.md` | Producto | Plantilla de elemento |
| Documento de requisitos | `assets/requirements-document.md` | Producto | Plantilla de página |
| Registro de decisión | `assets/decision-record.md` | Responsable de la decisión | Plantilla de página |
| Runbook | `assets/runbook.md` | Líder técnico | Plantilla de página |
| Arranque del proyecto | `assets/project-kickoff.md` | Líder del proyecto | Plantilla de página |
| Guía práctica | `assets/how-to-guide.md` | Cualquiera | Plantilla de página |
| Reporte de estado | `assets/status-report.md` | Líder del proyecto | Plantilla de página |

Los patrones de diseño están en `references/template-design-patterns.md`, la responsabilidad y el ciclo de vida en `references/template-governance.md`, y `scripts/template_scaffolder.py` crea un archivo nuevo con el encabezado estándar.

## Reglas

- Los marcadores de posición son `{{PROJECT_NAME}}` y `{{DATE}}`; llénalos al crear. Las plantillas conservan sus `{{PLACEHOLDERS}}` a propósito; el generador de estructura los llena al copiarlas a un proyecto.
- Un responsable por plantilla; anota los cambios de versión en el encabezado.
- Cambia una plantilla solo después de que una retrospectiva o revisión muestre un vacío repetido (`/pm:cadence`).
- Los elementos ya creados no se reescriben cuando cambia una plantilla.
- Menos campos es mejor que más: quita un campo que nadie lee.

## Despliegue

Con un tracker o una herramienta de documentación, carga cada plantilla en el proyecto y pruébala creando un elemento. Sin ellos, copia los archivos a `templates/` y crea los elementos nuevos copiando.

## Cómo saber que funcionó

- Cada tipo de elemento y de página tiene exactamente una plantilla, con un responsable.
- Un elemento de ejemplo creado a partir de cada plantilla pasa la definición de listo.
- Los cambios de plantilla se rastrean hasta una acción de retrospectiva.
