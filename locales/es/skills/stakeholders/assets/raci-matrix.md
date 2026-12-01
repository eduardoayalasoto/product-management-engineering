# {{PROJECT_NAME}} · Matriz RACI y directorio de contactos

Documento vivo. Una fila por entregable o decisión; una columna por rol. Valores de las celdas: **R** responsable (hace el trabajo), **A** aprobador (responde por el resultado y lo aprueba; exactamente uno por fila; puede combinarse, por ejemplo `A/R`), **C** consultado (en dos sentidos, antes), **I** informado (en un solo sentido, después). Deja la celda vacía cuando el rol no participa. Reglas y revisión: `/pm:stakeholders`, matriz RACI. Las herramientas `raci_check` y `raci_who` de `pm-registry` leen esta tabla.

| Entregable o decisión | Patrocinador | Líder de proyecto | Líder de Scrum | Product owner | Desarrolladores | QA | Interesados |
|---|---|---|---|---|---|---|---|
| Acta de constitución del proyecto | A | R | C | C | C |  | I |
| Cambio de alcance | A | R | C | C | C | C | I |
| Plan del sprint | I | A | R | C | R | C |  |
| Liberación: avanzar o no | A | R | C | C | C | R | I |
| Reporte ejecutivo | I | A/R | C | I |  |  | I |

## A quién dirigirse para qué

Usa roles, no nombres de personas, salvo que el proyecto permita nombres. Llena el canal y el tiempo de respuesta esperado.

| Rol | Dirígete a él para | Canal | Respuesta esperada | Escala a |
|---|---|---|---|---|
| Patrocinador | Decisiones de presupuesto, alcance y avanzar o no | Actualización de comité directivo o mensaje directo | 2 días hábiles | — |
| Líder de proyecto | Plan, riesgos, dependencias, solicitudes de interesados | Canal del equipo | 1 día hábil | Patrocinador |
| Líder de Scrum | Eventos del sprint, impedimentos, salud del equipo | Canal del equipo | El mismo día | Líder de proyecto |
