# Adaptadores

El plugin funciona con archivos Markdown simples. Un tracker, una herramienta de documentación o un sistema de identidad es opcional; este archivo asigna cada operación genérica a uno u otro.
Úsalo cuando: conectas una herramienta, o debes hacer una operación y no sabes cómo se asigna.

## Principio

Los archivos son la fuente de verdad, salvo que el equipo nombre una herramienta como sistema de registro. Cuando una herramienta es el registro, los archivos contienen exportaciones y borradores, nunca una copia en competencia. Pregunta una sola vez cuál es el registro y anótalo en el perfil del proyecto.

## Mapa de operaciones

| Operación genérica | Con archivos simples | Con una herramienta |
|---|---|---|
| Crear proyecto | Crea `tracker/`, `docs/`, `templates/` a partir de `references/setup-checklist.md` | Crea un proyecto y un espacio de documentación con las mismas secciones |
| Definir el flujo de trabajo | Lista de estados en `tracker/README.md` | Configura estados y transiciones |
| Crear elemento | Copia una plantilla a `tracker/<id>.md` | Crea desde una plantilla de elemento |
| Crear sprint | Agrega una fila al registro de sprints | Crea un sprint, define las fechas |
| Mover un elemento | Edita `state` y la fecha en el front matter | Transiciona el elemento |
| Marcar un bloqueo | Agrega una fila al registro de impedimentos | Activa la marca y comenta |
| Crear página desde plantilla | Copia la plantilla a `docs/` | Crea una página desde una plantilla de página |
| Agregar un usuario o grupo | Fila en el registro de accesos | Aprovisiona en el sistema de identidad |
| Obtener métricas | Cuenta a partir de los archivos de elementos y registros | Dashboard o exportación |

## Nota de adaptador

Un adaptador es una descripción breve, guardada en el perfil, de cómo se hace cada fila anterior en la herramienta del usuario: dónde, quién puede hacerlo y qué necesita aprobación. Las operaciones de solo lectura pueden ejecutarse libremente; las escrituras en una herramienta compartida necesitan la aprobación del usuario. Nunca pongas credenciales en archivos.

## Sin ninguna herramienta

Todo en este plugin sigue funcionando: los estados viven en el front matter, los registros son tablas, los dashboards se calculan a partir de archivos, las plantillas son copias. Reconsidera cuando el volumen convierta las actualizaciones manuales en el cuello de botella.

## Cambio de herramienta

Exporta los elementos a archivos, asigna los estados, conserva los ids y anota la fecha de transición en el registro de decisiones (`/pm:records`).

## Cómo saber que funcionó

- El sistema de registro se nombra en un solo lugar y nada se mantiene en dos.
- Cada operación genérica tiene una forma documentada de realizarse.
- Sin ninguna herramienta conectada, se puede planear, seguir y reportar un sprint desde archivos.
