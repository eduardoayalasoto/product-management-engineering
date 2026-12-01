# Listado en plataforma de asistentes: sin inicio de sesión, direcciones compartidas y pruebas

Propósito: cómo sabe quién llama un servidor sin inicio de sesión, cómo limitar a usuarios que comparten direcciones y cómo probar un plugin antes de la aprobación.

Úsalo cuando: el plugin tiene una superficie anónima, dimensionas límites para llamantes compartidos, o pruebas antes de que la plataforma apruebe. Los hints por solicitud, el inicio de sesión y las declaraciones de herramientas están en `references/assistant-platform-server-and-oauth.md`.

## Una superficie sin inicio de sesión

Por defecto, usa inicio de sesión en un producto con cuentas. Una superficie anónima es una decisión de producto registrada en el registro de decisiones, con costos: una segunda puerta de entrada, sus propios límites y vigencias, una carga de divulgación.

- **La identidad es el id de usuario anonimizado, y es una afirmación de la plataforma solo cuando la plataforma envió la solicitud.** Verifica primero a quien llama, por los rangos de direcciones de salida publicados por la plataforma (obtén la lista de forma programada, conserva la lista anterior si falla una actualización, acepta solo una respuesta exitosa que se pueda interpretar, rechaza toda llamada sin lista) o por TLS mutuo (un certificado encadenado a la autoridad intermedia de la plataforma con su nombre documentado).
- **Controla las llamadas a herramientas, no el descubrimiento.** El portal escaneó desde fuera de los rangos de direcciones de la plataforma: un endpoint que rechazaba todo lo externo recibió "authorization required" y no permitió el envío. Initialize, ping, el listado de herramientas y las notificaciones devuelven solo la lista pública de herramientas; las llamadas a herramientas quedan detrás de la verificación. Tres pruebas: un externo lista las herramientas; la llamada de un externo con un sujeto falsificado es rechazada; una llamada desde una dirección permitida tiene éxito.
- **La dirección verificada debe ser la de quien llama.** Detrás de un proxy de CDN todos los llamantes eran el borde del proxy: la verificación de conector de la plataforma fue rechazada y todo límite por dirección recayó en unas pocas direcciones compartidas, mientras cada página seguía respondiendo con éxito. Mantén el DNS sin proxy, o confía en el header de dirección de cliente del proxy solo en un origen que rechace el tráfico no enviado a través del proxy.
- **Sin sujeto, sin acción:** un error de herramienta y nada creado.
- **Un modo de prueba que nunca llega a producción:** las evals locales necesitan una bandera que admita a cualquier llamante bajo una identidad de prueba fija, separada de la bandera que habilita la superficie, protegida en el esquema del ambiente (probada con pruebas unitarias en ambos sentidos bajo una configuración de producción). Pon ambas en la lista previa al envío: superficie encendida en producción, modo de prueba apagado.
- **Declara "none" en el paquete y nunca completes un inicio de sesión en el portal.** Una verificación de dirección en las llamadas a herramientas no es un inicio de sesión.

## Direcciones compartidas y límites

La plataforma llama desde una salida compartida, así que todos los usuarios de un plugin llegan desde pocas direcciones y un límite por dirección los estrangula juntos. Limita por usuario (el usuario del token, o el id anonimizado en una superficie sin inicio de sesión), y fija cualquier respaldo en el borde para la ruta MCP un orden de magnitud por encima del presupuesto de un cliente. Decídelo antes del listado, no después del primer día ajetreado.

## Pruebas antes de la aprobación

Antes de la aprobación el plugin solo corre desde una fuente local (un marketplace local en la app de escritorio o en un agente de código). Por eso:

1. **Inspector de protocolo:** cada herramienta con entradas representativas, de borde, sin identificador y vacías; validación de esquemas, errores de autenticación, anotaciones, el resultado legible por el modelo.
2. **En el asistente, como un conector personalizado creado como plugin** contra producción: instálalo, inicia una conversación nueva, menciónalo. Ejecuta un conjunto de evaluación de solicitudes directas, indirectas, seguimientos que reutilizan ids de un resultado anterior, escrituras que necesitan confirmación y solicitudes que no deberían llamar nada; registra la herramienta, los argumentos, el resultado y la confirmación de cada una, con la fecha.
3. **El plugin completo desde una fuente local,** con las skills en juego: cada skill se activa para las solicitudes previstas, frases similares se comportan igual, las solicitudes no compatibles no activan el plugin, cada prompt inicial se completa.
4. **Evals de enrutamiento en CI o bajo demanda,** los cinco y tres casos de revisión desde un solo archivo, cada uno ejecutado mediante un agente de código en modo no interactivo con el servidor conectado, un sandbox de solo lectura y la aprobación de herramientas en aprobar, retomando el hilo para un caso de seguimiento y verificando qué herramientas se dispararon. Pasa el prompt por entrada estándar sin shell (un prompt se partió en un ampersand a través del shell de comandos de Windows). Es evidencia sobre los metadatos, no una promesa sobre la plataforma. Ejecútalo contra un servidor local en modo de prueba.
5. **El video,** al final, contra producción (`references/assistant-platform-review.md`).

## Cómo saber que funcionó

- Sin inicio de sesión: un listado externo de herramientas tiene éxito, una llamada externa con un sujeto falsificado es rechazada y una dirección permitida tiene éxito.
- Existe un límite por usuario y el respaldo en el borde está un orden de magnitud por encima del presupuesto de un cliente.
- El conjunto de evaluación, las evals de enrutamiento y el video están registrados con fechas.
