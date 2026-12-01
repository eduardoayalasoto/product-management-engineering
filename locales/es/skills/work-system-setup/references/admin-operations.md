# Operaciones de administración

Trabajo recurrente del administrador más allá de altas y permisos: grupos, configuración del inicio de sesión único, administración de aplicaciones, rendimiento, integraciones, ajustes globales, gobernanza, gestión de cambios, recuperación, incidentes y métricas.

Úsalo cuando: administras el sistema de trabajo, planeas un cambio global, o debes responder a un incidente o a una auditoría. Relacionado: `references/user-lifecycle.md`, `references/security-hardening.md`.

## Grupos

1. Crea grupos por equipo, por rol y por proyecto (nomenclatura en `references/user-lifecycle.md`).
2. Escribe el propósito de cada grupo y su regla de pertenencia donde el equipo pueda leerlos.
3. Asigna permisos por defecto a cada grupo y luego agrega a las personas.
4. Verifica la pertenencia listándola.
5. Revisa y depura cada trimestre.

## Configuración del inicio de sesión único

1. Elige el proveedor de identidad.
2. Captura el id de entidad, la dirección de inicio de sesión y el certificado de firma del proveedor.
3. Prueba con un administrador mientras el inicio de sesión con contraseña sigue activo.
4. Prueba con un usuario normal.
5. Habilítalo para la organización y luego hazlo obligatorio.
6. Activa el aprovisionamiento automático.
7. Verifica: el inicio de sesión funciona y la bitácora muestra eventos de inicio de sesión exitosos.
8. Monitorea la bitácora de inicios de sesión.

## Administración de aplicaciones

1. Evalúa la necesidad y la evidencia de seguridad del proveedor (evaluación, informes de pruebas, certificaciones).
2. Pruébala en un sandbox.
3. Compra o inicia una prueba desde la página de suscripción.
4. Instala, configura y capacita a los usuarios.
5. Verifica que aparezca en la lista de instaladas y pase una verificación de salud.
6. Monitorea el uso; revisa cada año si sigue haciendo falta.

## Rendimiento

| Área | Acciones |
|---|---|
| Tracker | Archiva proyectos antiguos; reconstruye el índice cuando la búsqueda falla; elimina flujos de trabajo y esquemas sin uso; vigila colas e hilos |
| Documentación | Archiva espacios inactivos; elimina páginas huérfanas; vigila el índice y la caché |
| Cadencia | Verificación de salud diaria; reporte de rendimiento semanal; planeación de capacidad mensual; revisión de optimización trimestral |

## Integraciones

| Común | Propósito |
|---|---|
| Chat | Notificaciones del tracker y la documentación |
| Repositorio de código | Vincula commits y ramas con elementos |
| Reuniones | Enlaces desde elementos y páginas |
| Sistemas de clientes | Mediante un conector, solo cuando estén dentro del alcance |

Pasos: lista los alcances (scopes) necesarios; autentica (los tokens van a un gestor de secretos, no en texto); asigna los campos y el flujo de datos; prueba con datos de ejemplo; documenta un runbook; capacita a los usuarios; verifica la entrega con un evento de prueba; monitorea la salud.

## Ajustes globales

| Área | Ajustes |
|---|---|
| Tracker | Tipos de elemento y conjuntos de tipos a nivel organización; plantillas y esquemas de flujo de trabajo; campos y contextos compartidos; reglas de notificación y texto de correos |
| Documentación | Plantillas a nivel organización; tema e identidad de marca; qué componentes están habilitados |
| Seguridad | Política de contraseñas, duración de sesión, controles de tokens, región de datos, bitácora de auditoría |

Bitácora de auditoría: habilita el registro completo, expórtalo mediante la interfaz de la plataforma y conserva según la política (los regímenes de cumplimiento a menudo exigen hasta siete años).

## Gobernanza

- Accesos: revisión trimestral de todas las personas; retira cuentas inactivas; limita los administradores de la organización a dos o tres; audita sus acciones cada mes; exige autenticación multifactor a todos los administradores.
- Nomenclatura: claves de proyecto de tres o cuatro mayúsculas; nombres de tipo con mayúscula inicial en cada palabra; campos compartidos con un prefijo; espacios con prefijo de equipo o proyecto; títulos de página descriptivos; etiquetas en minúsculas con guiones.

## Gestión de cambios

| Cambio | Procedimiento |
|---|---|
| Mayor | Anuncia con dos semanas de anticipación; prueba en un sandbox; escribe un plan de reversión; ejecuta fuera de horas pico; revisa después |
| Menor | Anuncia con 48 horas de anticipación; registra en el registro de cambios; monitorea |

## Recuperación

- Respaldos automáticos diarios; verificación manual semanal; retención de 30 días; copia guardada fuera del sitio.
- Simulacro de recuperación trimestral; documenta el procedimiento; mide el tiempo de recuperación y la ventana de pérdida de datos.

## Incidentes

| Nivel | Significado | Primera respuesta |
|---|---|---|
| P1 | Sistema caído | 15 minutos |
| P2 | Función importante dañada | 1 hora |
| P3 | Problema menor | 4 horas |
| P4 | Mejora | 24 horas |

Pasos: reconoce y registra; evalúa el impacto y el nivel; avisa a los interesados; encuentra la causa raíz (página de salud de la plataforma y estado del proveedor); corrige; verifica con un usuario afectado y una verificación de salud; realiza un análisis posterior y registra las lecciones (`/pm:risks`).

## Métricas

Salud del sistema: usuarios activos (diarios, semanales, mensuales), uso de almacenamiento, límites de API, salud de las integraciones, tiempos de respuesta. Uso: proyectos y espacios más activos, crecimiento del contenido, participación, patrones de búsqueda. Cumplimiento: revisiones completadas, hallazgos de auditoría, inicios de sesión fallidos, uso de tokens.

## Escalamiento

| Escalar al proveedor | Involucrar a seguridad | Delegar en |
|---|---|---|
| Caída, lentitud en toda la organización, pérdida o corrupción de datos, dudas de licencias, migraciones complejas | Incidentes, accesos inusuales, preparación de auditorías, revisión de seguridad de una nueva integración | Experto en tracker para ajustes de proyecto; experto en documentación para ajustes de espacio; facilitador del sprint para el flujo de trabajo del equipo; líder del proyecto para insumos de planeación |

Avisa al experto en tracker de nuevos flujos de trabajo compartidos, campos, conjuntos de permisos y automatización; al experto en documentación de nuevas plantillas y conjuntos de permisos de espacio; al líder del proyecto del uso, la capacidad, el costo y el estado de cumplimiento; al facilitador del sprint de los accesos del equipo, opciones de tablero, reglas e integraciones.

## Cómo saber que funcionó

- Cada cambio global tiene fecha de anuncio, registro de pruebas y plan de reversión.
- Los respaldos se restauraron en un simulacro durante el último trimestre, con tiempo de recuperación medido.
- El registro de incidentes muestra un tiempo hasta la primera respuesta dentro de la meta del nivel.
