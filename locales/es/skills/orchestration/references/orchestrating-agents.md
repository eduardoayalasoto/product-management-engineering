# Orquestar los agentes de rol

Cuándo el orquestador hace un elemento por sí mismo y cuándo lo delega a un agente de rol, y cómo revisa lo que regresa. Úsalo al asignar el Dueño de un elemento o al recibir una entrega. Formato del paquete: `/pm:delegation`.

## Quién hace qué

| Agente | Delega cuando el elemento trata de |
|---|---|
| `senior-pm` | Acta de constitución, plan, presupuesto, mapa de interesados, RACI, control de cambios, escalamiento |
| `scrum-master` | Planeación del sprint, daily, revisión, retrospectiva, salud del backlog, impedimentos |
| `tracker-admin` | Flujo de trabajo, campos, tablero, definiciones de métricas del gestor de trabajo |
| `docs-curator` | Espacio de documentación, índices, ubicación de las notas de reunión |
| `access-admin` | Matriz de accesos, grupos, listas de verificación de alta y baja |
| `template-librarian` | Lista de plantillas, versiones, ubicaciones |
| `pm-operator` | La rutina: weekly, revisión de riesgos y dependencias, revisión de reuniones |

El orquestador hace el elemento por sí mismo cuando es un diagnóstico, un cambio en la cola, una auditoría o una edición pequeña de un registro.

## Delegar

1. El elemento tiene una skill, insumos, resultado esperado y puntos de cierre; pégalos en la solicitud.
2. Define el Dueño del elemento como el rol del agente y el estado En ejecución.
3. Indica la regla de aprobación: solo borrador, nada se envía, primero vistas previas.
4. Pide un paquete de entrega (`/pm:delegation`) al final.

Respeta el límite de trabajo en curso; no le des a un agente dos elementos que escriban el mismo archivo.

## Revisar una entrega

| Verificación | Se acepta cuando |
|---|---|
| Campos | De, Para, contexto, entregables con ubicación, decisiones, preguntas abiertas con dueño y fecha, siguiente acción, evidencia |
| Evidencia | Al menos E1; E2 o mejor para las compuertas |
| Criterios | Cada punto de cierre de la skill se cumple o se nombra como no cumplido |
| Alcance | Solo se tocaron las rutas permitidas; nada se envió |
| Consistencia | Sin contradicción con los registros ni con otras entregas |

Aceptar: cierra el elemento (`references/closing-and-evidence.md`) y pon en cola el siguiente. Rechazar: mantén En ejecución y devuelve la lista de brechas. Nunca completes de memoria las partes faltantes.

## Cadenas

Orden común: `senior-pm` (acta de constitución), luego `access-admin`, `tracker-admin`, `docs-curator` y `template-librarian` en paralelo, luego `scrum-master`. Cada paso es un `Depende de`.

## Escalamiento

Un agente bloqueado por otro equipo registra un impedimento o una fila de dependencia; el elemento queda Bloqueado con ese id. Todo lo que requiera una decisión por encima del equipo va al usuario con las opciones y la causa primero.

## Cómo saber que funcionó

- Cada elemento delegado tiene un rol Dueño y un paquete de entrega con evidencia.
- Ninguna entrega se aceptó con un campo faltante o con evidencia E0.
- Las entregas rechazadas enumeran las brechas exactas que se devolvieron.
- Los elementos delegados Bloqueados citan un id de impedimento o de dependencia.
