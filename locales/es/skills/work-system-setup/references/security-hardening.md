# Endurecimiento de seguridad

Una lista de verificación para endurecer los ajustes de identidad, acceso, datos y aplicaciones de un sistema de trabajo (tracker, espacio de documentación, repositorio de código) con un calendario para repetirla.

Úsalo cuando: se configura un sistema de trabajo, se acerca una auditoría o una revisión del cliente, o un incidente sugiere ajustes débiles. Las altas y bajas están en `references/user-lifecycle.md`; el modelo de permisos está en `references/permission-schemes.md`.

## Identidad y autenticación

Despliegue del inicio de sesión único:

1. Verifica tu dominio y reclama todas las cuentas de la organización.
2. Configura el protocolo de inicio de sesión con tu proveedor de identidad.
3. Define una política de autenticación que exija el inicio de sesión único para las cuentas administradas.
4. Prueba con un grupo piloto antes que con todos.
5. Desactiva el inicio de sesión con contraseña para las cuentas administradas.

Lista de verificación:

- [ ] Dominio verificado y cuentas reclamadas
- [ ] Asignación de atributos: correo, nombre visible, grupos
- [ ] Cierre de sesión único configurado
- [ ] La política exige el inicio de sesión único
- [ ] Cuenta de administrador de emergencia, guardada de forma segura
- [ ] Sincronización automática de usuarios y grupos desde el proveedor de identidad

Multifactor:

- [ ] Obligatorio para todas las cuentas administradas, por política y no por recomendación
- [ ] Llaves de hardware preferidas para administradores; aplicación autenticadora como mínimo para los demás
- [ ] Códigos por mensaje de texto desactivados
- [ ] Códigos de recuperación generados y guardados de forma segura

Sesiones:

- [ ] Tiempo de inactividad de máximo 8 horas; tiempo absoluto de 24 horas
- [ ] Reautenticación para operaciones sensibles
- [ ] Sesiones concurrentes monitoreadas
- [ ] Las sesiones terminan al cambiar la contraseña

## Controles de acceso

Lista de direcciones permitidas de red:

- [ ] Habilitada, con rangos de oficinas, salidas de VPN y direcciones de servidores de automatización
- [ ] Cada rango documentado con su motivo; revisado cada trimestre
- [ ] Usuarios móviles y remotos cubiertos por VPN o acceso condicional

Tokens de API:

- [ ] Inventario de todos los tokens, con propósito y responsable
- [ ] Vigencia máxima de 90 días con rotación programada
- [ ] Cuentas de servicio para las integraciones, no tokens personales
- [ ] Uso monitoreado; tokens revocados al salir una persona
- [ ] Inicio de sesión delegado para integraciones en contexto de usuario; tokens solo entre servicios
- [ ] Tokens guardados en un gestor de secretos, nunca en código ni en páginas; alcances (scopes) mínimos

Modelo de permisos:

- [ ] Permisos globales revisados cada trimestre
- [ ] Grupos, no individuos
- [ ] Acceso basado en roles en el tracker
- [ ] Administración de espacios de documentación solo para responsables nombrados
- [ ] Administradores del sistema limitados a dos o tres personas
- [ ] Todo permiso otorgado a «cualquiera» o a «todos los usuarios con sesión» auditado
- [ ] Permisos directos a usuarios retirados donde exista un grupo

## Auditoría y monitoreo

Monitorea: inicios de sesión y fallos; cambios de permisos (proyecto, espacio, globales); creación y desactivación de cuentas y cambios de grupo; creación y revocación de tokens; instalación y actualización de aplicaciones; exportaciones de datos; cambios de configuración de administradores.

Configuración: habilita la bitácora de auditoría de la organización; conserva al menos un año; exporta a un almacén central de bitácoras; alerta ante patrones sospechosos; revisa cada mes; documenta el procedimiento de respuesta.

| Alerta | Nivel | Ejemplos |
|---|---|---|
| Inmediata | Crítico | Más de 5 inicios de sesión fallidos en 10 minutos; derechos de administrador a un usuario inesperado; token creado por una cuenta que no es de servicio; exportación o eliminación masiva; aplicación nueva con permisos amplios |
| El mismo día | Advertencia | Nuevo administrador; cambio de un conjunto de permisos; cambio de la política de autenticación; cambio de la lista de direcciones permitidas; desactivación de un usuario por confirmar |

## Protección de datos

- [ ] Región de datos elegida y productos fijados a ella; documentada para auditorías; ten en cuenta que algunos metadatos pueden ser globales
- [ ] Cifrado en reposo y en tránsito verificado; considera llaves en poder del cliente donde se ofrezcan
- [ ] Restricciones para páginas y elementos sensibles; etiquetas de clasificación (público, interno, confidencial)
- [ ] Tipos de adjuntos restringidos si hace falta; exportaciones masivas monitoreadas
- [ ] Reglas para detectar datos personales y credenciales

## Dispositivos móviles

- [ ] Registro administrado obligatorio; cifrado del dispositivo y bloqueo de pantalla exigidos
- [ ] Borrado remoto disponible; dispositivos con root o jailbreak bloqueados
- [ ] Copiar y pegar limitado a aplicaciones administradas; PIN a nivel de aplicación
- [ ] Dispositivos y versiones de sistema operativo aprobados; actualizaciones automáticas
- [ ] Límites de acceso sin conexión y duración de la caché; bitácoras revisadas cada mes

## Aplicaciones de terceros

- [ ] Lista aprobada; instalaciones restringidas a administradores
- [ ] Revisa los permisos y las certificaciones del proveedor antes de instalar; alcance de solo lectura frente a lectura y escritura
- [ ] Responsable y motivo de negocio registrados por aplicación
- [ ] Auditoría trimestral; retira aplicaciones sin uso durante 90 días; alerta ante nuevas instalaciones y cambios de permisos

## Documentación de cumplimiento

Política del sistema de trabajo, matriz de control de accesos (roles, permisos, motivo), plan de respuesta a incidentes, clasificación de datos, notas de riesgo de terceros, revisión de seguridad anual. Relaciona los controles con los marcos que exigen tus clientes (por ejemplo SOC 2, ISO 27001, GDPR, HIPAA) y conserva la evidencia.

## Calendario

| Tarea | Frecuencia | Responsable |
|---|---|---|
| Auditoría de permisos | Trimestral | Administrador |
| Rotación de tokens | Cada 90 días | Responsables de integraciones |
| Revisión de aplicaciones | Trimestral | Administrador |
| Revisión de la bitácora de auditoría | Mensual | Seguridad |
| Revisión de la lista de direcciones permitidas | Trimestral | Administrador |
| Revisión de la política de autenticación | Semestral | Seguridad |
| Evaluación completa | Anual | Seguridad |
| Revisión de accesos de usuarios | Trimestral | Gerentes y administrador |
| Verificación de la región de datos | Anual | Cumplimiento |
| Auditoría de móviles | Trimestral | Administrador |

## Cómo saber que funcionó

- Cada línea de la lista de verificación está marcada, exenta con un motivo por escrito, o tiene un responsable y una fecha.
- Una cuenta de prueba sin multifactor no puede iniciar sesión, y ningún token tiene más de 90 días.
- La bitácora de auditoría tiene una revisión mensual con fecha y el calendario muestra las próximas fechas de vencimiento.
