---
name: work-system-setup
description: "Úsala cuando un proyecto está por empezar a trabajar en sprints y necesita su sistema de trabajo listo, o cuando el tracker, el espacio de documentación, los permisos o las plantillas están desordenados: diseñar estados de flujo con reglas de entrada y salida, tipos de elemento, campos obligatorios, tableros, automatización y dashboards; estructurar un espacio de documentación; definir roles, accesos de mínimo privilegio, alta y baja de contratistas; armar una biblioteca de plantillas; conectar integraciones. Independiente de la herramienta: todo funciona con archivos Markdown simples, y cualquier tracker, herramienta de documentación o sistema de identidad es un adaptador opcional descrito de forma genérica."
---

# Configuración del sistema de trabajo

Un equipo avanza más rápido cuando el tracker, los documentos, los accesos y las plantillas están listos antes del primer sprint. Esta skill los deja configurados sin depender de ninguna plataforma: el valor por defecto son archivos Markdown simples, y una herramienta es un adaptador encima.

## Roles en la configuración

Una persona puede tener varios roles.

| Rol | Hace |
|---|---|
| Experto en tracker | Flujo de trabajo, tipos de elemento, campos, tablero, automatización, dashboards |
| Experto en documentación | Estructura del espacio, nomenclatura, enlaces al tracker |
| Administrador de accesos | Grupos, alta, baja, lista de verificación de identidad |
| Autor de plantillas | Biblioteca de plantillas, desplegada y probada |
| Líder del proyecto | Entrega el traspaso, aprueba, recibe la confirmación de «sistema listo» |

## Flujo

1. Recibe el traspaso (`assets/handoff-package.md`): alcance, equipo, cadencia.
2. Primero los accesos, para que la gente pueda trabajar (`references/access-and-permissions.md`).
3. Tracker (`references/tracker-design.md`) y espacio de documentación (`references/documentation-space.md`) en paralelo.
4. Plantillas (`references/templates-library.md`) cuando ambos ya existan.
5. Integraciones y una prueba de ensayo (`references/setup-checklist.md`).
6. Traspaso a quien conduce los sprints (`/pm:cadence`).

Antes de construir, revisa el diseño con los scripts de `scripts/` (`references/scripts.md`): flujo de trabajo, árbol del espacio, esquema de permisos. Después del primer trimestre, audita el contenido y los permisos y revisa las plantillas (`references/doc-content-governance.md`, `references/permission-schemes.md`, `references/template-governance.md`).

Cada paso termina con una confirmación breve, «listo», que nombra qué se hizo y dónde.

## Reglas

- Los archivos son la fuente de verdad, salvo que el equipo nombre una herramienta como sistema de registro; nunca mantengas dos copias en competencia (`references/adapters.md`).
- Mínimo privilegio, grupos y no individuos, fechas de término para los contratistas.
- Nunca escribas secretos ni datos personales en tickets o páginas.
- Las escrituras en una herramienta compartida necesitan la aprobación del usuario; los borradores se quedan como borradores.
- No nombres a un proveedor en los documentos del proyecto; di «tu tracker», «tu espacio de documentación».

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/setup-checklist.md` | Ejecutas la configuración completa en orden, con una prueba de ensayo |
| `references/tracker-design.md` | Diseñas estados, tipos, campos, tablero, automatización, dashboards |
| `references/documentation-space.md` | Estructuras páginas, nomenclatura, responsables y enlaces al tracker |
| `references/access-and-permissions.md` | Roles, grupos, alta, baja, lista de verificación de identidad, revisión |
| `references/templates-library.md` | Eliges, despliegas y mantienes plantillas |
| `references/adapters.md` | Asignas cada operación genérica a una herramienta, o a archivos simples |
| `references/workflow-patterns.md` | Reglas de la máquina de estados: transiciones, condiciones, validadores, posacciones |
| `references/fields-and-forms.md` | Tipos de elemento de trabajo, campos, formularios, vínculos, niveles de privacidad, creación de proyectos |
| `references/automation-rules.md` | Estructura de disparador, condición y acción, valores dinámicos, seguridad |
| `references/automation-recipes.md` | Recetas de reglas listas, por propósito |
| `references/filter-expressions.md` | Sintaxis neutral de filtros, funciones, rendimiento, cambios masivos |
| `references/filter-examples.md` | Filtros por pregunta, reportes y filtros guardados |
| `references/boards-and-dashboards.md` | Columnas del tablero, límites, catálogo de dashboards, reportes iniciales |
| `references/doc-space-architecture.md` | Patrones de espacio, árbol de páginas, etiquetas, enlaces, archivo, escala |
| `references/doc-components.md` | Componentes de documentación reutilizables con alternativas en Markdown simple |
| `references/doc-content-governance.md` | Salud del contenido, ciclos de revisión, auditoría |
| `references/template-design-patterns.md` | Marcadores de posición, secciones, bloques compartidos, versionado, catálogo |
| `references/template-governance.md` | Responsables de plantillas, aprobación, obsolescencia, umbrales de uso |
| `references/user-lifecycle.md` | Alta, plantillas por rol, ventanas de baja, revisión de accesos |
| `references/permission-schemes.md` | Roles, catálogo de permisos, documento del esquema, reglas de auditoría |
| `references/security-hardening.md` | Inicio de sesión, tokens, bitácora de auditoría, datos, dispositivos, aplicaciones, calendario |
| `references/admin-operations.md` | Grupos, inicio de sesión único, aplicaciones, rendimiento, recuperación, incidentes |
| `references/scripts.md` | Seis verificadores y generadores sin conexión y cómo ejecutarlos |
| `assets/user-story.md`, `assets/bug-report.md`, `assets/spike.md` | Plantillas de elementos |
| `assets/sprint-planning.md`, `assets/sprint-retrospective.md` | Plantillas de páginas de sprint |
| `assets/technical-design-doc.md`, `assets/api-integration-guide.md` | Plantillas de páginas técnicas |
| `assets/meeting-notes.md`, `assets/handoff-package.md` | Plantillas de reunión y de traspaso |
| `assets/impediment-register.md`, `assets/sprint-register.md` | Registros vivos de bloqueos y sprints |
| `assets/epic.md`, `assets/requirements-document.md` | Plantillas de grupo de historias y de requisitos |
| `assets/decision-record.md`, `assets/runbook.md`, `assets/project-kickoff.md`, `assets/how-to-guide.md`, `assets/status-report.md` | Más plantillas de páginas |
| `assets/samples/` | Entradas de ejemplo para los scripts y un documento de esquema de permisos |

## Skills relacionadas

`/pm:cadence` para planeación de sprint, daily y retrospectiva, `/pm:analytics` para métricas de entrega, `/pm:access-control` para el diseño de accesos a nivel de producto, `/pm:records` para registros y decisiones, `/pm:start` para el acta que alimenta el traspaso.

## Cómo saber que funcionó

- Un elemento de ejemplo recorre todos los estados del flujo y un impedimento de ejemplo se registra y se cierra sin soluciones improvisadas, o, con un tracker en archivos simples, las reglas de estados y la plantilla del registro de impedimentos están en su lugar.
- Cada persona del equipo tiene el grupo correcto, y los contratistas tienen fecha de término.
- El sistema de registro se nombra una sola vez, y la primera planeación de sprint no necesita más configuración.
