# Instrumentación de producto

Cómo medir lo que hizo la gente en un producto ya lanzado sin cookies de analítica, mantener la configuración honesta y privada, y dejar que el agente lea los datos de vuelta. Úsalo cuando agregues analítica, grabaciones de sesión o mapas de calor, o preguntes "qué hicieron los usuarios".

Empieza la siguiente ronda desde lo que la gente hizo después del lanzamiento: clics, puntos donde se detuvo, cosas que nadie encontró. Fecha cada afirmación de un proveedor en la que te apoyes; los proveedores cambian sin avisar.

## El valor por defecto y la opción

- **Usa por defecto una herramienta de grabación de sesiones y mapas de calor sin cookies**: grabaciones de una sola página cada una, con las cookies del proyecto apagadas y el consentimiento de almacenamiento denegado desde la página, de modo que no establece ninguna cookie y no puede seguir a un visitante entre visitas. No la uses en un producto dirigido a menores cuando el proveedor indique que no debe usarse.
- **Obtén la decisión de consentimiento del dueño antes de activar incluso una etiqueta sin cookies.** Los reguladores leen la regla sobre el acceso al equipo terminal como aplicable a los scripts que hacen que el navegador envíe información. El dueño decide con asesoría legal si se requiere consentimiento donde se ofrece el producto; nunca lo plantees como algo resuelto (`/pm:legal-privacy`).
- **Agrega una herramienta de analítica de eventos cuando una pregunta necesite eventos**: embudos de landing page anónimos y sin cookies, y conteos dentro de un día. La retención, el uso por cuenta y los experimentos necesitan un identificador que perdure, lo que vuelve personales los datos y deshace el modo sin cookies. Pregunta al dueño por separado antes de agregar un id persistente o de ampliar más allá de la landing page, y construye y revisa cada uno como un cambio propio.
- Pueden correr las dos. Empieza con la herramienta de grabación en la landing page y agrega eventos cuando una pregunta nombre uno.

## Qué manda

1. **Apagado sin un id de proyecto.** Un id vacío significa ningún script, ninguna petición y nada a lo que dar consentimiento. Desarrollo lo deja vacío, para que las propias pruebas del dueño nunca lleguen a los datos.
2. **Una herramienta sin cookies tiene dos mitades, y solo una es código.**
   - El dueño apaga las cookies del proyecto en el panel del proveedor y toma una captura de pantalla de la configuración.
   - El código define la cola de la herramienta y niega el consentimiento de almacenamiento antes de que corra la etiqueta. Si se llama antes de que exista la cola, la negación lanza una excepción y nadie lo nota.
   - Lee páginas, flujos y puntos de detención, no visitantes ni páginas por sesión: sin cookies cada vista de página es su propia sesión y cada visitante cuenta como nuevo. Algunos proveedores también aplican por defecto un modo de consentimiento a visitantes de ciertas regiones.
   - Prueba la negación y mide el almacenamiento con la etiqueta corriendo: una prueba unitaria falla si aparece "granted" en cualquier lugar o si la negación no se pone primero en cola; una prueba de navegador con el id de un proyecto de pruebas comprueba que el script cargó (un id desconocido no carga nada), luego visita cada página etiquetada y lee las cookies, el almacenamiento local y de sesión, e IndexedDB. La política de privacidad promete ambas mitades, y una persona puede cambiar la configuración del panel. Corre la prueba en vivo en cada release que toque una página etiquetada o la etiqueta.
3. **Agrega la frase de la política junto con la etiqueta y condiciona su renderizado** a que el id de proyecto esté establecido, para que ningún deploy nombre una herramienta que no carga. Una prueba legal fija ambos estados.
4. **La política de seguridad de contenido admite los orígenes de la herramienta solo cuando esté conectada.**
5. **Etiqueta solo la landing page, como un documento propio**, servido fuera del router del lado del cliente de la app, porque las herramientas de grabación siguen el historial del mismo documento y registran direcciones y referrers.
   - Carga la etiqueta solo cuando sus entradas sean seguras: la ruta raíz, query y fragmento vacíos, y un referrer vacío o de solo origen. De lo contrario déjala apagada.
   - Abre cada salida como una carga de documento completo, con enlaces y formularios nativos. Envía una política de referrer strict-origin en todo el sitio y verifica las respuestas crudas en la landing page y en una página a la que se llega por un id.
   - Prueba el aislamiento con la etiqueta corriendo: una llegada limpia la inicia; los casos con query, fragmento y referrer inseguro la dejan apagada; cada enlace y formulario del mismo origen sale con una carga completa y sin ninguna petición posterior al host de analítica; revisa el cierre de sesión, Atrás y recargar.
   - Etiqueta otra página solo después de que el dueño lo decida, con el enmascaramiento más estricto de la herramienta, indicado en la política.
