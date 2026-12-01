# Correo transaccional

Entrega duradera y honesta del correo de la app: se envía una vez en la práctica, nunca se pierde, con baja en un clic. Úsalo cuando agregues correo transaccional o de alertas, elijas un proveedor, o depures "se envió dos veces" y "nunca llegó". Aplica a cualquier proveedor con una API de envío HTTP. El correo propio del proveedor de identidad (códigos de inicio de sesión, invitaciones) no está cubierto.

Cuatro términos: un evento es lo que ocurrió; un mensaje es un correo sobre ese evento para un destinatario; un recibo es la fila duradera que dice qué pasó con ese mensaje; el remitente (sender) convierte los recibos pendientes en llamadas al proveedor, dondequiera que corra.

## Qué manda

1. **El evento y su mensaje pendiente se confirman juntos.** Un trigger en la tabla del evento escribe una fila de outbox en la misma transacción, única por evento y tipo. El código que inserta el evento y "luego pone el correo en cola" tiene una ventana de fallo. Un escritor restringido necesita un trigger de definidor privilegiado, nunca un permiso de inserción en el outbox.
2. **Un recibo por mensaje, único, escrito antes de enviar nada.** Unidad: evento, canal, destinatario, con una restricción de unicidad para que expandir dos veces no agregue nada. Un recibo guarda el id del miembro, nunca su dirección; las direcciones se leen del proveedor de identidad al momento del envío. Si no se puede leer, el evento espera; nunca se expande a una lista vacía.
3. **Reclama bajo un lease, envía solo mientras el reclamo esté fresco, marca solo mientras siga siendo tuyo.** Reclama los recibos vencidos con bloqueo de filas skip-locked para que dos remitentes nunca reclamen uno; una pasada puede repetirse, traslaparse o perderse y alcanzarse después. Marca con una condición sobre el token del reclamo; cero filas actualizadas significa que el reclamo se perdió. Desde un runtime cuya conexión puede caerse, reclama uno a la vez.
4. **Clasifica la respuesta del proveedor.**
   - Aceptado (un id de mensaje): enviado, con el id.
   - Rechazó este mensaje (dirección inválida, destinatario inactivo): fallido con tus propias palabras, nunca se reintenta.
   - No lo tomó (429, 5xx, token rechazado, la petición nunca salió): regresa a pendiente con retraso creciente (30 s, 1, 2, 5, 10, 30 minutos, luego cada hora), fallido tras un número fijo de intentos.
   - Sin respuesta (timeout, conexión caída, fallo antes de la marca): permanece en envío. Una petición que nunca salió de la máquina es segura de reintentar de inmediato; una que salió y agotó el tiempo no lo es.
5. **Un envío sin respuesta se resuelve, nunca se reenvía a ciegas.** Con una llave de idempotencia, reintenta con el id del recibo como llave y un cuerpo compuesto de forma determinista. Sin ella, pon el id del recibo en los metadatos del mensaje y busca por él en el proveedor: encontrado significa enviado y conciliado; no encontrado significa enviar; si la búsqueda falla, espera. Pregunta solo después de que haya vencido el lease, porque la búsqueda va con retraso respecto a la aceptación y parpadea. Concilia contra el servidor que envió, de modo que una rotación de token se quede en un solo servidor.
6. **No existe el exactly-once.** Di "al menos una vez, con duplicados poco frecuentes" y no prometas nada más en textos, documentos o términos. Aún puede salir un duplicado si el proveedor acepta una petición mucho después de que el remitente se rindió, si la búsqueda no se ha estabilizado o después de que vence una llave de idempotencia. Un mensaje puede marcarse como fallido aunque el destinatario lo haya recibido. Un canal al que no se puede preguntar (una API de chat sin búsqueda) es a lo sumo una vez: marca un envío sin respuesta como fallido, diciendo que pudo haber llegado, y nunca reenvíes.
7. **Los tiempos encajan.** Con lease L, frescura F y timeout de envío T, lo más tarde que el proveedor puede aceptar es F + T después del reclamo, y la búsqueda se hace no antes de L después de él. Haz que L - F - T sea mucho mayor que el tiempo de estabilización de la búsqueda (por ejemplo L 300 s, F 120 s, T 10 s).
8. **La baja es de un clic por POST, y un GET nunca actúa.** Todo mensaje al que se puede dar de baja lleva el encabezado list-unsubscribe con una dirección HTTPS y el encabezado de post de un clic (RFC 8058), ambos cubiertos por la firma DKIM.
   - La dirección de un clic actúa solo con un POST cuyo cuerpo es el valor de un clic, responde directamente (sin redirección), no necesita cookie ni inicio de sesión y no tiene verificación de origen; el token es la autoridad.
   - Un GET va a una página que verifica el token, dice qué se detendrá y tiene un botón. El enlace del pie de página también va ahí.
   - El token es el id del recibo más un HMAC de él, determinista para que un envío reintentado lleve el mismo enlace, verificado en tiempo constante antes de cualquier consulta. Rotar su secreto rompe todos los enlaces ya enviados: rota solo después de una filtración.
   - Detiene lo que alcanzó ese recibo: el recibo de un miembro suprime a ese miembro en ese canal. Un correo de confirmación no lleva baja.
