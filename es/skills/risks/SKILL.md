---
name: risks
description: "Úsala cuando necesites registrar, puntuar, revisar, anticipar o mitigar riesgos del proyecto: redactar un riesgo como causa, evento y efecto, puntuarlo (probabilidad x impacto), correr las verificaciones de señal temprana y de cuenta regresiva a hitos, elegir una respuesta (evitar, reducir, transferir, aceptar), conducir un pre-mortem antes de un lanzamiento o redactar un escalamiento. Mantiene un registro de riesgos vivo con columnas fijas, señala las filas abiertas sin dueño, mitigación o revisión vigente, y destaca los riesgos a punto de dispararse. Lee y cambia el registro mediante el servidor MCP pm-registry cuando está disponible; si no, edita el archivo Markdown."
---

# Riesgos: registrar, puntuar, anticipar, mitigar

Un **riesgo** es un evento incierto que podría afectar un hito, un costo o la calidad. Un **issue** ya ocurrió. Un **supuesto** es algo que se toma como cierto sin evidencia (ver `/pm:capacity-changes`). Un riesgo materializado se vuelve un issue y se cierra como riesgo.

## Dónde vive el registro

Documento vivo: el archivo en `.pm/profile.json` → `paths.risks`. Plantilla y columnas exactas: `assets/risk-register.md`.

Cuando el servidor MCP `pm-registry` del plugin está disponible, prefiere `registry_list`, `registry_add`, `registry_update` y `pm_diagnose` para leer y cambiar el registro. De lo contrario, edita directamente el archivo Markdown. Nunca renombres ni reordenes las columnas; el servidor y los scripts las leen.

## Cómo escribir un riesgo

**Causa → evento → efecto**, causa primero.

> Debido a que el equipo de infraestructura no ha confirmado el ambiente de producción (causa), los pipelines podrían desplegarse sin poder ejecutarse (evento), y el hito de la demo no tendría datos reales (efecto).

## Puntaje y niveles

Probabilidad (P) e impacto (I), cada uno de 1 a 5. **Puntaje = P × I.**

| Puntaje | Nivel | Qué requiere |
|---|---|---|
| 15 a 25 | Crítico | Dueño, mitigación y Plan B escritos; se revisa en cada daily; entra al reporte ejecutivo |
| 8 a 14 | Alto | Dueño y mitigación; se revisa cada semana |
| 4 a 7 | Medio | Dueño; se revisa cada dos semanas |
| 1 a 3 | Bajo | Se vigila; se revisa cuando cambia la etapa |

Escala de impacto sugerida (el perfil puede ajustarla): 1 sin efecto en los hitos · 2 retrasa una actividad · 3 retrasa un entregable · 4 retrasa un hito · 5 pone en peligro el hito final o la relación con el cliente.

## Campos obligatorios en toda fila abierta

ID, riesgo (causa → evento → efecto), categoría, P, I, puntaje, **señal temprana**, **se dispara el** (fecha), mitigación, Plan B, dueño (un rol), próxima revisión, estado. Una fila abierta sin dueño, sin mitigación o con la revisión vencida es un defecto que reporta `pm_diagnose`.

**Estados:** Abierto · Mitigando · Materializado · Aceptado (con una decisión registrada) · Cerrado.

**Categorías sugeridas:** Alcance · Cronograma · Dependencia externa · Capacidad · Técnico · Datos · Seguridad y cumplimiento · Aceptación del usuario · Comercial o contractual.

## Anticipar

La anticipación convierte el registro en un tablero de alertas. Córrela en cada planning y en cada diagnóstico.

1. **Señal temprana:** cada riesgo dice qué vigilar y para cuándo. Si la señal se dispara, el riesgo pasa a "Materializado" o sube su puntaje.
2. **Horizonte:** todo riesgo cuya fecha de disparo caiga en los próximos 14 días (el perfil puede cambiarlo) aparece en «Se acerca».
3. **Cuenta regresiva a hitos:**

| Antes del hito | Qué hacer |
|---|---|
| 14 días | Revisa los riesgos y dependencias del hito; confirma con terceros que sus fechas se mantienen |
| 7 días | Cierra o escala cada dependencia sin confirmar; decide el Plan B si la señal se disparó |
| 3 días | Congela el alcance del hito; prepara el reporte; verifica la evidencia de la definición de terminado |
| 1 día | Ensaya la demo; sin cambios nuevos |

4. **Revisión por antigüedad:** un riesgo abierto por más de 21 días sin cambio de puntaje o estado se revisa: o se cierra o se explica por qué sigue igual.
5. **Riesgos por cambio de contexto:** cuando cambia el plan, el equipo, una fecha o una decisión del cliente, revisa todo el registro.

## Mitigar

Cuatro respuestas; elige una por riesgo: **evitar** (cambiar el plan para que el riesgo no pueda ocurrir), **reducir** (bajar P o I), **transferir** (asignarlo por escrito a quien pueda manejarlo mejor) o **aceptar** (una decisión registrada, nombrando quién la tomó). Toda mitigación es una acción con un dueño y una fecha, y además vive en el plan o en tu gestor de tareas.

## Pre-mortem

Cuándo: antes de un lanzamiento, al final de la etapa de definición o antes de una decisión grande. Cómo:

1. Imagina que el lanzamiento fracasó dentro de 14 días. ¿Qué salió mal?
2. Clasifica cada causa: **tigre** (un problema real, con evidencia), **tigre de papel** (una preocupación que otros plantean y que no se sostiene; documéntala para alinear al equipo) o **elefante** (algo de lo que nadie habla y que podría ser real; investígalo).
3. Dale a cada tigre una urgencia: **bloquea el lanzamiento**, **corregir dentro de los 30 días posteriores al lanzamiento** o **vigilar**.
4. Todo tigre bloqueante recibe una mitigación, un dueño y una fecha, y entra al registro.
5. Los elefantes salen mejor si las personas escriben sus preocupaciones de forma anónima antes de la discusión.
6. Repite 2 o 3 semanas antes del lanzamiento para verificar las mitigaciones.

## Escalar

Regla por defecto (el perfil puede ajustarla): escala el mismo día si un riesgo crítico se materializa o una dependencia de la ruta crítica no llega (`/pm:dependencies`); escala a la dirección si se incumplió una fecha comprometida con el cliente. Un escalamiento es un mensaje en borrador con la causa, el efecto, la decisión solicitada y la fecha límite. Envíalo solo con la aprobación del usuario.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/pre-mortem.md` | Conduces un pre-mortem completo antes de un lanzamiento, una decisión grande o el fin de la definición: tigres, tigres de papel, elefantes, clases de urgencia, planes de acción |

## Cómo saber que funcionó

- Ninguna fila abierta carece de dueño, mitigación o fecha de revisión vigente.
- Todo riesgo que se materializó ya estaba en el registro, con su señal temprana.
- Los riesgos cuya fecha de disparo está dentro del horizonte aparecen en el diagnóstico bajo «Se acerca».
- El reporte ejecutivo muestra los riesgos críticos con la causa primero.
