# Facturación de identidad: la verificación manual del nivel de pago y las trampas

Propósito: La única verificación manual de que un nivel de pago realmente otorga más, y las trampas de facturación que fallan en silencio.

Úsalo cuando verifiques un nivel de pago de punta a punta o depures una cuenta que paga y recibe límites gratuitos. El código y las pruebas están en `references/identity-billing-in-code-and-tests.md`.

## Verifica una vez a mano: el nivel de pago realmente otorga más

Suscríbete a través de la tabla de precios en desarrollo en modo de prueba con la tarjeta de prueba del gateway, luego haz lo que agrega el nivel de pago, en el navegador y mediante un token de API del espacio de trabajo cuya siguiente solicitud deba ver la asignación de pago; cancela y verifica que ambos conserven las funciones de pago hasta la fecha final mostrada. Si se rechaza, una de tres cosas está mal: el plan está en la pestaña de usuario en lugar de la pestaña de organización (lee el tipo de pagador del endpoint de planes de facturación); un slug de función no coincide con los literales del módulo de planes; o solo se rechaza el token porque los slugs se leen de las funciones embebidas del ítem en lugar de la lista de planes.

## Trampas

- La pestaña del plan debe coincidir con el modelo de espacio de trabajo. Los planes de usuario y de organización viven en pestañas separadas, los slugs tienen scope por pestaña y un plan no puede cambiar de pestaña después de su creación, así que un plan en la pestaña equivocada se construye dos veces. La versión más silenciosa: planes en la pestaña de usuario con selección de organización forzada, de modo que el nivel de pago es inalcanzable para todos sin que quede nada en ningún log.
- En el panel el slug de una función se genera a partir de su nombre visible al crearla («Up to 1,000 participants / room» se convierte en un slug que no coincide con nada, y las cuentas que pagan caen en silencio a Free). Renombrar conserva el slug; solo editar el slug lo cambia. En el archivo de facturación la llave es el slug y el nombre es texto libre. Filtra solo por slugs elegidos para ese fin, nunca por líneas visibles (escritas para vender, a veces contradicen el plan en que están). Haz que el mapeo falle hacia el nivel gratuito.
- Hasta que el producto pueda eliminar un espacio de trabajo, apaga las vías de eliminación propias del proveedor (un administrador que elimina la organización; un usuario que elimina su propia cuenta), fijado en cada instancia y releído. Cualquiera de las dos cortaría el acceso a los miembros mientras las filas siguen guardadas y las páginas públicas siguen arriba.
- Sin webhook hasta que se active el disparador de datos personales. Entonces consume los eventos user-deleted y organization-deleted: verifica la firma, maneja las repeticiones de forma idempotente, procesa solo los eventos que son tuyos, excluye la ruta de la regla de edge de miembros (un webhook rechazado es un evento perdido) y registra el endpoint con una captura de pantalla.

## Cómo saber que funcionó

- Una suscripción con tarjeta de prueba otorga la asignación de pago en el navegador y mediante un token de API.
- Los planes están en la pestaña que coincide con el modelo de espacio de trabajo.
- Las vías de eliminación propias del proveedor están apagadas hasta que el producto pueda eliminar un espacio de trabajo.
