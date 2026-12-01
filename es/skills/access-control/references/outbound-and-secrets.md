# Secretos, llamadas salientes y credenciales de clientes

Propósito: las reglas para tus propios secretos, para consultar direcciones que escriben los clientes y para almacenar las credenciales de los clientes.
Úsalo cuando: agregas un secreto, un destino de webhook o una dirección dada por el cliente, o almacenas la llave de un cliente.

## Secretos

- Nunca en el repositorio, una dirección, un log ni un bundle del cliente; módulos solo de servidor; solo las variables marcadas como públicas llegan al navegador, y el esquema de configuración rechaza en tiempo de compilación un valor con forma de secreto en una variable pública.
- Un valor que generas (secreto de cookie, llave de token) se genera al agregarlo, no se deja como un marcador vacío.
- **Llave filtrada:** rótala de inmediato, con el valor nuevo junto al viejo, cada titular actualizado y vuelto a desplegar, y luego revoca el viejo; si se está usando en tu contra, revoca primero y acepta que los titulares fallarán. La rotación planeada se hace por el camino seguro. Todo runtime que tenga una copia es un titular.

## Llamadas a direcciones dadas por el cliente

Un producto que consulta una dirección que escribió un cliente hace la solicitud desde dentro de tu red. Trátala como hostil:

- Solo esquema seguro, en los puertos necesarios.
- Resuelve el nombre y rechaza toda dirección no pública: loopback, rangos privados, link-local (incluida la dirección de metadatos de la nube), espacio de direcciones compartido, la dirección no especificada y la forma mapeada de cada una.
- Conéctate a la dirección que revisaste (una sola resolución, para derrotar el rebinding); el certificado se sigue verificando contra el nombre de host.
- No sigas ninguna redirección automáticamente; revisa cada salto, con un límite pequeño de saltos.
- Limita el tiempo y el tamaño de la respuesta; no envíes nada tuyo; reporta las fallas en términos del cliente, no como errores de red crudos.
- Prueba: un nombre que resuelve a loopback, una redirección a la dirección de metadatos y un nombre que responde público primero y privado después.

## Secretos del cliente en reposo

Una credencial que el producto guarda para actuar en nombre de un cliente se cifra antes de llegar a la base de datos, con un cifrado autenticado y un nonce nuevo, bajo una llave guardada fuera de la base de datos cuya versión se almacena junto al texto cifrado; atada a su fila (workspace e id del secreto como datos asociados); descifrada solo donde se usa; nunca mostrada de vuelta (solo los últimos cuatro caracteres y la fecha); eliminada junto con el workspace; vuelta a cifrar antes de retirar una llave vieja. Un runtime que solo acepta el secreto no necesita poder leerlo.

## Cómo saber que funcionó

- Ningún secreto aparece en el repositorio, una dirección, un log ni un bundle del cliente.
- Las pruebas de rechazo (loopback, redirección a metadatos, rebinding) pasan.
- Una credencial de cliente almacenada nunca se muestra de vuelta después de guardarla.
