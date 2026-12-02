---
name: start
description: "Punto de entrada del plugin pm, que se invoca como /pm:start. Úsala al abrir la semana, al preguntar '¿dónde estamos y qué sigue?', al arrancar un producto, al preparar un reporte o un lanzamiento, o cuando no tengas claro qué skill de pm aplica. Resuelve el perfil del proyecto, lee los registros (riesgos, dependencias, decisiones, plan, notas de reunión), diagnostica la etapa y la compuerta del producto, lista las siguientes acciones y los riesgos que se acercan, y enruta a las skills especialistas (risks, dependencies, cadence, discovery, definition, stakeholders, client-governance, quality-launch, measure-operate, records, capacity-changes, profile-setup). El modo por defecto es diagnosticar y proponer: nada se escribe, se envía ni se publica sin tu aprobación."
argument-hint: "<optional mode: diagnose | today | setup | planning | daily | review | weekly | retro | handover | risks | dependencies | launch>"
---

# Start: punto de entrada de la gestión de producto

Una sola invocación responde tres preguntas: **dónde estamos, qué sigue y qué viene hacia nosotros**. La colección de skills es agnóstica del producto. Lo que es específico de un proyecto vive en su **perfil**, no en las skills.

## Cómo se invoca

```
/pm:start                  diagnóstico completo (modo por defecto)
/pm:start today            el PM pregunta qué quieres hacer hoy, o propone hasta tres elementos
/pm:start planning         corre el planning semanal (pasa el control a /pm:cadence)
/pm:start risks            revisa el registro de riesgos (pasa el control a /pm:risks)
/pm:start setup            entrevista y crea el perfil del proyecto (/pm:profile-setup)
```

**Modo por defecto: diagnosticar y proponer.** Lee el estado real, entrega el diagnóstico y una lista de cambios propuestos a archivos. **Nada se escribe, se envía ni se publica sin la aprobación del usuario.** Tras la aprobación, aplica solo lo aprobado.

## Primer paso de cada invocación

1. **Resuelve el perfil.** El perfil del proyecto vive en `<project>/.pm/profile.json` (rutas, etapa, hitos, calendario, límites) y `<project>/.pm/profile.md` (reglas específicas del proyecto). Si ambos faltan, corre `/pm:profile-setup` antes que cualquier otra cosa.
2. **Cárgalo.** Donde el perfil y una skill difieren, **gana el perfil**. Su `current_stage`, `milestones` y `calendar` son un punto de partida, no la verdad: verifícalos.
3. **Lee los registros de la mejor manera.** Si el servidor MCP `pm-registry` del plugin está disponible, usa sus herramientas:

| Herramienta | Uso |
|---|---|
| `pm_diagnose` | Vencidos, por vencer, filas incompletas, ceremonias faltantes, índices desactualizados |
| `registry_list` / `registry_add` / `registry_update` | Leer y cambiar filas en riesgos, dependencias, supuestos, cambios, decisiones |
| `meetings_scan` / `meetings_read` / `meetings_log` | Buscar, leer y registrar notas de reuniones |
| `progress_read` / `matrix_read` | Tableros de avance y matriz de entregables |
| `weekly_data` | Datos para redactar el reporte semanal |

   Si el servidor no está disponible, lee directamente los archivos Markdown nombrados en `paths`. Si una fuente no se puede leer, dilo en el diagnóstico y continúa con el resto. Nunca llenes vacíos de memoria.
4. **Sigue el modo solicitado.** Sin argumento, corre `references/diagnostic-mode.md`.

## Mapa de skills

