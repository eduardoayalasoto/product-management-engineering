# Los documentos y pruebas que sostienen el modelo de acceso

Propósito: qué deben decir sobre el acceso los documentos de permisos, arquitectura y flujos, las pruebas que lo demuestran y cómo lee un dueño la matriz contra la intención.
Úsalo cuando: escribes o revisas esos documentos, escribes una prueba de denegación o revisas una matriz de permisos.

Los documentos se escriben en el mismo cambio que el código que describen, y cada uno abre con "Implementación actual, <fecha>".

## El documento de permisos

Se actualiza en el mismo cambio que cualquier ruta, rol o permiso; se lee antes de agregar uno. Cinco secciones:

1. **Identidad y propiedad.** Las sesiones de miembro prueban la membresía del workspace; la cookie anónima, si existe, prueba solo a un visitante que regresa; ninguna ruta lleva ambas. Nombra el módulo que verifica las sesiones y las tres funciones por sus nombres reales. Declara el modelo de workspace. Declara que el claim de organización activa dice dónde actúa quien llama, no de quién es lo que pidió. Lista toda otra cookie propia con sus atributos, y las cookies del proveedor de identidad medidas en una visita sin sesión iniciada.
2. **Roles y capacidades.** Una tabla de capacidad por actor. Actores: el público anónimo (si lo hay), cada rol y un miembro de otro workspace. Capacidades: todas las que el producto tiene o tendrá. Cada celda nombra la cadena de permiso que la controla. Debajo: las cadenas de permiso y qué roles se mapean a cada una. Las pantallas leen booleanos derivados de permisos y nunca nombres de rol; un control y cada oración sobre él se muestran bajo el permiso que verifica su acción.
3. **Aún no implementado.** Agrupado por la fase dueña, con lo que lo sustituye hoy. Un permiso que nadie tiene pertenece aquí.
4. **La postura de acceso de la base de datos.** Quién tiene la única llave, qué significa denegar todo, qué permisos se revocaron, qué escrituras deben pasar por funciones y el conjunto de pruebas que lo demuestra. Las excepciones heredadas están en el backlog con un disparador de reapertura.
5. **Roles frente a entitlements.** Qué preguntas responde un rol y cuáles una funcionalidad del plan; dónde se leen los entitlements; cualquier espejo y marca del plan y la declaración de que ningún permiso ni cuota lee el espejo; la declaración de que ninguna funcionalidad está asociada a un permiso del proveedor; o, para un producto sin facturación, una línea que lo diga.

## Las secciones de acceso del documento de arquitectura

Documenta lo que existe; lo que está planeado es una fila del backlog.

- **Fronteras:** di lo que no está (ninguna llave de base de datos en el navegador, ningún token de identidad reenviado a la base de datos, ninguna suscripción en tiempo real desde el navegador), que las lecturas en vivo no usan caché, cómo se arma la política de seguridad de contenido, que el enmarcado está denegado y que la indexación está excluida para las páginas con id imposible de adivinar.
- **Rutas:** ruta, comportamiento, acceso (el permiso verificado, o público). Inexistente y ajeno dan la misma respuesta.
- **Propiedad y autorización:** la tabla de workspaces, las tres funciones, lo que el bootstrap anónimo hace y no hace, denegar todo como respaldo, qué escrituras deben usar funciones porque una actualización directa eludiría una cuota contada.
- **Datos e invariantes:** la cadena de propiedad, una tabla de garantía a mecanismo de aplicación, el orden de bloqueo.
- **Planes y entitlements** (solo con facturación): el módulo del plan, cada funcionalidad con lo que desbloquea y su alternativa gratuita, la costura que la lee, qué función recibe cada cuota, cualquier marca y su vigencia.
- **Límites de tasa (rate limits):** reglas de borde por superficie con números; presupuestos por actor como superficie, llave, presupuesto, rechazo; la nota de que un rechazo en el borde llega como una llamada rechazada.
- **Feeds:** qué devuelve y qué retiene cada lectura pública (la lista de permitidos).
- **Riesgos conocidos:** cada uno atado al lugar donde vive, con mitigación o fila del backlog.

