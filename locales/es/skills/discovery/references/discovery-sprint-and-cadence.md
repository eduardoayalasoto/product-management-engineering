# Sprint de discovery, reglas de evidencia y cadencia semanal

Propósito: correr el discovery como un sprint con tiempo acotado cuando el problema es ambiguo, o como un hábito semanal cuando el producto ya existe, con reglas sobre qué cuenta como evidencia y estados de cierre claros.
Úsalo cuando: una idea necesita una decisión de avanzar, pivotar o detener en una o dos semanas, o el equipo habla con clientes de forma irregular y necesitas una manera de medir y recuperar el hábito.

## 1. Elige el modo

| Situación | Modo |
|---|---|
| Mucha ambigüedad, varias funciones deben ponerse de acuerdo, nada construido todavía | Sprint de discovery (diez días hábiles) |
| Producto existente, flujo constante de decisiones | Cadencia semanal (sección 4) |
| Una creencia riesgosa | Un solo experimento barato (`references/ideas-and-experiments.md`) |

## 2. El sprint de discovery de diez días

| Días | Trabajo | Resultado |
|---|---|---|
| 1-2 | Fija un resultado medible con línea base y horizonte; plantea oportunidades a partir de evidencia de primera mano | Resultado y un primer árbol de oportunidades |
| 3-4 | Mapea los supuestos en cuatro categorías (deseable, viable, factible, usable); puntúa riesgo y certeza; diseña pruebas con la regla de decisión escrita primero | Plan de pruebas con responsables |
| 5-7 | Pruebas del problema (entrevistas, análisis de comportamiento) y pruebas de la solución (prototipo, concepto, puerta falsa) | Evidencia cruda con fecha, segmento y método |
| 8-9 | Sintetiza; enumera las opciones de decisión | Opciones con la evidencia de cada una |
| 10 | Revisión de decisión con las personas que comprometen recursos | Avanzar, pivotar o detener, registrado en `/pm:records` |

Una variante más corta para ambigüedad muy alta comprime el aprendizaje en cinco pasos: entender, esbozar, decidir, prototipar, probar. Úsala solo cuando las personas adecuadas puedan estar en la sala toda la semana.

Revisión diaria de evidencia (15 minutos): qué aprendimos, qué creencia se movió, cuál es la siguiente prueba. Termina cada sprint con una decisión, nunca solo con un reporte.

## 3. Reglas de evidencia

1. Una sola fuente nunca basta para una decisión importante; combina lo que la gente dijo con lo que hizo y con los datos.
2. Escribe los criterios de decisión antes de correr una prueba («avanzar si al menos 4 de 6 completan la tarea sin ayuda»).
3. Archiva la evidencia con fecha, segmento, método y tamaño de muestra.
4. Los aprendizajes necesitan recurrencia entre participantes independientes; una sola historia sigue siendo anecdótica.
5. Nunca edites una compuerta para que pase; si el árbol o el registro no pasa una verificación, corrige el trabajo.

**La validación del problema** basta cuando: el mismo dolor aparece en varios usuarios objetivo, la gente ya usa una solución alternativa y el costo del dolor se puede medir. Descarta pronto las oportunidades débiles.

**Técnicas de validación de la solución**

| Técnica | Mide |
|---|---|
| Prueba de concepto | Si se entiende la propuesta de valor |
| Prueba de usabilidad con prototipo | Éxito en la tarea y tiempo para completarla |
| Puerta falsa o concierge | Señal de demanda antes de construir |
| Beta limitada | Señales de activación y retención |

Mide el comportamiento, no la preferencia declarada.

**Cuadrantes de supuestos** (riesgo si se equivoca frente a certeza): primero riesgo alto y certeza baja; riesgo alto y certeza alta, confirma rápido; riesgo bajo y certeza baja, pospón; riesgo bajo y certeza alta, anótalo y sigue. Un ayudante de ordenamiento está en `references/scripts.md`.

**Revisiones de calidad del árbol:** al menos tres oportunidades distintas antes de converger; al menos dos soluciones candidatas en cada oportunidad elegida; al menos una prueba de supuesto por solución; cada rama ligada a una fuente de evidencia; oportunidades redactadas como necesidades, nunca como funcionalidades; ninguna solución colgada directamente del resultado. Mantén el árbol vivo y actualízalo después de cada conversación o prueba.

## 4. Cadencia semanal (discovery continuo)

Meta: al menos una conversación con un cliente cada semana calendario, cada una ligada al resultado actual, y al menos una prueba de supuesto resuelta cada dos semanas.

| Señal | Cómo medirla | Saludable |
|---|---|---|
| Racha semanal | Semanas consecutivas con una conversación | 4 semanas o más |
| Cobertura | Semanas con una conversación entre semanas observadas | 75% o más |
| Vínculo con el resultado | Conversaciones conectadas al resultado | 80% o más |
| Ritmo de pruebas | Pruebas resueltas (validadas o invalidadas) frente a la meta | Una cada dos semanas |

Un puntaje compuesto (racha 30, cobertura 30, vínculo 20, ritmo 20 puntos) da HEALTHY con 70 o más, AT-RISK de 40 a 69, DORMANT por debajo de 40; `scripts/discovery_cadence.py` lo calcula.

**Una iteración del ciclo**

1. **Observa:** puntúa el registro. Menos de dos conversaciones significa que aún no hay cadencia; agenda las dos primeras, escribe el resultado y detente.
2. **Elige:** la primera brecha es la acción (agendar el contacto que falta, reanclar la guía en el resultado, probar el supuesto más importante sin probar).
3. **Actúa:** una acción acotada con el método que corresponde.
4. **Verifica:** pasa el lint al árbol (`scripts/ost_lint.py`) y vuelve a puntuar el registro; el puntaje no debe bajar.
5. **Registra:** actualiza el registro y el árbol.
6. **Termina con un estado con nombre:** graduarse (saludable más un supuesto validado: pasa a `/pm:analytics` para un experimento o a `/pm:definition` para un documento de requisitos), escalar (inactivo por cuatro semanas o más: avisa al dueño del producto que el hábito se detuvo) o no-op limpio (saludable, sin brechas: agenda la semana siguiente y termina).

## Cómo saber que funcionó

- Un sprint termina con una decisión registrada de avanzar, pivotar o detener, y la evidencia que la respalda.
- Los criterios de decisión de las pruebas se escribieron antes de que corriera la prueba.
- El registro de cadencia muestra una conversación en cada una de las últimas cuatro semanas, o se hizo la escalación.
- El árbol pasa su revisión de estructura antes de que cualquier roadmap lo cite.
