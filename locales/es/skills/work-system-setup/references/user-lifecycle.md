# Ciclo de vida del usuario

Listas de verificación completas para agregar, cambiar y retirar personas del sistema de trabajo: aprovisionamiento, plantillas por rol, nomenclatura de grupos, baja por ventana de tiempo, retención y revisiones de accesos. Amplía `references/access-and-permissions.md`.

Úsalo cuando: alguien entra, cambia de rol o se va, o toca una revisión de accesos.

## Alta

### Antes de crear nada

- [ ] Existe una solicitud aprobada (ticket o evento del sistema de personas)
- [ ] El registro de la persona está verificado
- [ ] Nivel de acceso basado en el rol elegido de las plantillas de abajo
- [ ] Productos necesarios identificados (tracker, documentación, repositorio de código)
- [ ] Proyectos y espacios necesarios identificados
- [ ] Fecha de término definida para contratistas e invitados

### Cuenta

- [ ] Cuenta creada automáticamente desde el sistema de identidad (preferido) o de forma manual
- [ ] El dominio del correo coincide con el dominio verificado de la organización
- [ ] Inicio de sesión único verificado
- [ ] Registro de multifactor confirmado
- [ ] Acceso correcto a los productos asignado

### Grupos

- [ ] Grupo de toda la organización
- [ ] Grupo del departamento
- [ ] Grupo del equipo
- [ ] Grupos de proyecto según haga falta
- [ ] Permisos confirmados probando una acción de ejemplo

### Configuración de productos

- [ ] Tracker: roles de proyecto, tableros, dashboard por defecto
- [ ] Documentación: espacios y nivel de permisos
- [ ] Repositorio de código: acceso a repositorios por equipo y reglas de ramas

### Bienvenida

- [ ] Mensaje de bienvenida con los datos de acceso y enlaces clave
- [ ] Página de incorporación compartida
- [ ] Un compañero asignado para resolver dudas
- [ ] Capacitación opcional programada
- [ ] Lineamientos de uso enlazados

Avisa al líder del equipo; verifica que la cuenta esté activa y que la persona pueda iniciar sesión.

## Plantillas por rol

| Rol | Tracker | Documentación | Código |
|---|---|---|---|
| Desarrollador | Crear, editar, mover elementos | Editor del espacio del equipo, lector de documentación | Escritura en los repositorios del equipo |
| Gerente de producto | Administración del proyecto (tableros, flujo de trabajo, áreas) | Editor de los espacios de producto, lector de los espacios del equipo | Lectura, opcional |
| Diseñador | Crear, comentar, mover | Editor de los espacios de diseño y producto | Ninguno salvo que se necesite |
| Gerente de ingeniería | Administrar los proyectos a su cargo, ver los demás | Administrador del espacio del equipo, lector de todos | Administrador de los repositorios del equipo |
| Ejecutivo o patrocinador | Lector en proyectos estratégicos, dashboards | Lector en los espacios relevantes | Ninguno |
| Contratista o externo | Usuario limitado en proyectos específicos | Lector en espacios específicos | Lectura en repositorios específicos; fecha de vencimiento; acceso de red restringido |

## Nomenclatura de grupos

```
org-<organization>      organization-wide
dept-<department>       department
team-<name>             team
project-<name>          project scope
role-<role>             role (role-admin, role-viewer)
```

| Grupo | Propósito |
|---|---|
| org-all-employees | Todas las personas empleadas |
| dept-engineering | Ingenieros, con el repositorio de código |
| dept-product | Personas de producto |
| role-tracker-admins | Administradores del tracker |
| role-docs-admins | Administradores de la documentación |
| role-org-admins | Administradores de la organización |

Documenta el propósito y la regla de pertenencia de cada grupo en el espacio de documentación y revisa los grupos cada trimestre.

## Cambio de rol

Agrega primero los grupos nuevos, verifica el acceso, luego retira los anteriores y registra el cambio. Nunca acumules roles con el tiempo.

## Baja

| Cuándo | Haz |
|---|---|
| Día de la salida | Desactiva la cuenta (o deja que lo haga el sistema de identidad); revoca todos los tokens personales y autorizaciones de aplicaciones; transfiere la propiedad de las páginas críticas; reasigna los elementos abiertos; retírala de todos los grupos; anota el retiro en el registro de bajas |
| En 24 horas | Verifica que la persona no pueda iniciar sesión; revisa credenciales compartidas y cuentas de servicio; revisa la actividad reciente en la bitácora de auditoría; transfiere la propiedad de los espacios; actualiza los líderes de proyecto y de área; retírala de las cuentas de proveedores |
| En 7 días | Confirma que no queden sesiones activas; revisa las integraciones que creó; revisa las reglas que posee; actualiza dashboards y filtros; pide al gerente que confirme las transferencias |

Antes de desactivar, audita lo que posee: elementos abiertos, proyectos que lidera, espacios y páginas, filtros guardados y dashboards. Reasigna cada uno antes del retiro.

Retención: conserva su contenido según la política; archiva o transfiere los espacios personales; marca la cuenta como desactivada, no eliminada, para el rastro de auditoría; procesa una solicitud de eliminación cuando la ley lo exija.

## Revisión trimestral de accesos

1. Genera un reporte de usuarios y accesos.
2. Envíalo a cada gerente para su equipo.
3. Los gerentes confirman o señalan a cada persona.
4. El administrador aplica los cambios aprobados.
5. Archiva la evidencia.

Lista de verificación:

- [ ] Las cuentas activas coinciden con la lista vigente de personas
- [ ] No hay cuentas de personas que se fueron
- [ ] La pertenencia a grupos coincide con los roles
- [ ] El acceso de administrador está limitado a personas aprobadas
- [ ] Las cuentas de contratistas e invitados tienen fechas de término válidas
- [ ] Las cuentas de servicio tienen un responsable documentado
- [ ] Las cuentas sin inicio de sesión en 90 días están señaladas
- [ ] Se registran la fecha de revisión, la firma del gerente, los cambios y las excepciones con su aprobación; próxima revisión programada

## Automatiza donde puedas

Aprovisionamiento desde el sistema de identidad, sincronización de grupos y desactivación al salir; una lista de verificación de alta disparada desde el sistema de personas; grupos asignados a partir de atributos del departamento; elementos de revisión recurrentes; alertas para cuentas sin multifactor tras 7 días, cambios en grupos de administración, una lista semanal de cuentas nuevas y desactivadas, y una lista mensual de cuentas inactivas.

## Cómo saber que funcionó

- Una persona nueva pasa la lista de verificación de alta e inicia sesión con el grupo correcto el primer día.
- Quien se va no tiene acceso, ni elementos propios, ni propiedad de páginas al terminar el día, y el registro lo muestra.
- La última revisión tiene fecha, firmas y cambios registrados.