## El documento de flujos

Solo los recorridos en los que se ejercitan permisos, integridad de datos, efectos secundarios, dinero, privacidad o seguridad operativa. Cada flujo declara: el actor y la precondición; el resultado de éxito; los pasos a través de pantalla, servidor, datos, trabajos y proveedores; **la verificación de autorización en cada paso protegido, con su caso de denegación**; cada cruce de frontera de confianza; y qué hace un reintento incierto (un id de solicitud más un estado final deseado hace seguro un reintento; un interruptor alternante no). Primeros flujos: inicio de sesión y creación del workspace; crear y cerrar el recurso principal; la primera acción anónima; la acción de una sola vez y su segundo intento rechazado; todo lo que cambie lo que muestra una superficie pública. Después, una sección por capacidad conforme aterriza: moderación, bloqueos e invitaciones, rechazos de facturación, correo, trabajos y tokens.

## Matriz de pruebas de autorización

| Prueba | Dónde | Qué demuestra |
|---|---|---|
| Entre tenants | Toda ruta que toca datos | Un miembro de A con los ids de B es rechazado con la misma respuesta que un id inexistente |
| Invariante | Acciones de una sola vez y cuotas | El segundo intento es rechazado; diez creaciones simultáneas contra un límite de uno dejan un solo ganador |
| Sanitizador | Renderizado de texto no confiable | Una etiqueta de script se renderiza como texto |
| Idempotencia | Solicitudes y trabajos reintentados | Dos ejecuciones actúan una sola vez |
| Scope del token | Todo lo que acepta tokens | Un token hace solo lo que permiten su scope y su workspace |

Ejecuta las invariantes y las carreras contra la base de datos real mediante las funciones reales, con la identidad simulada detrás de la misma costura que el proveedor. Una suite de navegador con sesión iniciada como cada rol de una organización, junto al público anónimo, ejercita la matriz con miembros reales.

## Reglas que nacieron de bugs

- **Las verificaciones de origen deben sobrevivir a los encabezados reales del navegador**, no a un origen ordenado (ver `references/threat-classes.md`).
- **Afirma un rechazo en una llamada a función remota por estado, código y mensaje juntos.** Una llamada que no coincide con ninguna función responde no encontrado antes de cualquier verificación de privilegios, así que una prueba que espera solo no encontrado pasa contra un esquema sin la función; y una sonda de denegación con nombres de argumento equivocados no demuestra nada.
- **El rechazo de una pasarela no es prueba de denegación de la base de datos.** Una llave ausente se omite con ruido; una llave configurada que es rechazada falla; admite la llave antes de afirmar el código de permiso denegado de la base de datos.
- **Una cuota ausente es un error**: una prueba que no pasa ninguna cuota debe ser rechazada.
- **Nunca afirmes con un condicional un control que existe solo en algunos estados.** Pasa justo cuando el control está ausente; mueve la verificación a un arnés que tenga el estado.

## Lectura de la matriz contra la intención

La matriz es la base de toda prueba y revisión automatizada futura; sin ella un agente no distingue un bug de una funcionalidad. El dueño la lee como la persona que decidió qué es el producto, con dos preguntas por fila: ¿esto es lo que quería?, y ¿el código hace esto o solo lo dice el documento? Las filas equivocadas se corrigen con una oración ("un moderador no debería poder X"); el agente cambia código y documento juntos. Léela de nuevo después de cada fase que agregue un rol o una capacidad. Verificar mecánicamente el código contra la matriz es una comparación entre lo previsto y lo implementado (`/pm:ai-in-product` usa lo mismo para las fichas de agente; `/pm:quality-launch` para la liberación).

## Cómo saber que funcionó

- La matriz, la tabla de rutas y las pruebas coinciden fila por fila; un permiso cambiado cambió las tres cosas en un solo cambio.
- Todo flujo con un paso protegido lista su caso de denegación y tiene una prueba.
- El dueño ha leído la matriz y respondido las dos preguntas para cada fila, con los cambios registrados.
