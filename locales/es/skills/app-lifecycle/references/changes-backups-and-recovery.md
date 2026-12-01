# Cambios, backups, incidentes y reconstrucción

Cubre cómo los cambios de esquema se encuentran con el código en ejecución, qué contiene y qué no contiene un backup, qué hacer cuando algo se rompe o se filtra, y cómo reconstruir todo desde cero. Úsalo cuando escribas una migración, promuevas un release, planees backups, manejes un incidente o escribas un runbook de recuperación.

## ¿Un push aplica migraciones?

Averígualo, escribe la respuesta con la fecha en que se leyó y nunca lo supongas.

- El deploy de un host entrega código y nunca toca la base de datos, sin avisar. El código que llama a una función que producción no tiene falla en cada página afectada.
- La integración con git de un proveedor de base de datos puede aplicar migraciones con un push a la rama que sigue, compitiendo con el build del host.
- En ambos casos: lee el registro de migraciones de producción antes de cada promoción y, tras el visto bueno del dueño, aplica las migraciones pendientes con la CLI antes del push, para que el push no encuentre nada pendiente.

## La ventana entre aplicar y desplegar

Después de aplicar una migración y antes de que el nuevo build esté en vivo, el código viejo llama al esquema nuevo. "Código viejo" es todo build que sigue sirviendo: la app y cada runtime desplegado por separado. Escribe cada migración pendiente para que sobreviva a esa ventana.

- Una función reemplazada conserva cada parámetro que pasa la llamada desplegada, con valores por defecto para los nuevos.
- Un nuevo rechazo se condiciona a un estado que ninguna fila existente pueda tener.
- Renombrar o eliminar una columna o tabla requiere tres pasos: agregar la nueva junto a la vieja y mantenerlas sincronizadas (trigger o vista); entregar a cada runtime código que use la nueva; eliminar la vieja en una migración posterior, cuando todos estén en vivo. Una copia única no basta, porque se pierden las escrituras durante la ventana. O nombra la interrupción.
- Un permiso revocado también es una eliminación: agrega la nueva ruta, redespliega cada consumidor hacia ella uno por uno, confirma cada uno y entonces revoca.
- Una migración que contrae espera fuera del directorio de migraciones hasta que todos los runtimes se hayan movido, porque el siguiente push aplica todo lo que esté dentro.
- Pregunta de cada archivo: ¿elimina o reescribe datos, y funciona el código nuevo antes de que se aplique?

Nombra la ventana, lo que se rompe dentro de ella y cualquier efecto de datos de una sola vez en el go/no-go, en cada promoción con una migración una vez que el producto tiene usuarios.

## Rollback

El esquema solo avanza. Un deploy anterior regresa solo cuando se sabe que corre contra el esquema actual. Si una migración eliminó algo que usa el build anterior, primero una migración hacia adelante probada lo restaura. Un error se corrige con una migración compensatoria, nunca editando una ya aplicada. Los valores de tiempo de build requieren un rebuild para cambiar.

El estado se lee, nunca se recuerda: el registro de cada ambiente se lee por separado, y un conteo en un documento es un recibo de ese momento.

## Datos que guarda el producto

- Declara la retención prometida, dónde se registra en la fila y si un trabajo la hace cumplir. Mientras el trabajo no exista, ninguna pantalla ni página legal promete eliminación automática.
- Di en cascada a qué llega eliminar un workspace y compruébalo en un fixture de integración.
- Guarda lo mínimo sobre las personas: ids del proveedor de identidad para los miembros, hashes para los visitantes anónimos. Sin correos, direcciones IP, copias de perfil ni cuerpos de mensajes guardados en los logs. Lista cada tabla que guarda algo que una persona escribió, porque la página de privacidad debe nombrar cada una y el borrado debe alcanzarla.
- Los webhooks de eliminación del proveedor de identidad llegan antes del primer cliente de paga o de la primera solicitud de eliminación. Hasta entonces el documento dice que están ausentes.

## Backups y restauración

