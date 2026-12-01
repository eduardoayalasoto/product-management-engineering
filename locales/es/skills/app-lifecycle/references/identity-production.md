# Identidad en producción

Principios para operar un proveedor de identidad alojado (inicio de sesión, workspaces, roles, planes) desde desarrollo hasta producción. Úsalo cuando agregues inicio de sesión, organizaciones, roles o facturación, cuando el inicio de sesión no haga nada o aterrice mal, o cuando crees la instancia de producción.

Donde los valores por defecto o los quickstarts del proveedor contradigan este archivo, gana este archivo. Usa las skills de agente propias del proveedor para el detalle de la API, fijadas. Decide primero el modelo de acceso (`/pm:access-control`).

## Las decisiones

1. **Verifica, nunca decodifiques, siempre detrás de una sola costura de sesión.** Un módulo es el único lugar donde se lee la sesión para identidad y derechos. Las pruebas sustituyen un verificador simulado cuando falta la llave secreta; el modo sin llave es solo para desarrollo.
2. **Guarda solo ids del proveedor.** Lee nombres y correos al momento de renderizar. Solo la tabla de workspaces (y una tabla de miembros donde se registra la autoría) guarda ids del proveedor.
3. **La autorización vive con los datos, no en una lista de rutas.** El middleware solo adjunta la sesión. Cada página y acción protegida verifica por sí misma; una verificación solo en un layout no es una verificación.
4. **Los componentes propios del proveedor son la superficie de inicio de sesión**, vestidos con los ajustes de apariencia usando los design tokens, nunca reconstruidos. Ubica sus controles por la clase de element-key, nunca por su redacción.
5. **El inicio de sesión aterriza en el inicio de miembros, nunca en la página principal.** Las redirecciones de respaldo nombran el inicio de miembros, el cierre de sesión regresa a la página principal, y el inicio de miembros envía a un visitante sin sesión al inicio de sesión con una dirección de retorno. Cuando el inicio de miembros se mueve, mueve con él cada redirección, enlace y correo.
6. **La puerta de entrada no lee ninguna sesión.** Las páginas públicas nunca llaman a la costura de sesión ni redirigen lejos a un visitante con sesión; el único botón del encabezado se etiqueta a partir de la cookie del cliente.
7. **En el modelo de organizaciones, "se requiere membresía" se activa en la configuración, antes de la primera migración.** Así cada miembro pertenece a una organización, que es el workspace dueño de sus datos. Costo: un miembro nuevo se encuentra primero con un paso de elegir organización; hasta completarlo la sesión está pendiente y se trata como sin sesión. En el modelo individual, las organizaciones permanecen apagadas.
8. **La administración de organizaciones es el modal propio del proveedor.** Agrega lo que le falta como una página personalizada dentro de él, cuyas acciones de servidor vuelven a resolver al llamador y a verificar el permiso.
9. **Los planes y las funcionalidades viven en un archivo que aplica la CLI del proveedor, y una prueba lee de vuelta cada instancia contra él.** Las funcionalidades restringidas se ocultan de la tabla de precios y viajan en el token de sesión; un módulo de planes las mapea a capacidades. Un llamador sin sesión (token de API, job) lee la suscripción para obtener el id del plan y toma las funcionalidades de ese plan de la lista de planes, nunca de las funcionalidades incrustadas en la suscripción. Ningún precio se escribe en el código de la aplicación.
10. **Nunca ligues una funcionalidad de facturación a un permiso del proveedor.** Con la facturación activada, el proveedor restringe los permisos por funcionalidad, así que una suscripción vencida quita en silencio una capacidad a mitad de sesión. Los roles deciden quién puede actuar, las funcionalidades cuánto. Vende el tamaño del equipo con un límite de asientos, nunca un rol como funcionalidad. Concede "administrar facturación" solo al rol de administrador, en cada instancia.
11. **La política de seguridad de contenido (CSP) viene del middleware del proveedor**, nunca una escrita a mano. Admite un origen de terceros solo cuando su integración esté conectada, y comprueba los encabezados en respuestas crudas (un nonce por petición, sin framing, política de referrer estricta).
12. **Ningún otro runtime recibe la llave secreta** (puede suplantar a cualquier usuario); lee un espejo de planes que escribe la app.

## Configurarlo, en orden (primero desarrollo)

