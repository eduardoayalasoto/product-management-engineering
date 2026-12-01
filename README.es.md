# Product Management Engineering

*English: [README.md](README.md)*

> **Idiomas.** El inglés (`skills/`) es la fuente. El español vive en `locales/es/` y cubre todas las skills. Cualquier otro idioma es una carpeta en `locales/` y no requiere cambiar código: ver `/pm:localization`.

Un plugin de Claude Code (`pm`) que lleva la gestión de producto de la idea a la operación, para cualquier producto, equipo o cliente. Un comando, `/pm:start`, te dice **en qué punto está el producto, qué sigue y qué se te viene encima**. Treinta y una skills cubren el resto, y un servidor MCP lee tus registros, reuniones y tableros para que las respuestas se apoyen en archivos y no en la memoria.

No depende de una empresa, una herramienta ni una persona. Lo propio de cada proyecto vive en un **perfil** pequeño dentro de ese proyecto.

## Qué incluye

| Skill | Sirve para |
|---|---|
| `/pm:start` | Diagnosticar la etapa, listar acciones siguientes, reportes que tocan y lo que se acerca; enrutar a las demás |
| `/pm:discovery` | Entrevistas, árbol de oportunidades, supuestos, opciones estratégicas, red team |
| `/pm:definition` | Alcance, criterios de éxito, historias, «Listo cuando», hitos, priorización, roadmap por resultado |
| `/pm:cadence` | Planning, daily, review, reporte semanal con semáforo, retro, handover |
| `/pm:risks` | Registro de riesgos, puntaje (P × I), señales tempranas, alertas con cuenta regresiva, pre-mortem, escalamiento |
| `/pm:dependencies` | Lo que otros equipos te deben: compromisos, fecha original, movimientos, escalamiento |
| `/pm:stakeholders` | Mapa poder × interés, preparación de entrevistas, plan de comunicación, reporte ejecutivo |
| `/pm:client-governance` | Reglas de un cliente u organización anfitriona: estándares, revisiones, horas, accesos, aprobaciones |
| `/pm:quality-launch` | Auditoría de intención contra implementación, checklist, aprobaciones, compuerta de lanzamiento |
| `/pm:measure-operate` | Métrica guía, adopción, soporte, incidentes, transferencia a operación |
| `/pm:records` | Maestro (SSOT), registros vivos, niveles de evidencia, versiones, propagación de cambios |
| `/pm:capacity-changes` | Disponibilidad y calendario, supuestos, control de cambios, contradicciones, deuda de decisión |
| `/pm:profile-setup` | Entrevista que crea el perfil del proyecto |
| `/pm:strategy` | Visión, estrategia, propuesta de valor y curva de valor, modelo de negocio y canvases, precios, análisis de situación, sesión de estrategia, derechos de decisión |
| `/pm:market-research` | Competidores, segmentos, personas, mapas de recorrido, tamaño de mercado, encuestas, sentimiento, síntesis de investigación, voz del cliente |
| `/pm:go-to-market` | Segmento de entrada y cliente ideal, posicionamiento, casa de mensajes, plan y métricas de lanzamiento, canales, ciclos de crecimiento, activación y retención, battlecards |
| `/pm:analytics` | Tableros de métricas, cohortes, pruebas A/B, diseño de experimentos, métricas SaaS, investigación de uso, SQL, definición de métricas |
| `/pm:delegation` | Instruir y revisar trabajo delegado a personas o a agentes de IA; instrucciones del proyecto; salvaguardas para acciones riesgosas |
| `/pm:ui-design` | Especificar, revisar y auditar pantallas: método del kit, controles y contenido, listas de verificación, endurecimiento |
| `/pm:writing` | Reportes, PRD y actualizaciones que se lean escritos por una persona: señales que quitar y géneros de PM |
| `/pm:legal-privacy` | Privacidad, términos y cookies coherentes con lo que hace el producto (apoyo de redacción, no asesoría legal) |
| `/pm:app-lifecycle` | Ambientes, preparación para producción de datos, identidad y correo, cambios, respaldos y recuperación |
| `/pm:access-control` | Roles, permisos, derechos por plan, aislamiento entre organizaciones, clases de amenaza, documentos y pruebas de permisos |
| `/pm:ai-in-product` | Agentes de IA dentro de un producto: ficha del agente, frontera de herramientas, límites y paso de confirmación |
| `/pm:product-mcp` | Exponer un producto a agentes de IA mediante un servidor: herramientas, superficie anónima, distribución, revisión de plataformas |
| `/pm:project-management` | Ciclo de vida del proyecto con puertas e hitos, acta, WBS y ruta crítica, RAID, **matriz RACI y directorio de contactos**, KPI de portafolio, caso de negocio, revisiones de salud, pronóstico de flujo, el ciclo de PM, gobierno cuando contribuyen agentes |
| `/pm:scrum` | Teoría de Scrum, roles, cada evento, artefactos, estimación, pronóstico de velocidad, formatos de retro, dinámica y salud del equipo, oficio del product owner |
| `/pm:budget` | Planeado, comprometido, gastado y pronóstico por fase, variación, gasto contra calendario, valor ganado simple, presupuesto en el reporte ejecutivo |
| `/pm:work-system-setup` | Flujo y campos del gestor de tareas, reglas de automatización, filtros, tableros, espacio de documentación, accesos y permisos, plantillas, gobierno; funciona con archivos y con adaptadores opcionales |
| `/pm:orchestration` | Tu PM y auditor: una fila de ejecución que decide qué skill invocar y en qué orden, cierra cada elemento contra los criterios de cierre de esa skill y audita el cumplimiento |
| `/pm:localization` | Skills y mensajes en cualquier idioma: carpetas por idioma, glosario, traducción por lotes, verificaciones e instalación de una carpeta de skills localizada |

