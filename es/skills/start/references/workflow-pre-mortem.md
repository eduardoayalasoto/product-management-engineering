# Flujo: pre-mortem (qué podría salir mal antes de que salga mal)

Propósito: imaginar que el lanzamiento ya fracasó, ir hacia atrás hasta las causas, clasificarlas en riesgos reales, miedos exagerados y problemas que nadie dice, y producir una lista de verificación de seguir o no seguir.
Úsalo cuando: un plan, documento de requerimientos o lanzamiento está completo en un 80% (lo bastante temprano para cambiar de rumbo, lo bastante tarde para tener sustancia), o justo antes de la fecha de lanzamiento.

## Pasos

1. **Recibe el plan** en cualquier forma: documento de requerimientos, especificación de funcionalidad, plan de lanzamiento, brief o una descripción verbal. Más detalle da riesgos más precisos. (`/pm:risks`)
2. **Genera causas de falla** por categoría: técnicas (rendimiento, escala, integraciones, datos), de usuario (barreras de adopción, usabilidad, expectativas no cumplidas), de negocio (impacto en ingresos, respuesta de la competencia, momento), operativas (carga de soporte, vacíos de documentación, capacitación), de dependencias (terceros, traspasos entre equipos, regulatorias; dales seguimiento en `/pm:dependencies`). Ve más allá de lo obvio: los riesgos más peligrosos son los que nadie menciona.
3. **Clasifica cada una:**
   - **Tigres:** riesgos reales que podrían causar el fracaso. Severidad: bloquea el lanzamiento (mitigar ahora), seguimiento rápido (atender en el primer sprint posterior al lanzamiento), vigilar (monitorear, no retrasar).
   - **Tigres de papel:** dan miedo pero son manejables; explica por qué y qué los convertiría en tigres reales.
   - **Elefantes:** riesgos que el equipo conoce y evita discutir (políticos, organizacionales, incómodos); plantéalos de forma constructiva con frases para abrir la conversación. Son la salida de mayor valor.
4. **Escribe el informe:** fecha y estado (borrador o revisado); conteos (tigres por severidad, tigres de papel, elefantes); tabla de lo que bloquea el lanzamiento (número, riesgo, probabilidad, impacto, mitigación, dueño, fecha límite); tabla de seguimiento rápido (riesgo, probabilidad, impacto, respuesta planeada, dueño); lista de vigilancia con condiciones de disparo; tigres de papel con su razonamiento; elefantes; la lista de verificación de seguir o no seguir: todos los tigres que bloquean el lanzamiento están mitigados; el plan de seguimiento rápido está documentado y asignado; hay monitoreo para los tigres en vigilancia; el plan de reversa está definido; soporte está informado.
5. **Registra y escala:** escribe cada riesgo real como causa, evento y efecto, puntúalo y agrégalo al registro con un dueño y una fecha de revisión (`/pm:risks`). Redacta una escalación si un bloqueo no tiene dueño. Las mitigaciones deben ser específicas y asignables, nunca "tener cuidado".
6. **Ofrece lo siguiente:** actualizar el documento de requerimientos con las mitigaciones, crear escenarios de prueba para las áreas más riesgosas (`references/workflow-write-stories.md`), redactar una lista de verificación de lanzamiento (`/pm:quality-launch`), correr una revisión adversarial de los supuestos que sostienen el plan (`references/workflow-write-prd.md`, parte 2).

Si el ejercicio encuentra demasiados tigres que bloquean el lanzamiento, recomienda retrasarlo o hacerlo por fases.

## Pre-mortem frente a red team

El pre-mortem narra el fracaso a posteriori y saca a la luz riesgos y silencios. El red team ataca los supuestos vigentes y te entrega la prueba más barata para cada uno. Usa ambos en las apuestas de alto riesgo.

## Cómo saber que funcionó

- Cada tigre está clasificado por severidad, y cada uno que bloquea el lanzamiento tiene una mitigación específica, un rol responsable y una fecha.
- Se sacó a la luz al menos un elefante, o el informe explica por qué no se encontró ninguno.
- La lista de verificación de seguir o no seguir existe, y los riesgos aceptados están en el registro con fechas de revisión.
