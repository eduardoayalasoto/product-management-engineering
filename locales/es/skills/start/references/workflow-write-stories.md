# Flujo: write-stories (elementos del backlog, escenarios de prueba, datos de prueba)

Propósito: descomponer una funcionalidad en elementos del backlog que se puedan entregar de forma independiente, con criterios de aceptación, y luego derivar escenarios de prueba y, si hace falta, datos de prueba sintéticos.
Úsalo cuando: un documento de requerimientos o una funcionalidad está acordada y el equipo necesita elementos del tamaño de un sprint que QA pueda verificar.

## Parte 1: elementos del backlog

1. Acepta la funcionalidad en cualquier forma; si existe un documento de requerimientos, extrae los requerimientos para descomponerlos. (`/pm:definition`)
2. Pregunta el formato si no se indicó; recomienda las historias de usuario como opción por defecto.

| Formato | Forma | Reglas |
|---|---|---|
| Historia de usuario | "Como [tipo de usuario], quiero [capacidad], para [beneficio]" | Tarjeta, conversación, confirmación (criterios de aceptación); verifica que sea independiente, negociable, valiosa, estimable, pequeña, verificable; enlaza los diseños donde corresponda |
| Historia de trabajo | "Cuando [situación], quiero [motivación], para poder [resultado]" | Situación y contexto por encima del rol; basada en escenarios observados |
| Por qué-qué-aceptación | Por qué (contexto estratégico), qué (entregable), aceptación (criterios) | Lleva el razonamiento de negocio; elementos independientes, valiosos, verificables |

3. Descompón en 5 a 15 historias, cada una lo bastante pequeña para un sprint y valiosa por sí sola; ordénalas por dependencia y prioridad; escribe de 3 a 5 criterios de aceptación en cada una; señala los elementos que necesitan insumo de diseño o un spike técnico. El manejo de errores y los casos límite tienen sus propias historias. Una historia equivale a una unidad de valor desplegable: si necesita otra para ser útil, combínalas. Por encima de 15, agrupa en épicas o fases.
4. Salida: formato, cantidad de historias, esfuerzo estimado si es posible; por historia título, la historia, criterios como lista de verificación, prioridad (P0, P1, P2), esfuerzo (S, M, L), dependencias; un mapa de historias (indispensable, deseable, opcional); notas técnicas (API, migración de datos, infraestructura); preguntas abiertas que bloquean la implementación.
5. Ofrece: escenarios, datos de prueba, capacidad del sprint (`references/workflow-sprint.md`), conversión entre formatos. Elementos demasiado grandes: divídelos con los patrones de `/pm:definition`.

## Parte 2: escenarios de prueba

Insumo: historias, criterios, secciones de requerimientos o una descripción sencilla. Para cada requerimiento genera caminos felices, casos límite (fronteras, entradas inusuales, concurrencia), escenarios de error, y de seguridad (autenticación, permisos, acceso a datos) y rendimiento (carga, tiempo de espera, datos grandes) donde aplique. Para las interfaces agrega límite de solicitudes, tiempos de espera, solicitudes mal formadas y fallas de autenticación. (`/pm:quality-launch`)

Por escenario: título, qué prueba, precondiciones, rol del usuario, una tabla de pasos (acción, resultado esperado), poscondiciones, prioridad (Crítica, Alta, Media, Baja). Luego una matriz de cobertura (requerimiento contra camino feliz, casos límite, manejo de errores, notas) y los datos de prueba requeridos. Primero los caminos felices, luego las capas. Cada criterio de aceptación corresponde al menos a un escenario; incluye pruebas negativas; señala los escenarios que necesitan entornos especiales o terceros simulados.

## Parte 3: datos de prueba sintéticos

Define entidades, columnas con tipos y restricciones, cantidad de filas, relaciones, distribuciones ("80% en el plan gratuito") y reglas de realismo (correos únicos, fechas cronológicas). Produce un script generador y los datos en el formato pedido (CSV, JSON, inserciones SQL o script) mediante `/pm:analytics`. Usa valores realistas, respeta la cardinalidad, haz que los datos de demostración cuenten una historia donde sea útil y usa solo datos personales ficticios, nunca reales. Informe: filas, columnas, formato, tabla del esquema (columna, tipo, restricciones, distribución), las primeras cinco filas, archivos. Entrega siempre el script para que el usuario pueda regenerar.

## Cómo saber que funcionó

- Cada historia es valiosa por sí sola, tiene de 3 a 5 criterios verificables y lista sus dependencias; las demasiado grandes o poco especificadas están señaladas.
- La matriz de cobertura no deja ningún criterio de aceptación sin escenario.
- Los datos generados no contienen información personal real y se entregan con su generador.
