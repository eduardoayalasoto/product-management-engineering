# Tipos de elemento de trabajo, campos y formularios

Cómo definir la forma de un elemento de trabajo: qué tipos existen, qué campos lleva cada uno, qué formulario los muestra, cómo se vinculan los elementos, cómo funcionan los niveles de privacidad, y cómo se crea y se traspasa un proyecto. Amplía `references/tracker-design.md`.

Úsalo cuando: se crea un proyecto, faltan en los elementos datos que necesitas, o los formularios están saturados.

## Secuencia de creación del proyecto

1. Elige el estilo del proyecto: basado en sprints, flujo continuo, seguimiento de errores o mesa de solicitudes.
2. Crea el proyecto a partir de la plantilla correspondiente (o la carpeta de archivos simples).
3. Define nombre, clave corta, descripción, líder y responsable por defecto.
4. Define las reglas de notificación y el conjunto de permisos (`references/permission-schemes.md`).
5. Define los tipos de elemento y los flujos de trabajo (`references/workflow-patterns.md`).
6. Agrega campos solo cuando la tabla de tipos de abajo diga que hacen falta.
7. Crea el primer tablero y la vista de backlog (`references/boards-and-dashboards.md`).
8. Verifica: se puede crear un elemento de ejemplo, moverlo por todos los estados y encontrarlo con un filtro.
9. Traspasa a quien conduce los sprints (`/pm:cadence`).

## Modelo de tipo, campo y formulario

| Concepto | Significado | Regla |
|---|---|---|
| Tipo de elemento de trabajo | Una categoría con su propia plantilla y flujo de trabajo | Cinco o menos; cada uno tiene una plantilla |
| Campo | Un dato con nombre | Reutiliza un campo existente antes de crear uno |
| Contexto del campo | Los proyectos y tipos donde aplica un campo | Los contextos acotados mantienen cortos los formularios |
| Formulario | El conjunto de campos que se muestra al crear, editar o en una transición | Un formulario de creación por tipo; formularios de transición solo cuando haga falta |
| Conjunto de tipos | Los tipos que puede usar un proyecto | El mismo conjunto para proyectos similares |

## Cuándo crear un campo

- El dato no está en un campo estándar, o es específico de tu proceso.
- Un reporte o una automatización lo necesita.
- Alguien lo va a leer. Si nadie lo lee, quítalo.

Tipos de campo: texto, número, fecha, opción única, opción múltiple, opción en cascada, persona.

Pasos: crea el campo, define su contexto, agrégalo a los formularios correctos y asegúrate de que los filtros puedan buscarlo.

Nomenclatura: usa un prefijo consistente en los campos personalizados, mayúscula inicial en cada palabra para los nombres de tipo, y un solo significado por nombre de campo.

## Obligatorio frente a opcional

| Momento | Obligatorio |
|---|---|
| Crear | Título, tipo, motivo |
| Salir del backlog | Estimación, área |
| Entrar a un sprint | Responsable |
| Salir de pruebas | Evidencia de los criterios |
| Cerrar | Resolución |

Haz obligatorio un campo en la transición donde se necesita, no al crear, para que capturar ideas siga siendo barato.

## Vincular elementos

| Vínculo | Uso |
|---|---|
| Bloquea / está bloqueado por | Dependencias reales (`/pm:dependencies`) |
| Se relaciona con | Contexto sin orden |
| Duplica / está duplicado por | Candidatos a fusionar; cierra el duplicado |
| Clona / está clonado por | Copias |
| Padre e hijo | Grupos de historias, subtareas |

Reglas: agrupa las historias bajo un padre para agrupar funcionalidades; usa vínculos de bloqueo para mostrar dependencias; escribe en un comentario el motivo de un vínculo.

## Niveles de privacidad

Define niveles (por ejemplo público, interno, confidencial) que restrinjan quién ve un elemento. Asigna un nivel al crear cuando un elemento contenga datos sensibles, revisa quién tiene cada nivel y registra los cambios. Nunca pongas secretos ni datos personales en un elemento, sea cual sea su nivel.

## Operaciones masivas

1. Encuentra los objetivos con un filtro (`references/filter-expressions.md`).
2. Previsualiza los cambios y confirma que el filtro coincide solo con los elementos previstos.
3. Aplica a un lote pequeño y luego al resto.
4. Vigila la tarea en segundo plano y registra el conteo.

Los cambios de estado masivos sirven para limpiar un sprint y requieren el permiso correspondiente.

## Calidad de los datos

- Haz cumplir los campos obligatorios con validadores en las transiciones.
- Mantén patrones de id consistentes por tipo de proyecto.
- Depura los elementos estancados y huérfanos según un calendario.
- Archiva los proyectos terminados en lugar de eliminarlos.

## Escalamiento y colaboración

| Escala al administrador de accesos cuando | Trabaja con el facilitador del sprint cuando | Trabaja con el líder del proyecto cuando |
|---|---|---|
| Se necesita un nuevo conjunto de permisos o un flujo de trabajo para toda la organización; hay que agregar o quitar usuarios; cambian licencias o ajustes del sistema | Cambian los tableros, vistas de backlog, filtros del equipo o reportes de sprint | Se necesitan reportes de portafolio, dashboards entre proyectos o dependencias |

Traspasos: el líder del proyecto aporta las necesidades de estructura, campos, reportes e integración; el experto en tracker devuelve métricas entre proyectos, tendencias, cuellos de botella del flujo de trabajo y hallazgos de calidad de datos; el facilitador del sprint recibe tableros configurados, vistas de velocidad y burndown, y vistas de capacidad.

## Cómo saber que funcionó

- Cada campo personalizado tiene un lector nombrado, un contexto y un lugar en un formulario.
- Se puede crear un elemento nuevo de cada tipo solo con los campos del formulario de creación, y no puede salir del backlog sin estimación y área.
- Un cambio masivo se previsualizó y su conteo quedó registrado.
