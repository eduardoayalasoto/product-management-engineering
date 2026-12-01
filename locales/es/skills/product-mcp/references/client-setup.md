# Clientes: cómo se conecta cada uno y qué verificar

Propósito: por tipo de cliente, cómo se conecta, qué verificar y cómo escribir instrucciones de configuración que no prometan de más.

Úsalo cuando: registras un cliente verificado, escribes instrucciones de configuración o depuras un cliente que no puede conectarse. Los listados y el empaquetado están en `references/directories-and-registries.md` y `references/companion-package.md`.

**Un cliente funciona solo cuando hay un camino feliz con él registrado:** la fecha, el cliente y su versión cuando la muestra, quién lo ejecutó, contra qué ambiente y qué herramientas se llamaron. Escríbelo en el registro de distribución. Las pruebas de ruta, el escaneo de un directorio y el registro de otro producto no son ese registro: un producto construido con todo esto en mano igual lista cada cliente como no probado para sí mismo hasta tener el suyo.

## Tipos de cliente

| Tipo de cliente | Cómo se conecta | Qué verificar |
|---|---|---|
| Asistente alojado, conector personalizado | Agrega la dirección del endpoint; el inicio de sesión del proveedor, el consentimiento y el selector de organización | Inicia sesión, elige la organización, llama una lectura y una escritura; anota si se registró por documento de metadatos o por registro dinámico |
| Asistente alojado, plugin de directorio | El paquete del plugin; sin inicio de sesión para una superficie anónima | Antes de la aprobación, cada herramienta contra producción mediante un conector personalizado creado como plugin; el plugin listado una vez aprobado (`references/assistant-platform-package.md`) |
| Agente de código de línea de comandos | Agrega el endpoint con el transporte HTTP y luego inicia sesión desde su menú de servidores; o con un header bearer cuyo valor es una referencia a una variable, entre comillas simples para que la configuración guarde el nombre de la variable, con la variable definida en el ambiente donde arranca el agente (sin definir, sale el texto literal y la conexión falla) | Ambas formas de entrada |
| Asistente de escritorio | Un bundle de escritorio del paquete, que pide el token y lo guarda como secreto; o un puente remoto de terceros en la configuración local con el header bearer | Ambas formas de entrada |
| Editores con enlaces de un clic | Un enlace construido con el nombre del servidor y el endpoint en el formato de enlace propio del editor (revísalo cada vez; una configuración en base64 o codificada como URL) | El enlace instala y una llamada funciona |
| Inspector de protocolo | Su CLI, que se registra por registro dinámico | Una corrida completa; una autorización con navegador automatizado puede reemplazarlo para el inicio de sesión |
| Otros clientes configurados con JSON | El paquete stdio con el token en su bloque de entorno | Una llamada a través del paquete |

## Notas

- **Dónde vive el servidor de autorización.** Una autorización en producción con la instancia de producción del proveedor en el subdominio propio del producto funcionó con un asistente alojado. Un riesgo reportado es que algunos clientes se comportan mal cuando el servidor de autorización está en un dominio distinto (un dominio de desarrollo compartido es ese caso); registra qué modo de registro usó cada cliente, y marca el caso de dominio compartido como no probado hasta que lo esté.
- **Antes de la aprobación un plugin corre solo desde una instalación local** en una app de escritorio o un agente de código; un ZIP subido como plugin personal ofreció en la web solo "abrir en la app de escritorio". Por eso, en la web, prueba y registra el video de revisión mediante un conector personalizado apuntado a producción.
- **Agente de línea de comandos con un token:** la configuración guarda solo el nombre de la variable; un valor escrito se guarda en el archivo de configuración, así que indica a los usuarios que mantengan ese archivo fuera de la configuración compartida del proyecto y del control de versiones.
- **Un puente que hace de proxy de un servidor remoto es un tercero y recibe el token;** dilo donde lo documentes (la entrada ejecuta el puente con el header bearer, el token en el entorno de la entrada, y luego un reinicio).
- **El bundle de escritorio** es el del paquete, construido y liberado como en `references/companion-package.md`; lleva las herramientas del paquete y necesita un token.
- **Los asistentes alojados llaman desde los servidores del proveedor,** así que muchos usuarios comparten pocas direcciones: dimensiona los límites por dirección para eso (`references/server.md`).
- **Las herramientas de inspección necesitan un runtime actual y un puerto de callback libre.** Para una corrida contra un túnel de desarrollo, inicia la app con su dirección fijada al origen seguro del túnel: la audiencia del token es esa dirección exacta, y un túnel que cambia de origen invalida todo token ya emitido.
- **Un agente de código que lee los mismos metadatos de herramientas que lee un asistente alojado es una verificación barata de enrutamiento** antes de la revisión. Es evidencia sobre las descripciones, nunca sobre el asistente alojado.
- **Los directorios también son clientes:** el escáner de un directorio puntuado sobre el inicio de sesión, la verificación de conector de un catálogo con un token de prueba, la sonda sin autenticar de una lista, el escaneo del portal de una plataforma. Su tráfico aparece en el log por llamada.
- **Los clientes son dueños del refresco y la desconexión.** El servidor no guarda ningún token de acceso ni de refresco; una autorización revocada puede funcionar hasta que el token expire (un día por defecto), mientras que un miembro eliminado o degradado es rechazado en la siguiente llamada.

## Escribir instrucciones de configuración

- Una sección por cliente, a partir de la documentación vigente de ese cliente, fechada; comandos copiados de una corrida, no de memoria.
- Primero el inicio de sesión, segundo un token, tercero el paquete local.
- Di qué guarda cada forma y dónde, y que un token es una contraseña.
- Un cliente sin camino feliz registrado se describe como no probado, nunca como compatible.

## Cómo saber que funcionó

- Cada fila de cliente del registro de distribución tiene una fecha, una versión de cliente cuando se muestra, un ambiente y las herramientas llamadas.
- Existen instrucciones de configuración por cliente, fechadas, y ningún cliente no probado se describe como compatible.
- Una configuración de línea de comandos en la documentación guarda una referencia a una variable, nunca un valor.
