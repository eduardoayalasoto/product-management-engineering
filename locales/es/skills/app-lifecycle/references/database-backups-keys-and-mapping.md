# Base de datos: proyectos, llaves, backups y el mapeo verificado

Propósito: Mantener separados los proyectos de desarrollo y producción, registrar el mapeo verificado, y manejar backups, rotación de llaves y contraseñas de login.

Úsalo cuando configures proyectos y llaves, planees backups, o rotes una llave o una contraseña de login. Las migraciones están en `references/database-migrations-and-promotion.md`.

## Backups, llaves y el mapeo verificado

- Desarrollo y producción son proyectos separados con conjuntos de llaves separados (o una rama de producción, a elección del dueño). La herramienta nunca se enlaza; los comandos de administración sin destino de base de datos reciben una opción project-ref con un token que llegue a ese proyecto y pueden dejar un archivo de enlace que hay que borrar. En producción esos comandos son del dueño, en el panel o con un token de solo lectura con límite de tiempo.
- Después del go-live mantén los builds de la rama del producto con valores de desarrollo (un valor por contexto de deploy por rama) o ejecuta dos sitios, cada uno construyendo solo su propia rama.
- Registra el mapeo verificado: qué ref es desarrollo y cuál producción, la fecha y el comando; la versión mayor de base de datos de cada proyecto (pueden diferir y nada avisa de un cambio); que la herramienta no está enlazada a nada. Una rama de desarrollo es hija del proyecto de producción y no aparece en el listado de proyectos.
- Tabla de variables: URL de la base de datos (baja), llave privilegiada (crítica), llave publicable solo para pruebas (ninguna, no está en el esquema del runtime), URLs por componente (lo que ese componente puede hacer), cadena de conexión de administrador de producción (solo operador, crítica, porque puede crear logins). Ninguna lleva nunca prefijo público; el esquema verifica la forma de la llave secreta.
- Backups: lee la postura (el listado de backups y si la recuperación a un punto en el tiempo está activa); con solo backups diarios el punto de recuperación llega a un día. Decide a partir de un punto de recuperación declarado, ensaya una restauración en un proyecto aislado, registra la fecha y el resultado, y escribe «no verificado» hasta entonces.
- Rotar la llave privilegiada: crea una nueva junto a la vieja, actualiza a cada titular y despliega cada uno, verifica que la app lee la base de datos y luego borra la vieja (irreversible, por eso al final). Una llave filtrada sigue el mismo orden de inmediato; si se usó en tu contra, borra primero.
- La contraseña de un login: cámbiala de la misma manera en que se creó el login (generada localmente, guardada primero, enviada en un archivo SQL temporal, borrado en el mismo paso, URL con TLS verificado, session pooler en máquinas sin IPv6), y luego vuelve a desplegar ese componente en el mismo minuto porque pierde la base de datos entretanto. Si el comando falló, la contraseña vieja sigue vigente: no vuelvas a desplegar; vuelve a ejecutar desde el archivo del operador.

## Cómo saber que funcionó

- El mapeo de ref a entorno, la versión mayor de cada base de datos y que nada está enlazado quedan registrados con fecha.
- Un ensayo de restauración tiene fecha y resultado, o los backups se etiquetan «no verificado».
- La llave privilegiada se rotó creando primero una nueva y borrando al final la vieja.
