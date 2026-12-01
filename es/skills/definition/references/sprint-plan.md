# Plan de sprint

Propósito: planear una iteración estimando la capacidad, seleccionando y secuenciando historias, mapeando dependencias y riesgos, y escribiendo una meta del sprint y una definición de terminado.
Úsalo cuando: planees un sprint o un ciclo semanal, verifiques si un backlog cabe en la capacidad o prepares el compromiso para un día de revisión. Las ceremonias y el ritmo semanal están en `/pm:cadence`.

## Procedimiento

1. **Reúne el contexto:** duración (una o dos semanas), composición del equipo y disponibilidad, meta o enfoque del sprint, elementos candidatos del backlog, arrastre del sprint anterior, interrupciones conocidas (días festivos, guardias, reuniones).
2. **Estima la capacidad:**
   - Personas y disponibilidad después de ausencias, reuniones y guardias.
   - Velocidad histórica: el promedio de los últimos tres sprints (puntos de historia u horas ideales). Sin historial, planea a cerca de 70% de la capacidad teórica.
   - Reserva un colchón de 15 a 20% para trabajo no planeado, errores y deuda. Los equipos que planean al 100% siempre fallan.
   - Muestra el desglose por integrante.
3. **Selecciona historias** del backlog priorizado, las más altas primero. Verifica que cada una cumpla la definición de listo (criterios claros, estimada, sin bloqueos; `references/backlog-refinement.md`). Señala las historias que necesitan refinamiento. Detente cuando se alcance la capacidad. Equilibra victorias rápidas y elementos más grandes. Toda historia tiene criterios de aceptación.
4. **Mapea dependencias:** historias que dependen de otras o de equipos externos; secuénciales; enumera los responsables externos; identifica la ruta crítica (`/pm:dependencies`).
5. **Identifica riesgos y mitigaciones:** alta incertidumbre o complejidad, dependencias externas que pueden retrasarse, conocimiento en manos de una sola persona, historias poco especificadas o que necesitan insumos de diseño (`/pm:risks`).
6. **Escribe la meta del sprint:** una frase que indique el valor entregado.

## Salida

```
Plan de sprint: <nombre o número>
Duración: <fechas>      Meta: <una frase>
Capacidad: integrante | días disponibles | puntos u horas | notas
Capacidad total: X     Compromiso recomendado: Y (con colchón)
Historias: # | historia | puntos | responsable | dependencias | riesgo
Riesgos: <riesgo> -> <mitigación>
Definición de terminado: código revisado; pruebas aprobadas; desplegado en el ambiente de staging; aceptación confirmada; documentación actualizada donde corresponda
```

Adapta la definición de terminado al proyecto: en un plan basado en ambientes, indica el ambiente (local, desarrollo, producción) y si los datos son reales o de prueba, y haz que la afirmación de "terminado" sea demostrable el día de la revisión (la regla de "Terminado cuando" de `/pm:definition`).

## Notas

- Si una historia no se puede demostrar sola, divídela antes de comprometerla.
- Planeación con un ciclo de retrospectiva: planear, ejecutar el sprint, revisión, retrospectiva, y volver a planear; conserva dos o tres acciones de una retrospectiva, no diez.
- Las notas de la versión traducen los cambios entregados en beneficios para el usuario, categorizados como nuevo, mejorado y corregido; pertenecen al trabajo de lanzamiento (`/pm:quality-launch`).

## Cómo saber que funcionó

- Los puntos comprometidos no superan la capacidad después del colchón.
- La meta del sprint es una frase y cada historia seleccionada la respalda.
- Cada dependencia y cada riesgo de una sola persona tiene un responsable o una mitigación nombrados.
