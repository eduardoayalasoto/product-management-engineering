# Flujo: revisión de salud del sprint

Propósito: revisar de punta a punta la salud del sprint de un equipo: reunir los registros, calificar el sprint, pronosticar, leer el seguimiento de la retro y dejar de una a tres acciones. Sigue al flujo de sprint y usa los scripts de la skill de Scrum.
Úsalo cuando: un sprint acaba de cerrar, el equipo pregunta "¿estamos mejorando?", o la entrega se siente impredecible y quieres evidencia antes de una retro o de un reporte de estatus.

## Pasos

1. **Elige el alcance.** Qué equipo y qué sprints (los últimos seis si hay). Lee el perfil para la duración del sprint y las carpetas (`/pm:profile-setup`). Si aún no hay un registro de sprints, crea uno desde `/pm:work-system-setup` y llena los sprints cerrados a partir del plan y las minutas antes de seguir.
2. **Reúne los registros.** Registro de sprints (comprometido, completado, arrastrado, salud), registro de impedimentos (planteados, resueltos, responsable), acciones de la última retro con su estado, decisiones que cambiaron el alcance (`/pm:records`). Anota los cambios de equipo y los feriados por sprint, porque reinician las líneas base (`/pm:capacity-changes`).
3. **Arma el archivo de entrada.** Mapea los registros al JSON que esperan los scripts (`/pm:scrum`, referencia de scripts); usa roles, no nombres. Marca cualquier campo que no hayas encontrado; no lo llenes por conjetura.
4. **Califica la salud.** Corre el calificador de salud del sprint; lee el puntaje general, la nota, la tendencia por sprint y el orden de intervención. Lista las dimensiones que no pudo calificar y por qué. (`/pm:scrum`)
5. **Pronostica.** Corre el analizador de velocidad; lee la tendencia, la volatilidad y las bandas de confianza; prueba el siguiente hito con su opción de meta. Si hay menos de seis sprints, di que las bandas son amplias. (`/pm:scrum`, referencia de pronóstico de velocidad; métricas de línea base en `/pm:analytics`)
6. **Revisa el seguimiento.** Corre el analizador de retros; compara el cumplimiento de las acciones pasadas, los temas persistentes y la etapa de madurez con lo que dice el equipo. Trata los resultados por palabras clave como indicios, no como hallazgos. (`/pm:scrum`)
7. **Contrasta con riesgos y dependencias.** Los impedimentos que se repiten o llegan a otros equipos se vuelven riesgos o filas de dependencia (`/pm:risks`, `/pm:dependencies`). Un cambio de alcance grande va al registro de cambios.
8. **Interpreta con contexto.** Combina los números con la observación: etapa del equipo, seguridad, carga de trabajo. Cuando los datos y el equipo discrepen, pregunta antes de concluir. Herramientas de seguridad y conflicto: `/pm:scrum`.
9. **Decide las intervenciones.** Toma la dimensión principal por puntos ponderados perdidos y acuerda de una a tres acciones, cada una con responsable, fecha y señal de éxito. Menos si las acciones pasadas en su mayoría no se hicieron. Llévalas al plan o al gestor de tareas (`/pm:cadence`).
10. **Reporta.** Escribe el reporte del sprint con la misma estructura cada vez, con los datos detrás de cada número y el semáforo con su criterio (`/pm:cadence`, `/pm:stakeholders` para la voz externa). Déjalo como borrador para que la persona responsable lo confirme. Registra el sprint en el registro (`/pm:records`).

## Salida

- Puntaje de salud con nota, valores por dimensión y dimensiones no calificadas.
- Pronóstico: rango con confianza, probabilidad de la meta, número de sprints detrás.
- Seguimiento de la retro: tasa de cumplimiento, temas persistentes, etapa de madurez.
- Intervenciones: de una a tres, con responsable, fecha y señal.
- Riesgos, dependencias y cambios de alcance planteados.

## Atención a

- Usar un solo sprint bueno como línea base; usa el promedio de tres sprints.
- Tratar la velocidad o el puntaje como una meta o comparar equipos.
- Llenar datos faltantes para obtener un número.
- Presentar los puntajes como un veredicto sobre las personas.

## Cómo saber que funcionó

- El reporte indica el número de sprints usados, las dimensiones no calificadas y la fuente de datos de cada cifra.
- El pronóstico es un rango con niveles de confianza, nunca un total único.
- Existen de una a tres acciones con responsable, fecha y señal de éxito, y aparecen en el plan del siguiente sprint.
- Los riesgos, las dependencias y los cambios de alcance encontrados durante la revisión están registrados, no solo mencionados.
