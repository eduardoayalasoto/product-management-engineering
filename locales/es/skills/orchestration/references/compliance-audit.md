# Auditoría de cumplimiento

La lista de verificación del auditor y el formato del informe. Úsala al final de cada ejecución, antes de informar al usuario, y siempre que alguien pregunte si las skills se usaron como se exige. La parte mecánica es `audit_queue`; la parte de criterio es tuya.

## Lista de verificación

### A. Higiene de la cola
- Un elemento En ejecución con más antigüedad que su duración esperada (o sin Iniciado el): obsoleto.
- Un elemento Cerrado sin Evidencia de cierre, o con evidencia E0.
- Un elemento En ejecución o Cerrado cuyo elemento en `Depende de` no está Cerrado.
- Un elemento Omitido sin motivo.
- Un elemento Bloqueado sin id de impedimento ni bloqueador nombrado.
- Más elementos En ejecución que el límite de trabajo en curso.
- Elementos duplicados para la misma skill y el mismo propósito.

### B. Cobertura de la etapa
- Toma la etapa declarada y la etapa verificada (`/pm:start`).
- Cada skill requerida para ella (`references/routing-and-sequencing.md`) debe estar en cola, Cerrada u Omitida con un motivo.
- Una skill requerida por la etapa y ausente de la cola es una brecha.
- Elementos de etapas anteriores que siguen abiertos en la compuerta.

### C. Higiene de los registros
- Defectos de `pm_diagnose`: riesgos o dependencias vencidos o sin dueño o sin plan, ceremonias faltantes, índices desactualizados.
- Las filas de registro tocadas por elementos cerrados siguen coincidiendo con su resultado.

### D. Aprobaciones respetadas
- Ningún borrador marcado como enviado; ninguna escritura fuera de `limits.writable_paths`; ningún cambio aplicado sin una vista previa que el usuario aprobó (revisa el registro).

### E. Contradicciones
- El mismo dato en dos fuentes con valores distintos (plan vs capacidad, informe vs registro). Muestra ambos; no marques ninguno como verdad (`/pm:records`).

## Severidad y escalamiento

| Severidad | Ejemplos | Acción |
|---|---|---|
| Crítica | Elemento cerrado sin evidencia en una compuerta; algo enviado; escritura fuera de las rutas permitidas | Detén la ejecución; reabre; avisa primero al usuario |
| Alta | Falta una skill requerida para la etapa; dependencia no cumplida; contradicción en una fecha | Pon en cola la corrección ahora; pide una decisión al usuario |
| Media | En ejecución obsoleto; Omitido sin motivo; exceso del límite de trabajo en curso | Corrige en esta ejecución |
| Baja | Fechas faltantes, redacción, fila duplicada | Enlístala; corrige cuando se toque |

Cada hallazgo tiene un rol dueño y una siguiente acción; ninguno se deja como «anotado».

## Formato del informe

Usa `assets/audit-report.md`: alcance y fecha, resultado (aprobado, aprobado con hallazgos, fallido), conteos por severidad, tabla de hallazgos (id, verificación, severidad, evidencia, dueño, acción), tabla de cobertura de la etapa, contradicciones con ambas fuentes, decisiones abiertas para el usuario. Una ejecución con cualquier hallazgo Crítico informa «fallido».

## Reglas

- La auditoría lee; no cambia nada. Las correcciones se convierten en elementos de la cola.
- Los hallazgos citan el archivo y la fila; ningún hallazgo sin fuente.
- No rebajes un hallazgo para que una ejecución pase.

## Cómo saber que funcionó

- Cada verificación de la A a la E tiene un resultado en el informe, incluso cuando es «no se encontró nada».
- Cada hallazgo cita una fuente y tiene un dueño y una acción.
- El resultado coincide con el peor hallazgo (cualquier Crítico significa fallido).
- La auditoría no cambió ningún archivo aparte de su propio informe.