6. **El agente lee los datos de vuelta por sí mismo**, mediante el MCP o la API de solo lectura del proveedor, con un token que creó el dueño. El token es un valor del operador, uno por ambiente, nunca en el runtime de la app.

## Cuando la landing page comparte el router de la app

Usa esto solo cuando el dueño lo elija. Agrega la etiqueta solo a un documento cuyo historial de navegación contenga únicamente la landing page (revisa las entradas de navegación del navegador para encontrar exactamente una entrada del mismo documento, y no agregues nada donde falte esa API). Los enlaces de la landing pueden llevar ids de clic de anuncios y el id de suscriptor de una plataforma de correo, que son datos personales: nombra al dueño cada uno de esos parámetros antes de poner la etiqueta, y haz que el proveedor los enmascare o decide con asesoría legal registrarlos. Nunca los elimines en el navegador, porque el router vuelve a escribir la dirección original. Haz que toda salida sea un enlace simple, prohíbe la librería de cliente del proveedor de identidad en la página, mantén la política de referrer en todo el sitio y prueba cada salida y ruta de historial (Atrás, recargar, un enlace a la raíz) para verificar cargas completas y ninguna petición de analítica. Sostén la prohibición con un guard de código fuente que falle ante cualquier importación así alrededor de la landing page.

## Consentimiento y comprobación

Comprueba que la etiqueta sigue la decisión de consentimiento (`/pm:legal-privacy` para banner, control del pie de página y política). Una prueba unitaria falla si la etiqueta puede cargar antes del consentimiento. Una prueba de navegador comprueba que los scripts, las peticiones y el almacenamiento siguen ausentes antes de aceptar y después de rechazar. Cuando la aceptación condiciona una etiqueta sin cookies, de todos modos pon primero en cola la negación de almacenamiento. Para una herramienta de eventos: activa el modo sin cookies tanto en el código como en la configuración del proyecto (sin la configuración, los eventos sin cookies se ignoran), enmascara los parámetros de datos personales, incluidos los que falten en la lista propia de la herramienta, iníciala solo dentro del mismo componente etiquetado y agrega un guard de código fuente contra importaciones en otros lugares. Deja que el dueño elija la región de datos según dónde estén los usuarios, y considera un proxy inverso a través del dominio propio del producto, que puede capturar más eventos; la política entonces admite solo ese dominio.

## Leerlo de vuelta

Lee los datos, responde la pregunta y pésala contra cada hipótesis (`/pm:discovery`). Agrega el servidor MCP del proveedor con alcance de usuario o local, nunca en una configuración versionada, porque la credencial viaja con él, y lista la copia en el documento de variables. Los límites de exportación pueden ser estrechos (unas pocas peticiones al día que cubren de uno a tres días recientes), así que una lectura semanal son siete lecturas diarias, cada una guardada en notas como conteos y rutas con cada id de una dirección reemplazado por un placeholder. Gasta la cuota en la pregunta hecha, no en explorar. Para herramientas de eventos usa el modo de solo lectura.

## Lo que hace el dueño a mano

1. Crear un proyecto para el sitio de producción, y un segundo solo para pruebas (su id únicamente en el ambiente de pruebas).
2. Apagar las cookies y tomar una captura de pantalla de la configuración.
3. Resolver el enmascaramiento de parámetros antes de cualquier configuración con router compartido.
4. Dar al agente el id de producción solo después de la decisión de consentimiento y las verificaciones de aislamiento; desarrollo se queda vacío.
5. Generar el token de lectura y agregarlo en su propia terminal, nunca pegado en una sesión ni en un repositorio.
6. Decidir el consentimiento, aprobar la línea de la política y aceptar el acuerdo de procesamiento de datos aplicable, la región de datos y el periodo de retención donde el proveedor actúa como encargado del tratamiento.

## Cómo saber que funcionó

- Cada visita a una página etiquetada no deja ninguna cookie de analítica ni id almacenado en el navegador, y su grabación aparece en el panel.
- El agente respondió una pregunta sobre los visitantes de ayer mediante su conexión de lectura sin pedir una captura de pantalla.
- La página de privacidad nombra la herramienta solo cuando su id de proyecto está establecido.