1. Crea la aplicación desde la página de llaves del panel, no desde su prompt de scaffolding.
2. Establece el modelo de workspace antes de la primera migración y antes de la facturación. Apaga las rutas de eliminación propias del proveedor (un administrador que elimina una organización, un usuario que elimina su propia cuenta) hasta que el producto pueda eliminar lo que posee un workspace.
3. Configura un segundo rol solo si el producto lo tiene: renombra el rol de miembro por defecto a ese, deja el de administrador como está, no definas permisos del proveedor.
4. Activa el modo de prueba antes de la suite de navegador autenticada, cambia su código de verificación por defecto (es la contraseña de todas las cuentas de prueba) y crea a mano un usuario con dirección de prueba como comprobación.
5. Configura la facturación solo cuando el producto cobre, después de las organizaciones: gratis más un plan de paga, escritos en el archivo de facturación y aplicados en dos comandos, primero un dry run leído y luego el real.
6. Activa el consentimiento legal expreso al registrarse una vez que las páginas legales estén en vivo (`/pm:legal-privacy`).
7. Configura los ajustes de OAuth solo para un servidor MCP autenticado por miembro (`/pm:product-mcp`): ninguna aplicación OAuth hecha a mano, registro de cliente publicado activado, PKCE obligatorio, tokens de acceso JWT con la claim de audiencia, scopes por defecto y luego una lectura de vuelta por instancia. Las fallas de red al verificar son errores de servidor reintentables, nunca respuestas de token inválido, y el acceso al workspace se vuelve a verificar en cada petición porque la verificación sin conexión no puede ver un permiso revocado hasta que el token vence.

## La instancia de producción

Al salir a producción, como parte de mantener separados los recursos de producción:

- Sus propias llaves, ninguna compartida con desarrollo. Funcionan solo en los dominios para los que está configurada la instancia: un sitio que también responde en el subdominio por defecto del host sirve páginas ahí pero rechaza el inicio de sesión.
- Sus propios registros DNS (inicio de sesión, cuentas, correo, firma), solo DNS, con el host de inicio de sesión vigilado por el monitor externo: si dejan de resolver, el inicio de sesión falla mientras cada página y la ruta de salud siguen respondiendo con éxito.
- Su propio cliente OAuth para cada inicio de sesión social (desarrollo usa unos compartidos prestados); rota un secreto creando uno nuevo, pegándolo y luego eliminando el viejo.
- Una cuenta de pagos real, cuando el producto cobra, con el archivo de facturación aplicado a producción (primero dry run) y leído de vuelta.
- Cada otra configuración del panel aplicada de nuevo y leída de vuelta; un clon de desarrollo carece de configuraciones que solo establece la API.

Una vez que existe una rama de producción, la rama del producto nunca compila con valores de producción (`references/environments-and-secrets.md`).

## Variables

- Llave publicable: se necesita en el build, riesgo bajo, pública por diseño. Llave secreta: crítica (suplantación). El esquema verifica la forma de cada llave y rechaza un valor con forma de secreto en la variable pública, en el build, con una prueba unitaria de que el mensaje no contiene el secreto.
- El secreto de firma de webhooks permanece vacío, sin ruta de webhook, hasta el primer cliente de paga o solicitud de eliminación; entonces consume los eventos user-deleted y organization-deleted.

## Qué registrar, con lecturas de vuelta fechadas

Instancias; modelo de workspace; roles y su mapeo; archivo de facturación, ids de funcionalidades restringidas y la lectura de vuelta de cada instancia; quién tiene administrar-facturación; cuentas de prueba (una por rol); webhooks consumidos; las cookies que el proveedor establece a visitantes sin sesión (la página de privacidad las nombra); ajustes de OAuth de organizaciones y MCP; DNS de producción y consentimiento, confirmados por una persona. Una captura de pantalla registra la intención, no el valor vivo: vuelve a leerlo antes de apoyarte en él.

## Trampas

- El modo de prueba es un interruptor del panel y la suite autenticada depende de él: descártalo primero cuando esa suite falle al iniciar sesión mientras la suite pública está en verde.
- Una instancia de desarrollo a veces rechaza una acción en silencio. Descarta primero el arnés: una acción antes de que cargue el script de cliente del proveedor también responde como sin sesión, así que espera después de cada navegación.
- Después de una versión mayor, los componentes de con sesión y sin sesión pueden eliminarse: ramifica en el servidor y pasa al proveedor el nonce de la petición, nunca renderizado dinámico.
- La redirección de inicio de sesión del servidor puede ignorar la dirección de inicio de sesión configurada: establece la variable o redirige tú mismo.
- El identificador de una funcionalidad del panel se deriva de su nombre visible al crearla, y un parche solo de funcionalidades puede mover funcionalidades al plan gratuito: parcha con el bloque de planes.

## Cómo saber que funcionó

- Un usuario nuevo se registra desde un teléfono contra producción y aterriza en el workspace y el rol correctos; las páginas servidas llevan la llave publicable de producción.
- Cada configuración del panel tiene una lectura de vuelta o captura de pantalla con fecha.
- Se vigila desde fuera el inicio de sesión, no solo la ruta de salud.