| Si el usuario... | Ve a |
|---|---|
| Pide el diagnóstico, "¿qué sigue?" | `references/diagnostic-mode.md` (esta skill) |
| Pregunta "¿qué hago hoy?" o abre una sesión de trabajo | `references/today-mode.md` (esta skill) |
| Pregunta por la etapa del producto o los criterios para avanzar | `references/product-lifecycle.md` (esta skill) |
| Pregunta cómo debe comportarse la IA en este trabajo | `references/ai-collaboration.md` (esta skill) |
| Pide un flujo encadenado de varias skills con una salida definida | `references/workflows.md` (18 flujos, cada uno en `references/workflow-<name>.md`) |
| Explora un problema, valida supuestos, compara opciones estratégicas | `/pm:discovery` |
| Define alcance, éxito, historias, metas, hitos, prioriza | `/pm:definition` |
| Corre planning, daily, review, weekly, retro o handover | `/pm:cadence` |
| Registra, califica, anticipa o mitiga un riesgo; pre-mortem | `/pm:risks` |
| Da seguimiento a algo que otro equipo debe entregar | `/pm:dependencies` |
| Mapea interesados, planea la comunicación, redacta el reporte | `/pm:stakeholders` |
| Trata con revisiones del cliente, permisos, horas, tickets, lineamientos | `/pm:client-governance` |
| Valida un entregable, prepara una aprobación o un lanzamiento | `/pm:quality-launch` |
| Define métricas, adopción o qué pasa después del lanzamiento | `/pm:measure-operate` |
| Actualiza la fuente única de verdad, el registro de decisiones, el log de trabajo, las versiones | `/pm:records` |
| Maneja capacidad, días festivos, supuestos o cambios de alcance | `/pm:capacity-changes` |
| Crea o ajusta un perfil | `/pm:profile-setup` |
| Define o revisa estrategia de producto, visión, modelo de negocio, precios, propuesta de valor | `/pm:strategy` |
| Investiga usuarios, segmentos, competidores o tamaño de mercado | `/pm:market-research` |
| Planea posicionamiento, lanzamiento, canales, crecimiento, retención | `/pm:go-to-market` |
| Analiza métricas, cohortes, experimentos, o escribe una especificación de métrica | `/pm:analytics` |
| Hace el brief y revisa trabajo delegado a personas o agentes de IA | `/pm:delegation` |
| Necesita las skills o los mensajes en otro idioma, o que se revise una traducción | `/pm:localization` |
| Quiere que todo el trabajo se conduzca y se audite: qué skills correr, en qué orden, cerradas contra sus criterios | `/pm:orchestration` y el agente `pm-orchestrator` |
| Planea y controla un proyecto de punta a punta: ciclo de vida, compuertas, acta de constitución, RACI, cronograma, portafolio, salud | `/pm:project-management` |
| Conduce Scrum: roles, eventos, artefactos, estimación, velocidad, formatos de retro, salud del equipo | `/pm:scrum` |
| Da seguimiento al presupuesto: planeado, comprometido, gastado, pronóstico, variación, valor ganado | `/pm:budget` |
| Crea, audita u ordena las carpetas del producto; pregunta dónde va algo o cómo nombrarlo | `/pm:folders` |
| Configura el sistema de trabajo: diseño del gestor, espacio de documentación, accesos, plantillas, adaptadores | `/pm:work-system-setup` |
| Especifica, revisa o audita pantallas e interfaz | `/pm:ui-design` |
| Escribe reportes, PRDs o actualizaciones para que se lean como escritos por una persona | `/pm:writing` |
| Redacta o revisa avisos de privacidad, términos y cookies contra lo que hace el producto | `/pm:legal-privacy` |
| Define ambientes, preparación para producción (datos, identidad, correo) y el ciclo de vida continuo del producto | `/pm:app-lifecycle` |
| Especifica quién puede ver y hacer qué: roles, permisos, aislamiento de tenants | `/pm:access-control` |
| Agrega agentes de IA dentro del producto (herramientas, límites, paso de confirmación, ficha del agente) | `/pm:ai-in-product` |
| Expone el producto a agentes de IA mediante un servidor MCP | `/pm:product-mcp` |
| Quiere un flujo de punta a punta (descubrir, estrategia, PRD, roadmap, sprint, lanzamiento, métricas) | `references/workflows.md` (esta skill) |
| Quiere ver todo el plugin correr en un proyecto real, fase por fase | `references/scenario-walkthrough.md` (esta skill) |

## Reglas que nunca cambian

1. **Reglas de evidencia.** Un estatus que contradice el código, el archivo o la nota de la reunión es solo una afirmación; verifícalo antes de repetirlo. Cada hallazgo lleva su nivel de evidencia (ver `/pm:records`).
2. **Nada se envía por sí solo.** Correos, mensajes, tickets, cambios en herramientas compartidas y publicaciones quedan como borradores para el usuario.
3. **Entrevista antes de inventar.** Si falta un dato clave (responsable, fecha, criterio), pregunta o escribe `[pending: confirm with <role>]`. Nunca inventes responsables, fechas ni cifras.
4. **Un registro por tema.** Riesgos, dependencias, supuestos, decisiones y cambios tienen cada uno un documento vivo. Antes de crear un archivo, busca dónde pertenece el contenido.
5. **El log de trabajo solo se agrega al final.** Añade entradas; no edites las anteriores.
6. **Causa antes que impacto**, en riesgos, bloqueos y reportes.
7. **Todo lo derivado se regenera.** Si el plan o un registro cambia, actualiza las piezas que lo repiten (`/pm:records`, propagación).
8. **Los límites del perfil pertenecen al usuario.** Las rutas escribibles (`limits.writable_paths`), las herramientas prohibidas y las reglas de voz no se relajan a menos que se pida.

## Escala del producto

Los productos pequeños (menos de cuatro semanas, una o dos personas) pueden usar solo el ciclo de vida, los riesgos, las dependencias, las decisiones y la fuente única de verdad. Los medianos suman la cadencia semanal y los interesados. Los grandes o de cara al cliente usan todas las skills. Ver `references/product-lifecycle.md`.

## Cómo saber que funcionó

- El diagnóstico muestra la etapa, como máximo cinco acciones cada una con un responsable por rol y una fecha, los reportes por entregar y lo que se aproxima, y cada línea cita su fuente.
- Ninguna fecha, responsable ni cifra aparece sin una fuente o una marca de pendiente.
- Las filas abiertas en los registros de riesgos y dependencias tienen responsable, fecha de revisión y una mitigación o plan; `pm_diagnose` (o una lectura manual) no reporta filas incompletas.
- Un cambio de plan deja actualizadas las piezas derivadas y el índice correspondiente.
