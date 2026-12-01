# Accesos y permisos

Decide quién puede ver y cambiar qué, cómo entra y sale la gente, y cómo se revisan los accesos.
Úsalo cuando: arranca un proyecto, un contratista entra o se va, o toca una revisión de accesos. El diseño de accesos a nivel de producto está en `/pm:access-control`.

## Roles y grupos

| Grupo | Tracker | Documentación | Notas |
|---|---|---|---|
| Administradores | Configuran, administran usuarios | Administran el espacio | Una o dos personas |
| Líder del proyecto | Edita, administra sprints | Edita, aprueba | |
| Equipo | Edita su propia área | Edita | |
| Contratistas | Editan los elementos asignados | Editan las páginas asignadas | Con límite de tiempo |
| Interesados | Lectura | Lectura, comentarios | |

Otorga por grupo, nunca por persona. Cada persona recibe el grupo más acotado que le permita hacer su trabajo (mínimo privilegio).

## Alta

1. El líder del proyecto levanta una solicitud con rol, grupo, fecha de inicio y de término.
2. El administrador aprovisiona la identidad y la pertenencia al grupo.
3. La persona confirma que el acceso funciona; se revisan tanto el tracker como la documentación.
4. Paquete de bienvenida: página de resumen, roles, cadencia, plantillas.

## Contratistas y baja

- Define una fecha de término al crear la cuenta; el acceso vence por defecto.
- Al salir: retíralo de los grupos el mismo día, reasigna los elementos abiertos, transfiere la propiedad de las páginas, revoca las credenciales compartidas y rota cualquier secreto que tuviera.
- Confirma el retiro por escrito en el registro de accesos.

## Lista de verificación de identidad e inicio de sesión único

- [ ] Las cuentas vienen del sistema de identidad, no de contraseñas locales
- [ ] Inicio de sesión único obligatorio para el tracker y la documentación
- [ ] Autenticación multifactor requerida
- [ ] Grupos sincronizados desde el sistema de identidad cuando sea posible
- [ ] Cuentas de invitados o externas señaladas y con límite de tiempo
- [ ] Acciones de administrador registradas en bitácora

## Secretos

Solicita las credenciales con tiempo (el ejemplo de `assets/impediment-register.md` muestra lo que cuestan las credenciales tardías), guárdalas en un gestor de secretos y nunca las escribas en tickets ni en páginas.

## Cadencia de revisión

Mensual para contratistas y administradores; en cada hito para todos. Registra fecha, revisor y cambios.

## Cómo saber que funcionó

- Cada cuenta corresponde a un grupo y tiene un responsable y, en el caso de contratistas, una fecha de término.
- Un contratista que se va no tiene acceso al terminar el día.
- La última revisión de accesos tiene fecha y sus cambios están registrados.
