# Esquemas de permisos

Cómo definir los permisos de proyecto y de espacio como un esquema reutilizable: roles, un catálogo de permisos, arquetipos, una asignación por proyecto y una auditoría con severidades.

Úsalo cuando: creas un proyecto o espacio, copias un esquema a otro proyecto, o auditas lo que pueden hacer los grupos. El ciclo de vida de los grupos está en `references/user-lifecycle.md`.

## Principios

- Otorga a grupos, nunca a individuos.
- Mínimo privilegio: el rol más acotado que permita a la persona trabajar.
- Escribe por qué existe cada permiso otorgado.
- Audita con regularidad y después de cambios de rol.
- Versiona el esquema y mantén un responsable; los cambios necesitan aprobación.

## Roles

| Rol | Puede | Grupos típicos |
|---|---|---|
| Administrador del proyecto | Configurar el proyecto, administrar roles, eliminar elementos | Líderes de proyecto, gerentes de ingeniería |
| Desarrollador (miembro) | Crear, editar, mover, asignar, vincular, comentar, adjuntar, registrar esfuerzo | Ingeniería, producto |
| Usuario | Ver, comentar, crear elementos básicos | Todos los empleados |
| Observador | Leer elementos y tableros | Interesados, contratistas |

## Catálogo de permisos

| Área | Permisos |
|---|---|
| Proyecto | Administrar el proyecto; explorar el proyecto; ver información de desarrollo; ver el flujo de trabajo en solo lectura |
| Elementos | Crear, editar, eliminar, asignar, poder ser asignado, cerrar, resolver, mover entre estados, vincular, mover entre proyectos, programar, definir el nivel de privacidad |
| Comentarios | Agregar; editar todos o los propios; eliminar todos o los propios |
| Adjuntos | Crear; eliminar todos o los propios |
| Registros de esfuerzo | Trabajar en elementos; editar todos o los propios; eliminar todos o los propios |

Los permisos de eliminar, administrar y definir el nivel de privacidad son sensibles: otórgalos de forma acotada.

## Arquetipos de esquema

| Arquetipo | Tracker | Espacio de documentación |
|---|---|---|
| Público | Todos los que inician sesión ven, los miembros editan | Todos ven, los miembros editan |
| Equipo | El equipo con acceso total, los interesados ven | Solo acceso del equipo |
| Proyecto | Los interesados ven, el equipo edita, el líder administra | La misma división |
| Restringido | Solo personas nombradas | Personas y grupos nombrados |
| Solo administradores | Solo administradores | Solo administradores |
| Personal | No aplica | Una sola persona |

## Documento del esquema

Mantén un archivo por esquema (`assets/samples/permissions.json` muestra la forma):

```
scheme: name, description, version, last updated, owner
roles: name -> description, typical groups
permissions: area -> permission -> description, granted to (roles)
project mappings: project -> scheme, role -> groups
notes: usage, review cadence, change rule
```

Cópialo por proyecto, reemplaza los nombres de grupo y revisa las asignaciones cada trimestre junto con la revisión de accesos.

## Reglas de auditoría

`scripts/permission_audit.py` lee un archivo de esquemas con permisos otorgados (permiso, grupo o usuario) e informa hallazgos (`references/scripts.md`).

| Regla | Severidad | Significado |
|---|---|---|
| Administración del sistema otorgada a un grupo | Crítica | ¿Es estrictamente necesaria? ¿La membresía es pequeña? |
| Permiso de eliminar otorgado a un grupo amplio (todos, todos los usuarios) | Crítica | Restringe a líderes o administradores |
| Permiso sensible a un usuario directo | Alta | Pásalo a un grupo |
| Grupo con tres o más permisos sensibles | Alta | Separa funciones o recorta |
| Más de cinco permisos directos a usuarios en un esquema | Alta | Migra a grupos |
| Permiso ordinario otorgado directamente a un usuario | Media | Pásalo a un grupo |
| Esquema sin permiso de administrador | Media | Asigna la administración del proyecto |
| Dos esquemas que difieren en más de cinco permisos | Media | ¿Es intencional o es una desviación? |
| Un grupo tiene todos los permisos sensibles | Info | Considera la separación de funciones |

Puntaje: crítica 25, alta 15, media 8, baja 3, info 1 punto de riesgo cada una; la salud es 100 menos el riesgo. Calificaciones: excelente desde 85, buena desde 70, regular desde 50, en otro caso deficiente.

## Control de cambios

1. Solicitud con el motivo y las personas afectadas.
2. Revisión por el responsable del esquema.
3. Aplica primero en un proyecto de prueba.
4. Anuncia con 48 horas de anticipación un cambio menor, dos semanas uno mayor.
5. Aplica, vuelve a ejecutar la auditoría y registra en el registro de cambios (`/pm:records`).

## Cómo saber que funcionó

- El script de auditoría no informa ningún hallazgo crítico o alto en los esquemas de producción, o cada uno restante tiene una excepción por escrito.
- Cada archivo de esquema tiene responsable, versión y fecha de revisión, y cada permiso otorgado corresponde a un grupo.
- Un observador de prueba no puede editar y un desarrollador de prueba no puede eliminar.
