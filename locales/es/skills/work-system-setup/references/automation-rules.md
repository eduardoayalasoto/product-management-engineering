# Reglas de automatización

Cómo describir y construir reglas que actúan sobre elementos de trabajo sin intervención de una persona: disparador, condiciones, acciones. Los ejemplos son pseudo-reglas neutrales; cualquier tracker con reglas, o un script breve sobre archivos Markdown, puede implementarlas.

Úsalo cuando: un paso manual se repite en cada sprint, falta una alerta, o las reglas existentes fallan o entran en bucle. Las recetas listas están en `references/automation-recipes.md`.

## Estructura de una regla

```
TRIGGER -> [CONDITION, ...] -> ACTION, ...
```

- Disparador: el evento que inicia la regla; exactamente uno.
- Condiciones: filtros que acotan cuándo se activa; cero o más.
- Acciones: lo que hace; una o más.
- Escribe un propósito de una línea y un responsable en cada regla.

## Disparadores

| Grupo | Disparador | Se activa cuando | Uso típico |
|---|---|---|---|
| Elemento | Creado | Existe un elemento nuevo | Asignación, notificación, inicio de reloj |
| Elemento | Estado cambiado | El estado avanza | Efectos secundarios del flujo, avisos |
| Elemento | Campo cambiado | Cambia cualquier campo | Sincronización, actualizaciones en cascada |
| Elemento | Comentado | Se agrega un comentario | Respuestas, seguimiento del tiempo de respuesta |
| Elemento | Asignado | Cambia el responsable | Avisos de carga de trabajo |
| Elemento | Vinculado | Se agrega o quita un vínculo | Seguimiento de dependencias |
| Elemento | Eliminado | Se elimina un elemento | Limpieza, entrada de auditoría |
| Sprint | Sprint iniciado / completado | El sprint abre o cierra | Anuncios, arrastre |
| Sprint | Elemento movido entre sprints | Cambia el alcance | Registro de cambios de alcance |
| Tiempo | Programación | Estilo cron | Recordatorios, escalamiento, cierre automático |
| Tiempo | Estancado | Sin actualización durante N días | Recordatorios |
| Versión | Versión creada / liberada | Eventos de lanzamiento | Notas de lanzamiento |

## Condiciones

| Condición | Coincide cuando |
|---|---|
| Prueba de campo | Un campo es igual a un valor, por ejemplo priority = high |
| Coincidencia de filtro | El elemento coincide con una expresión de filtro (`references/filter-examples.md`) |
| Elementos relacionados | Los elementos vinculados o hijos cumplen una prueba |
| Prueba del actor | El usuario que actuó pertenece a un grupo o rol |
| Comparación | Dos valores se comparan, por ejemplo estimate > 13 |

Operadores: `=`, `!=`, `>`, `<`, `is empty`, `is not empty`, `changed`, `changed to <v>`, `changed from <v>`.

## Acciones

| Grupo | Acciones |
|---|---|
| Elemento | Editar campo, cambiar estado, asignar, comentar, crear elemento, crear subelementos, clonar, eliminar, vincular, registrar esfuerzo |
| Notificar | Mensaje a una persona o grupo, mensaje a un canal de chat, llamar a un endpoint externo |
| Búsqueda y ramificación | Buscar elementos por filtro, recorrerlos en bucle, ramas if / else |

## Valores dinámicos

Las reglas necesitan marcadores de posición que se resuelven al ejecutarse. Como sea que los llame la herramienta, necesitas estos:

| Necesidad | Forma neutral |
|---|---|
| Campos del elemento | `{item.id}`, `{item.title}`, `{item.state}`, `{item.priority}`, `{item.owner}`, `{item.type}` |
| Transición | `{from_state}`, `{to_state}` |
| Actor | `{actor.name}`, `{actor.contact}` |
| Fechas | `{now}`, `{now + 7d}`, `{item.created + 3 business days}` |
| Texto condicional | `if priority = high: "..." else: "..."` |
| Listas | Recorrer los elementos hijos e imprimir id, título, estado |
| Proporción | Hijos terminados divididos entre todos los hijos, como porcentaje |

## Buenas prácticas

1. Nombra las reglas por lo que hacen («Asignar errores de backend al líder del área»), nunca «Regla 1».
2. Pon las condiciones antes que las acciones para que nada se active por accidente.
3. Prefiere una condición de filtro a pruebas de campo, por precisión.
4. Prueba primero en un proyecto sandbox con elementos de ejemplo; los errores de automatización son difíciles de deshacer.
5. Evita los bucles: la regla A no debe disparar la regla B que dispara A; agrega una salvaguarda como «solo si el campo cambió».
6. Revisa el registro de ejecución cada semana.
7. Documenta por qué existe la regla, no solo qué hace.
8. Usa ramas dentro de una sola regla en lugar de muchas reglas casi idénticas.
9. Desactívala durante una semana antes de eliminarla.
10. Exporta o copia el texto de la regla antes de cambios mayores; versiónala.
11. Evita las reglas cada hora sobre conjuntos grandes; una ejecución diaria suele bastar.
12. Maneja los fallos de las llamadas externas: reintenta una vez y luego notifica al responsable de la regla.

## Versión con archivos simples

Un script (o una lista de verificación en el daily) que lee los archivos de elementos y aplica cada regla: elementos estancados, elementos sin responsable, hijos todos terminados. Mantén la lista de reglas en `tracker/automation.md` con disparador, condiciones, acciones, responsable y propósito por regla.

## Cómo saber que funcionó

- Cada regla tiene nombre, propósito y responsable, y ninguna contiene un bucle (verificado leyendo los pares de disparador y acción).
- Un elemento de ejemplo activa cada regla una sola vez en el sandbox.
- El registro de ejecución se revisó en la última semana y no muestra fallos repetidos.