- Decide a partir de un punto de recuperación declarado: cuántos datos puede permitirse perder el producto. Lee la postura real del proveedor en lugar de suponerla.
- Ejecuta un ensayo de restauración en un proyecto aislado y registra fecha y resultado. Hasta entonces escribe "no verificado", nunca el calendario del proveedor como evidencia.
- Un backup de base de datos no es el sistema. Mantén una tabla de lo que ningún backup contiene, dónde vive cada cosa y cómo se recupera: estado de la caja y certificados, secretos del host y de los workers (de solo escritura, por lo que solo se recuperan de los archivos del operador), los propios archivos del operador, llaves irreemplazables, los usuarios y la configuración del proveedor de identidad (la base de datos solo guarda ids), registros DNS y configuraciones que solo existen en un panel. Todo lo que tenga una sola copia en una máquina o en un panel es un riesgo clasificado con una fila en el backlog.

## Incidentes

- La ruta de salud reporta la configuración y el estado de la base de datos y es lo que sondea el monitor de disponibilidad. Cada otro runtime necesita su propia verificación externa, y un dead-man switch corre fuera del sistema que vigila (`/pm:measure-operate`).
- Di con claridad cuando el seguimiento de errores no está conectado.
- Cuando hay más de un runtime, mantén una tabla de síntomas: síntoma, primera revisión (solo lectura), causas habituales. Escríbela mientras las causas están frescas.
- Lista los botones de pánico que tiene el código: congelar el recurso principal, rotar el secreto de la base de datos o de identidad, rotar el secreto de la cookie anónima (los visitantes pasan a ser nuevos, las filas quedan huérfanas, no perdidas), detener un worker, endurecer los límites del edge.
- Una llave filtrada sigue de inmediato el orden de rotación y se registra. Si se está usando en tu contra, revoca primero y acepta que todos los que la tienen fallarán hasta actualizarse. Un secreto que estuvo en una variable pública durante un build fue servido.

## El registro del ambiente

La última sección del documento de ambientes: una fila por evento del ambiente, con fecha, referencias, conteos y el comando que los produjo. Eventos: una migración aplicada a producción, una rotación, un runtime desplegado a mano (con su commit), un incidente. Un release en sí pertenece al plan y al historial de releases, no aquí.

## Reconstruir desde cero

Se debe una vez que el producto corre más de lo que construye su host. Escribirlo es la manera más barata de descubrir lo que el repositorio no puede reproducir.

Primera sección, para leer antes que nada: configuraciones de panel sin exportación, registros hechos a mano (DNS, correo, reglas de límite), scripts guardados en otro lugar y lo que hacían, rarezas de proveedores descubiertas al construir. Cada una recibe un comando en el repositorio o una fila en el backlog.

Orden típico, primero desarrollo y producción de la misma manera con valores generados nuevos; cada paso es una fila del registro:

1. Cuentas, herramientas, ramas, un checkout de operador por ambiente.
2. Dominio y DNS, con tokens de operador acotados por ambiente.
3. Proyecto de base de datos y esquema, cada uno alcanzado con su propia cadena de conexión, registro de migraciones leído de vuelta.
4. Credenciales de base de datos, una por componente, contraseñas generadas localmente y nunca impresas.
5. Secretos generados, con copias fuera de la máquina de los irreemplazables.
6. Instancia del proveedor de identidad, DNS, configuración, facturación.
7. La app en su host: sitios, dominios, variables marcadas como secretas, ruta de salud respondiendo.
8. Cada otro runtime, en orden de dependencia.
9. Verificación de extremo a extremo: ruta de salud, estado de cada runtime, un camino real por cada uno, inventario actualizado.

Cada paso registra lo que necesita, el comando y su salida de éxito, a dónde van sus valores y cuánto tarda. Remite a otros runbooks en lugar de repetirlos.

## Cómo saber que funcionó

- Cada promoción con una migración nombra su ventana y el registro de migraciones leído antes y después.
- Un ensayo de restauración tiene fecha y resultado, o el backup se etiqueta como "no verificado".
- Una persona que no lo construyó puede reconstruir un ambiente de desarrollo a partir del runbook.