El agente `pm-operator` lleva la rutina completa. `/pm:start` incluye además **18 flujos de punta a punta** (descubrir, investigar usuarios, estrategia, escribir un PRD, planear un roadmap, sprint, planear un lanzamiento, configurar métricas, pre-mortem y más) que encadenan estas skills con un resultado definido; ver `skills/start/references/workflows.md`.

Cada skill guarda su detalle en `references/` (unos 370 archivos de método, 44 scripts probados y 38 plantillas: árbol de oportunidades, PRD, OKR, priorización, pre-mortem, compuerta de lanzamiento, retrospectivas, fin de vida y más), así solo se carga lo que necesitas.

## Instalación

```bash
claude plugin marketplace add eduardoayalasoto/product-management-engineering
claude plugin install pm@product-management-engineering
```

Con una copia local: `claude plugin marketplace add ./product-management-engineering`.

El servidor MCP necesita Python 3.9 o superior y nada más. Si `python` no está en el path, cambia `command` en `.mcp.json` a `python3`.

## Inicio rápido

1. En la carpeta de tu producto, corre `/pm:profile-setup` (o `python scripts/scaffold.py "Mi Producto" --dest .` para una carpeta nueva). Crea `.pm/profile.json` y `.pm/profile.md`.
2. Corre `/pm:start`. Recibes un diagnóstico con formato fijo: etapa y puerta, hasta cinco acciones con dueño y fecha, reportes que tocan, lo que se acerca, contradicciones, preguntas abiertas y los cambios de archivos que propone.
3. Aprueba lo que quieras aplicar. Nada se escribe, envía ni publica sin tu visto bueno.

Para probarlo sin configurar nada: `examples/acme-orders` es un proyecto ficticio.

```bash
python scripts/pm_diagnose.py --root examples/acme-orders --today 2026-03-04
```

## Servidor MCP `pm-registry`

Solo biblioteca estándar; habla MCP por stdio. La raíz es `PM_PROJECT_ROOT`, el argumento `root` o la carpeta actual.

| Herramienta | Hace | Escribe |
|---|---|---|
| `pm_diagnose` | Vencidos, lo que se acerca, escalamientos, riesgos críticos, dependencias recurrentes, hitos, calendario, ceremonias, filas incompletas | no |
| `registry_list` | Filas del registro de riesgos, dependencias, supuestos o cambios, con filtros | no |
| `registry_add` / `registry_update` | Agrega una fila o cambia una por id. El puntaje es P × I; cambiar la fecha comprometida de una dependencia suma un movimiento y conserva la fecha original | vista previa y luego `confirm: true` |
| `log_append` | Agrega una entrada con fecha al registro de decisiones o al SSOT (las anteriores no se editan) | vista previa y luego `confirm: true` |
| `meetings_scan` / `meetings_read` / `meetings_log` | Encuentra notas recientes, lee una con una guía de extracción, la marca como procesada | solo `meetings_log`, con confirmación |
| `progress_read` / `matrix_read` | Resume tableros de avance y la matriz de entregables (Markdown o CSV) | no |
| `weekly_data` | Datos en bruto para el reporte semanal | no |
| `skill_criteria` / `queue_next` / `audit_queue` | Los criterios de cierre de una skill; el siguiente elemento ejecutable de la fila (respeta dependencias y límite de trabajo en curso); la auditoría mecánica de la fila y de la cobertura de la etapa | no |
| `budget_summary` | Totales de presupuesto por fase, variación, gasto contra el tiempo transcurrido, índices de valor ganado (CPI, SPI) | no |
| `sprint_metrics` | Velocidad, tendencia, exactitud del compromiso, compromisos por encima de la capacidad, arrastre | no |
| `raci_check` / `raci_who` | Valida la matriz RACI (un solo A por fila) y responde «¿a quién me dirijo para esto?» | no |