9. **Una dirección que alguien escribió recibe un correo de confirmación y nada más hasta que se confirme.** El enlace lleva un token aleatorio guardado solo como hash, vence en días y se confirma con la pulsación de un botón, no al abrir el enlace. Los correos de confirmación tienen su propio presupuesto de envío por miembro y workspace, porque van a direcciones que la app no conoce.
10. **Un servidor de proveedor (o cuenta, proyecto) y un token por ambiente.** El token de desarrollo nunca envía a clientes; el de producción nunca está en un archivo de desarrollo.
11. **Desarrollo envía todo el correo a la dirección de descarte del proveedor, y producción rechaza esa configuración.** Cada recibo registra que fue redirigido y la pantalla lo dice. El build de producción y cada deploy de producción del remitente rechazan una redirección no vacía.
12. **Desactiva el rastreo en cada mensaje**, en cada llamada de envío, no solo en la configuración del servidor: sin píxeles de apertura ni enlaces reescritos. Texto plano a menos que se necesite más. El pie dice, con veracidad para ese destinatario, por qué lo recibe.
13. **Los logs guardan ids y conteos, nunca cuerpos, destinatarios ni el cuerpo de respuesta del proveedor.** Un recibo guarda el número de error del proveedor y tus propias palabras.

## Mensajes que dependen unos de otros

Un seguimiento (un "resuelto" tras un "abierto") va solo adonde fue el primero: su recibo existe solo si existe el del primero para ese canal y destinatario, lo registra como predecesor, se reclama solo cuando el primero está enviado y nunca se envía si el primero falló (la función de reclamo lo cierra como fallido en la misma transacción). Ningún canal agregado en medio recibe un seguimiento solo.

## Configurarlo

- Verifica el dominio del remitente antes del primer envío: SPF, DKIM y el registro de return-path, todos solo DNS. Una política en solo monitoreo sin reportes deja que cualquiera suplante el dominio: clasifícalo como un riesgo y endurécela cuando el correo fluya.
- Una cuenta nueva de proveedor puede estar restringida hasta ser aprobada; el código lo reporta en palabras claras.
- Establece juntos el token del proveedor y la dirección del remitente, o deja ambos vacíos. El secreto de baja es una llave irreemplazable (`references/environments-and-secrets.md`).
- El remitente corre en cualquier lugar al que un horario pueda llamarlo. Un runtime distinto de la app recibe su propia credencial de base de datos limitada a las funciones del remitente y se despliega por separado (`references/data-and-database-production.md`). Los remitentes que se traslapan son seguros por el punto 3, lo que hace seguros los cambios de uno a otro.

## Comprobarlo

Prueba las funciones reales del remitente contra una base de datos real con cada migración, usando un proveedor falso que pueda aceptar, rechazar, fallar o colgarse:

- un envío reintentado tras un 5xx sale una vez; una respuesta perdida se resuelve por búsqueda sin un segundo envío; un fallo antes del proveedor se envía en la siguiente pasada;
- varios remitentes compitiendo envían cada recibo una vez; un rechazo no se reintenta; un reclamo vencido nunca envía y su marca es rechazada;
- un seguimiento espera a su primero, omite un canal no alcanzado y nunca envía tras un primero fallido;
- la redirección se registra y un build de producción con ella establecida falla;
- baja: un GET no cambia nada, un POST sin el cuerpo de un clic es rechazado, un token falsificado se rechaza antes de cualquier consulta.

Luego ensaya el proveedor real usando solo direcciones de descarte: un evento, un mensaje, una segunda pasada que no envía nada y un fallo simulado después del envío que se resuelve por búsqueda sin una segunda copia. Retrocede la fecha de un reclamo en lugar de esperar a que venza el lease, y espera a que la búsqueda responda "encontrado" varias veces seguidas primero. Corre el ensayo propio de producción antes de que los clientes dependan de él.

## Cómo saber que funcionó

- Un mensaje real llegó una vez a una bandeja real, y un reintento no envió un segundo.
- La baja en un clic funcionó desde el mensaje tal como se recibió.
- Los textos y términos del producto nunca dicen "exactamente una vez".
