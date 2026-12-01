# Registro de la cola de ejecución

El registro en Markdown que guarda lo que el orquestador ejecutará, está ejecutando y ha cerrado. Úsalo cuando agregues, ordenes, bloquees, omitas, cierres o reabras un elemento. Plantilla: `assets/run-queue.md`.

## Campos

| Campo | Contenido |
|---|---|
| ID | `Q-001`, `Q-002`...; nunca se reutiliza |
| Skill | Exactamente un nombre de skill `/pm:` (por ejemplo `risks`) |
| Propósito | Una línea: qué debe lograr esta ejecución para este producto |
| Depende de | Ids de la cola que deben estar Cerrados primero, o `—` |
| Insumos | Archivos, registros o respuestas necesarios, con sus rutas |
| Resultado esperado | El archivo o el cambio de registro que existirá al final |
| Evidencia de cierre | Se llena al cerrar: ruta o fila verificada, nivel de evidencia (E0-E3) |
| Estado | En cola, En ejecución, Bloqueado, Cerrado, Omitido |
| En cola desde / Iniciado el / Cerrado el | Fechas, AAAA-MM-DD |
| Dueño | Un rol, nunca una persona |

## Estados

| Estado | Significado | Necesita |
|---|---|---|
| En cola | Planeado, sin iniciar | Propósito y resultado esperado |
| En ejecución | Se trabaja ahora | Iniciado el; cuenta para el límite de trabajo en curso |
| Bloqueado | No puede continuar | Un id de impedimento (del registro de impedimentos) o un rol bloqueador nombrado y lo que debe entregar |
| Cerrado | Terminado contra los criterios de la skill | Evidencia de cierre y Cerrado el |
| Omitido | No se ejecutó deliberadamente | Motivo en Evidencia de cierre y la aprobación del usuario |

Movimientos permitidos: En cola a En ejecución, En ejecución a Bloqueado, Bloqueado a En ejecución, En ejecución a Cerrado, En cola a Omitido, Cerrado a En ejecución (reabrir).

## Reglas

1. Una skill por elemento. Una solicitud que necesita dos skills se convierte en dos elementos con una dependencia.
2. Un elemento no puede iniciar mientras algún elemento en `Depende de` no esté Cerrado u Omitido con aprobación.
3. Bloqueado sin un id de impedimento o un bloqueador nombrado no es válido; la auditoría lo señala.
4. Omitido sin motivo no es válido. Una compuerta requerida que se omite también se anota en la bitácora de decisiones.
5. Cerrar sin evidencia no es válido; ver `references/closing-and-evidence.md`.
6. Reabrir: pasa a En ejecución, borra Cerrado el, conserva la evidencia anterior en la nota con su fecha y agrega el porqué. Reabre cuando la evidencia resulte falsa, aparezca una contradicción o el resultado de la skill haya sido modificado por una decisión posterior.
7. Nunca borres filas. Las filas equivocadas se Omiten con el motivo «puesta en cola por error».
8. El trabajo recurrente (un weekly) es un elemento nuevo en cada ciclo, no uno reabierto.
9. Un cierre parcial abre UN elemento de seguimiento por skill que agrupa todos los criterios pendientes, Bloqueado con el bloqueador nombrado; nunca un elemento por criterio.
10. Si un elemento anterior está Bloqueado, un elemento que depende de él puede reapuntarse a los elementos que realmente lo condicionan; registra el cambio en sus Insumos.

## Higiene

- Mantén como máximo 3 En ejecución (límite de trabajo en curso por defecto).
- Revisa los elementos En cola en cada planeación; descarta o reordena lo que la etapa ya no necesita.
- Registra la fecha de la última auditoría al inicio del archivo.

## Cómo saber que funcionó

- Cada fila tiene una skill, un estado válido y los campos que ese estado requiere.
- Ningún elemento En ejecución depende de un elemento que no esté Cerrado.
- Ninguna fila se borró; los cambios se ven como notas con fecha o movimientos de estado.
- El encabezado de la tabla coincide exactamente con la plantilla.
