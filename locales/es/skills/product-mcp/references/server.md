# El servidor: quién puede llamarlo, la ruta, límites y log

Propósito: las reglas del endpoint alojado al que se conectan los agentes externos.
Úsalo cuando: construyes o cambias la ruta, su inicio de sesión o sus límites, o necesitas las reglas de la primera llamada y de los errores (la decisión sobre la superficie anónima está en `references/anonymous-surface.md`).

## La primera llamada

- **Rechaza por defecto un workspace inexistente:** "organization not found", con "Open your organization's dashboard before connecting".
- **Aprovisiona en la primera llamada autorizada solo cuando el dueño elija el registro iniciado por el agente**, con membresía requerida y la creación automática de la primera organización habilitada en el proveedor. Verifica el token y gasta el presupuesto de admisión antes de crear cualquier cosa.

## La ruta

- **HTTP sin estado con respuestas JSON.** Un POST ejecuta mensajes; sin id de sesión, sin canal de streaming, sin lotes (recházalos y regístralos), sin recursos ni prompts. Responde con la versión del protocolo del cliente cuando se soporte y con la más reciente en caso contrario.
- **Acepta el campo de metadatos reservado en cada solicitud.** Los clientes envían hints ahí en cada llamada; un esquema que lo rechaza rompe a los clientes reales. Mantén la validación estricta de entradas en los argumentos de una herramienta, nunca en los parámetros de la solicitud.
- **Verifica los encabezados antes del cuerpo:** tipo de contenido JSON (si no, tipo de medio no soportado), accept que nombre ambos tipos de respuesta (si no, no aceptable), cuerpo mediante el único lector con tope (de 16 a 64 KB es suficiente).
- **GET y OPTIONS sin credenciales reciben el mismo 401 y desafío que POST**, de modo que un cliente nativo que sondea primero descubra el inicio de sesión; con credenciales, método no permitido. Los demás métodos son método no permitido sin leer una credencial.
- **Todo 401 lleva el encabezado de desafío** que apunta al documento de metadatos del recurso específico de la ruta, más un marcador de token inválido cuando se presentó una credencial.
- **El descubrimiento es público, abierto a cualquier origen, con caché de una hora:** el documento del recurso protegido en la dirección específica de la ruta y en el alias de la raíz, ambos nombrando el endpoint exacto; el documento del servidor de autorización retransmite el del proveedor tras verificar su emisor, y responde un bad gateway sin caché cuando no se puede leer al proveedor.
- **La ruta no otorga acceso desde el navegador entre orígenes.** Una solicitud sin metadatos de fetch ni origen es un cliente nativo juzgado solo por su bearer; una que lleve cualquiera de los dos debe ser del mismo origen según la verificación de origen de la app.
- **Las rutas de descubrimiento y la ruta del servidor eluden el middleware de sesión;** la ruta autentica el bearer por sí misma y nunca lee una cookie de sesión.

## Errores: tres capas

| Capa | Cuándo | Forma |
|---|---|---|
| HTTP | Autenticación, organización, membresía, tasa, negociación, tamaño | El objeto de error del producto, con el encabezado de desafío en 401 y retry-after en 429 |
| Protocolo | JSON malformado, solicitud inválida, método o herramienta desconocidos, argumentos inválidos | Un error de protocolo estándar |
| Herramienta | La llamada se ejecutó y el producto la rechazó: no encontrado, un límite, un estado del ciclo de vida | HTTP 200, bandera de error activada, el objeto de error como texto, sin contenido estructurado |

**Una caída del verificador o de la membresía es "authorization unavailable" (503), nunca 401.** Un 401 manda al cliente por todo el flujo de inicio de sesión, que no puede reparar una caída. Un presupuesto rechazado dentro de una llamada a herramienta sigue la capa de herramienta y lleva el retraso de reintento en el objeto de error además del encabezado.

## Límites

- **Un presupuesto de admisión por usuario verificado, gastado antes de la consulta de membresía,** con llave solo en el usuario, no en el cliente: el registro es abierto, así que un id de cliente no cuesta nada acuñarlo, y de otro modo un miembro rechazado podría multiplicar las consultas en vivo.
- **Un presupuesto del workspace compartido por todas las superficies, tokens y clientes** (por ejemplo 30 por minuto en el plan gratuito, 120 en el de pago) es más simple de explicar en una página de precios que uno por superficie.
- **La ruta sin autenticar sigue abierta.** Las credenciales inválidas no gastan presupuesto de actor y cada rechazo escribe una fila de log, así que una inundación de bearers basura cuesta una llamada y un insert cada una. Fija un respaldo en el borde alto: los servidores de los directorios llaman desde direcciones compartidas.

## El log por llamada

- **Una sola función escribe cada fila,** de modo que ninguna superficie se desvíe; las funciones de autenticación reportan al llamante conforme lo establecen, de modo que un rechazo aún diga quién era.
- **Columnas:** hora, fuente, tipo de autenticación, método (o patrón de ruta), herramienta, workspace, un actor contable (id de fila del token, o hash con llave del usuario), etiqueta del cliente, estado, resultado (ok o el código de error, incluidos los errores de herramienta dentro de un 200), duración.
- **La etiqueta del cliente** viene primero del id de cliente OAuth verificado, luego de la información autodeclarada del cliente, luego del user agent; la información autodeclarada nunca atribuye una escritura.
- **Sin argumentos, contenido, direcciones ni tokens.** La retención es un número que la página de privacidad declara y que una prueba mantiene igual al del trabajo que la aplica (13 meses es un valor por defecto razonable).
- **Se escribe después de la respuesta,** de modo que registrar nunca retrase ni cambie una respuesta; una escritura fallida se cuenta y se descarta.
- **Para saber qué envía un cliente, registra formas, nunca valores:** nombres de encabezados, nombres de claves de parámetros, versiones de protocolo. Los nombres también son texto del llamante; descarta uno que parezca una dirección, un id o una llave. Un diagnóstico nunca cuesta la fila; reintenta una escritura solo después de un error que demuestre que no se escribió nada.

## Cómo probarlo

- **Prueba una autorización real de inicio de sesión fuera de la compuerta** con un script que maneje el registro, PKCE, el inicio de sesión y el consentimiento (con una elección explícita entre dos organizaciones), el intercambio del código y un listado de herramientas, solo contra un ambiente de prueba; imprime claims de una lista de permitidos, estados y nombres de herramientas.
- **Haz que el dueño pruebe el endpoint con un cliente real contra producción,** y registra el cliente, la fecha y qué se llamó.
- **Después de cada despliegue:** los tres documentos de descubrimiento responden 200; un POST sin autenticar al endpoint de miembros devuelve 401 con la dirección de metadatos específica de la ruta y sin marcador de token inválido; el log contiene la fila propia de la prueba de humo.

## Cómo saber que funcionó

- Una sonda sin autenticar recibe el desafío, un cliente con sesión iniciada lista y llama herramientas, y un miembro degradado es rechazado en la siguiente llamada.
- Cada una de las tres capas de error tiene una prueba, incluida "una caída es 503, no 401".
- El log muestra la fila de la prueba de humo con cliente, resultado y duración y nada del cuerpo de la solicitud.
