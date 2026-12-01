# Expresiones de filtro

Un lenguaje de consulta pequeño y neutral para encontrar elementos de trabajo: campos, operadores, funciones, pruebas de historial y reglas de rendimiento. Cada tracker tiene su propia sintaxis; esta es la pseudo-sintaxis simple que usa el plugin para que un filtro se escriba una vez y se traduzca.

Úsalo cuando: escribes un filtro guardado, una consulta de tablero, una fuente de dashboard o una condición de automatización. Los ejemplos resueltos están en `references/filter-examples.md`.

## Forma

```
<field> <operator> <value> [AND|OR <field> <operator> <value> ...] [ORDER BY <field> ASC|DESC]
```

Las cadenas con espacios van entre comillas; las listas entre paréntesis; las fechas como `YYYY-MM-DD` o relativas (`-7d`, `-30d`, `-12h`).

## Operadores

| Operador | Significado |
|---|---|
| `=`, `!=` | Igual, distinto |
| `~`, `!~` | El texto contiene, no contiene |
| `>`, `<`, `>=`, `<=` | Comparación (números, fechas) |
| `in (...)`, `not in (...)` | Pertenencia a una lista |
| `is empty`, `is not empty` | El campo no tiene valor, tiene un valor |
| `was`, `was in`, `was not` | El campo tuvo ese valor en algún momento anterior |
| `changed` | El campo cambió; afínalo con `to`, `from`, `by`, `after`, `before`, `during` |

## Funciones

| Grupo | Funciones |
|---|---|
| Fecha | `start_of_day()`, `end_of_day()`, `start_of_week()`, `end_of_week()`, `start_of_month()`, `end_of_month()`, `start_of_quarter()`, `start_of_year()`, `now()` (se permite un desfase en días, por ejemplo `start_of_day(-1d)`) |
| Sprint | `open_sprints()`, `closed_sprints()`, `future_sprints()` |
| Usuario | `current_user()`, `members_of("group")` |
| Historial | `status_history()` (elementos que pasaron por un estado), `linked_items("ID")` |
| Versión | `released_versions()`, `latest_released_version()` |

## Campos que más usarás

type, state, state category, priority, owner, reporter, sprint, area o component, label, target release, created, updated, resolved, due date, estimate, parent o group, text (título y descripción), comment.

## Hábitos de consulta

| Haz | Por qué |
|---|---|
| Empieza con el campo más acotado (proyecto o área), luego el estado y luego la persona | Los conjuntos más pequeños se evalúan más rápido |
| Usa funciones (`open_sprints()`) en lugar de nombres fijos | El filtro sigue siendo correcto en el siguiente sprint |
| Usa fechas absolutas para reportes fijos, relativas para vistas en vivo | Los reportes deben ser reproducibles |
| Evita comodines al inicio y `~` en campos de texto grandes | La búsqueda de texto es la operación más lenta |
| Guarda un filtro que se use dos veces | Una definición, un responsable, sin desviaciones |
| Termina siempre con un `ORDER BY` explícito | Tableros y exportaciones consistentes |
| Prueba un filtro nuevo en una porción pequeña antes de usarlo en cambios masivos | Las ediciones masivas son difíciles de revertir |

Pares de buenos y malos ejemplos:

```
good: area = "payments" AND state = "In progress" AND owner = current_user()
bad:  owner = current_user() AND state = "In progress" AND area = "payments"

good: sprint in open_sprints() AND state != Done
bad:  sprint = "Sprint 23" AND state != Done        (stale next sprint)

good: created >= 2026-01-01 AND created <= 2026-01-31
bad:  created >= -365d AND created <= -335d         (costly, unstable)
```

## Protocolo de cambio masivo

1. Escribe el filtro y ejecútalo en modo de solo lectura.
2. Revisa el conteo y compara unas cuantas filas de muestra con tu intención.
3. Aplica primero en lotes pequeños.
4. Registra en el registro de cambios el filtro, el campo cambiado, el conteo y la fecha.

## Traducción

Conserva el filtro en esta forma en el perfil o en el backlog. Cuando se conecta una herramienta (`references/adapters.md`), traduce una sola vez los nombres de campos, los nombres de estados y las funciones, y guarda la correspondencia junto al filtro. Con archivos simples, el mismo filtro se convierte en una búsqueda sobre el front matter: por ejemplo `type: bug`, `state != done`, `updated < today - 30`.

## Cómo saber que funcionó

- Un filtro guardado devuelve los elementos previstos en un conjunto de muestra y nada más.
- Ningún filtro guardado fija el nombre de un sprint ni una ventana relativa donde una función bastaría.
- Cada cambio masivo tiene su filtro, conteo y fecha registrados.
