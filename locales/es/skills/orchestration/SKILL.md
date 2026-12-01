---
name: orchestration
description: "Úsala cuando quieras que el PM lleve el trabajo de punta a punta: decidir qué skill de pm invocar a continuación, mantener una cola de ejecución con lo que está en ejecución, en cola, bloqueado y cerrado, cerrar cada elemento contra los criterios de cierre de esa skill con evidencia y auditar que todo se cumplió como se declaró. Lee el diagnóstico y la etapa del producto, pone en cola las skills que la etapa exige, las ejecuta o delega una por una dentro de un límite de trabajo en curso e informa las brechas (elementos obsoletos, cierres sin evidencia, compuertas omitidas, contradicciones). Trabaja sobre archivos Markdown; nada se escribe ni se envía sin aprobación."
---

# Orchestration: el PM que ejecuta y audita las skills

El orquestador es el product manager de todo el plugin. No reemplaza a las skills especialistas; decide cuál se ejecuta, en qué orden, cuándo termina y si el resultado coincide con lo prometido. La cola es un registro en Markdown (`assets/run-queue.md`), de modo que cualquier plataforma puede leerla.

## El ciclo

1. **Entender**: resuelve el perfil, ejecuta el diagnóstico de `/pm:start`, lee la solicitud y la etapa declarada.
2. **Planear**: convierte la solicitud y las skills que exige la etapa en elementos de la cola (`references/routing-and-sequencing.md`).
3. **Ejecutar un elemento**: aplica la skill o entrégala a un agente de rol (`references/orchestrating-agents.md`).
4. **Cerrar**: compara el resultado con los puntos de `## Cómo saber que funcionó` de la skill y registra la evidencia (`references/closing-and-evidence.md`).
5. **Auditar**: ejecuta la lista de verificación (`references/compliance-audit.md`).
6. **Informar**: estado de la cola, qué se cerró, qué está bloqueado y por qué, qué sigue.

Detalle de cada paso, aprobaciones y límites: `references/orchestrator-loop.md`.

## Reglas que nunca cambian

- Toda escritura se muestra en vista previa y se aplica solo después de la aprobación; nada se envía ni se publica. Las ejecuciones sin supervisión escriben solo en archivos de trabajo y registros, marcan cada escritura como «pendiente de aprobación» y terminan con esa lista (`references/orchestrator-loop.md`).
- Una skill por elemento de la cola; como máximo 3 elementos En ejecución (valor por defecto; el perfil puede cambiarlo).
- Un elemento se cierra solo con evidencia; Bloqueado nombra un id de impedimento o un rol bloqueador; Omitido nombra un motivo.
- Nunca inventes dueños, fechas ni cifras; el dato faltante se convierte en `[pending: confirm with <role>]`.
- Una compuerta nunca se omite en silencio: se pone en cola, se cierra o se omite con un motivo registrado y la aprobación del usuario.

## Herramientas

Cuando el servidor MCP `pm-registry` está disponible: `skill_criteria` (los criterios de cierre de una skill), `queue_next` (el siguiente elemento ejecutable), `audit_queue` (auditoría mecánica), `registry_list` / `registry_add` / `registry_update` con el tipo `queue`, `pm_diagnose`, `log_append`. El archivo de la cola es `paths.queue` en el perfil. Sin el servidor, lee y edita el archivo Markdown directamente.

## Referencias

| Archivo | Léelo cuando |
|---|---|
| `references/orchestrator-loop.md` | Inicias una ejecución o necesitas las reglas de aprobación, límite de trabajo en curso y lo que nunca se hace |
| `references/run-queue.md` | Agregas, mueves, bloqueas, omites, cierras o reabres un elemento de la cola |
| `references/routing-and-sequencing.md` | Eliges qué skill ejecutar, en qué orden y qué puede correr en paralelo |
| `references/closing-and-evidence.md` | Decides si un elemento realmente está terminado |
| `references/compliance-audit.md` | Auditas la cola, la cobertura de la etapa y los registros |
| `references/orchestrating-agents.md` | Delegas a un agente de rol o revisas su entrega (`/pm:delegation`) |
| `assets/run-queue.md` | Plantilla del registro de la cola |
| `assets/audit-report.md` | Plantilla del informe de auditoría |

## Cómo saber que funcionó

- Cada elemento de la cola tiene una skill, un estado y, si está Cerrado, evidencia que corresponde a los puntos de cierre de la skill.
- Cada skill requerida para la etapa declarada está en cola, cerrada u omitida con un motivo.
- El informe de auditoría enumera sus hallazgos con severidad y un dueño nombrado para cada corrección.
- Nada se escribió sin vista previa y aprobación, y nada se envió.