La interpretación (qué significa una reunión, cómo redactar el reporte) la hace el modelo, guiado por las skills. El servidor garantiza estructura, citas, ningún duplicado en la bitácora y ninguna escritura silenciosa.

Los encabezados de los registros se reconocen en inglés y en español.

## Tu PM: el orquestador

`pm-orchestrator` es el agente de entrada. Corre el diagnóstico, arma la **fila de ejecución** (`registers/queue.md`: una skill por elemento, con dependencias), ejecuta o delega un elemento a la vez dentro de un límite de trabajo en curso, **cierra cada elemento contra los puntos de «Cómo saber que funcionó» de esa skill** con evidencia, y termina con una auditoría de cumplimiento: elementos viejos o sin cerrar, cerrados sin evidencia, omitidos sin motivo, bloqueados sin un bloqueo nombrado, y las skills que la etapa declarada normalmente necesita y nadie puso en la fila. Nunca envía ni publica nada y nunca inventa dueños, fechas ni cifras.

## Voz y tono

`/pm:writing` hace una entrevista para tres audiencias: el equipo interno, el producto mismo y los interesados. Las respuestas se guardan en `.pm/voice.md`, y toda skill que produce texto la lee. `/pm:profile-setup` la corre como su quinto bloque.

## Roles, traspasos y un escenario real

Seis agentes cubren los roles de un equipo de entrega, todos sobre archivos Markdown: `senior-pm`, `scrum-master`, `tracker-admin`, `docs-curator`, `access-admin` y `template-librarian`, más `pm-operator` para la rutina. Se pasan el trabajo con un **paquete de traspaso** (`/pm:delegation`). El escenario de `skills/start/references/scenario-walkthrough.md` recorre un lanzamiento de 8 semanas por sus seis fases (inicio, preparación del sistema, ejecución de sprints, revisión y retrospectiva, reporte a mitad del proyecto, cierre), y `tests/test_scenario.py` lo ejecuta con las herramientas del propio plugin: presupuesto, RACI, capacidad contra puntos, un bloqueo escalado y resuelto el mismo día, velocidad, los datos ejecutivos de la semana 4 y las cifras del cierre.

## Independiente de cualquier plataforma

Todo funciona con archivos Markdown. Un gestor de tareas, una herramienta de documentación o un sistema de identidad son opcionales: `adapters/` explica cómo respaldar las operaciones genéricas del plugin con la herramienta que ya uses, mediante su propio servidor MCP. Las skills nunca la exigen.

## Otros agentes

Las skills son carpetas `SKILL.md` normales, así que cualquier agente que las lea puede usar `skills/`. El servidor MCP habla MCP estándar por stdio. Ver `AGENTS.md`.

## El perfil

`.pm/profile.json` (rutas, etapa, hitos, calendario, ceremonias, límites) y `.pm/profile.md` (reglas del proyecto: gobierno del cliente, voz, preguntas fijas, límites). Ver `skills/profile-setup/assets/profile.example.json`. Donde el perfil y una skill difieran, manda el perfil.

## Principios

1. La evidencia manda sobre la memoria. Un estado que contradice un archivo o una nota es una afirmación hasta verificarlo.
2. Nada se envía solo. Correos, tickets y publicaciones quedan como borrador.
3. Entrevista antes de inventar. Dueños, fechas y cifras faltantes son preguntas, nunca suposiciones.
4. Un registro por tema. Se busca antes de crear un archivo.
5. La bitácora solo se agrega.
6. La causa va antes que el impacto.

## Estructura del repositorio

```
.claude-plugin/    plugin.json, marketplace.json
.mcp.json          registra el servidor pm-registry
skills/            31 skills (inglés), ~370 archivos de referencia, 44 scripts, 38 plantillas
locales/           una carpeta por idioma: traducciones, runtime.json, glosario (hoy es)
agents/            pm-orchestrator (tu PM y auditor), pm-operator, los seis roles de proyecto y el traductor
adapters/          notas opcionales para conectar un gestor de tareas o de documentación
mcp/pm_registry/   server.py, core.py
scripts/           validate.py, scaffold.py, pm_diagnose.py
examples/          acme-orders (ficticio)
tests/             pruebas unitarias
```

## Desarrollo

```bash
python -I -m unittest discover -s tests
python -I scripts/validate.py
```

## Licencia

MIT. Ver [LICENSE](LICENSE), [NOTICE.md](NOTICE.md) y [PROVENANCE.md](PROVENANCE.md) (qué parte se apoya en qué material de origen).
