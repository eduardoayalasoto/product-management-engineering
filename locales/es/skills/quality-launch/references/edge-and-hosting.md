# Qué le pasa a una solicitud alrededor de la app

Propósito: la mecánica del host detrás de las reglas de versión sobre límites, direcciones de clientes, trabajo diferido y redirecciones. Las preguntas son las mismas en cualquier host: qué responde antes de la app, qué puede y qué no puede limitar el borde, qué encabezado lleva la dirección del cliente y si el trabajo diferido sobrevive a la respuesta. Las respuestas son de tu host y tienen fecha: lee su documentación vigente antes de confiar en un número, y corrige la línea cuando cambie.

Úsalo cuando: escribes o cambias una regla de borde, lees la dirección de un cliente, difieres trabajo más allá de una respuesta, escribes una redirección, o un deploy se comporta distinto sin ningún cambio que lo explique.

## El sitio y su configuración

- **Conecta el host solo a la línea de versión.** Los valores por rama suelen ser contextos de deploy disponibles en todos los planes; limitar una variable al alcance de compilación, runtime o función suele ser una característica de un plan superior. La forma más sencilla son dos sitios, cada uno compilando solo su línea, con los deploys de vista previa apagados; configura los filtros de compilación justo después de crear un sitio mediante una API y léelos de vuelta, ya que un sitio creado puede ignorarlos.
- **La configuración de compilación vive en un archivo del repositorio, no en el panel**, de modo que un sitio nuevo no pueda levantarse sin configurar (comando, carpeta de salida, versión mayor del runtime).
- **El adaptador que convierte la compilación en funciones es una entrada de cada versión.** Fijarlo o no es una decisión registrada: sin fijar, una recompilación puede volver a derivar la cadena del borde y un control que no tocaste puede cambiar sin ningún diff que lo muestre.
- **Puede que el host no lea tu archivo de entorno local.** Cada variable del registro de variables debe establecerse en el propio entorno del sitio; los valores compilados dentro del paquete del navegador se necesitan en el momento de compilación.

## Cómo trata el borde una solicitud

Con solo DNS delante del host, todo lo anterior a la app ocurre en el borde del host, en capas, y una capa que responde termina la cadena: reglas de firewall por dirección o ubicación, luego un firewall de aplicaciones web administrado (a menudo solo en el plan superior), luego limitación de tasa, luego protección por contraseña, código de borde antes y después de la caché, la caché, funciones sin servidor (donde corre la app), redirecciones, archivos estáticos, no encontrado.

En los planes con los que empieza un producto nuevo normalmente no hay firewall de aplicaciones web ni nada de qué colgar un sello de origen (un proxy que agrega un encabezado secreto que la app exige). Lo que hay es limitación de tasa, suficiente para inundaciones, y un puñado de reglas de firewall, suficiente para bloquear una dirección abusiva a mano; registra cualquier conjunto de reglas en el registro de integraciones con una captura de pantalla.

### Limitación de tasa

- Una regla se declara en línea en el código de borde o en el archivo de configuración del sitio; opciones como método, ruta excluida y comportamiento ante errores pueden existir solo en la forma en línea. Una regla que debe coincidir con escrituras y dejar pasar las lecturas es, por tanto, una función de borde que no hace nada (un passthrough) con una regla adjunta. Un passthrough que falla debe dejar pasar la solicitud.
- **La plataforma aplica el límite antes de que corra tu código.** Una solicitud rechazada recibe un 429 y nunca llega a la app, posiblemente sin indicación de reintento.
- **La aplicación del límite tiene un retraso de segundos,** así que un smoke test ve el primer rechazo un poco después del número.
- **Las reglas se validan después de la compilación y una inválida se registra, no hace fallar:** lee el registro del deploy después de tocarlas.
- El número de reglas por sitio depende del plan; conoce el plan antes de agregar otra.
- **Los límites de escritura son límites de escritura** en una app donde cada escritura es una acción de formulario enviada como solicitud con método de escritura a la página actual. Da reglas separadas a una superficie de miembros y a una pública, porque una superficie pública suele ser una dirección compartida (una oficina, un salón de clases, un recinto). Declara los números en el registro de integraciones y fíjalos en una prueba unitaria que importe ambas configuraciones. Excluye las rutas de webhook de la regla de miembros: un proveedor reintenta en ráfagas y un webhook rechazado es un evento perdido.

### Una acción rechazada por el borde nunca devuelve su forma de error

La acción nunca se ejecutó, así que la llamada con await del navegador se rechaza con un mensaje de transporte genérico. Enruta cada acción con await por un solo helper del cliente que convierta un rechazo en la forma de error que las pantallas ya muestran, con un mensaje genérico y honesto (el navegador no puede leer el estado), agrega un límite de errores para lo que aún lance excepciones, y prueba ambos caminos con pruebas unitarias. El retraso estructurado de reintento viene solo del presupuesto por actor dentro de la acción; el borde no envía ninguno.

### Lo que el borde no puede hacer

- **La equidad por actor** es un presupuesto respaldado por el almacén de datos dentro de la acción, con los presupuestos en el documento de arquitectura.
- **Los retos anti-bots** solo donde se vea abuso.
- **Un firewall de aplicaciones web y un sello de origen** esperan a un plan o host que los tenga. Introducir un proxy delante de un host que no lo soporta es una decisión de hospedaje, no una configuración; hasta entonces los encabezados de dirección reenviada los aporta quien llama y nunca son de confianza.

## Dirección del cliente y trabajo diferido

- **Para un límite por dirección del lado de la app, lee solo el encabezado de dirección que fija el propio host.** Valídalo como dirección, normaliza las formas mapeadas, recurre a loopback solo cuando la dirección de la app es local, rechaza una solicitud desplegada sin una dirección utilizable en lugar de darle un cubo compartido, y guarda un hash diario con llave, nunca la dirección.
- **El trabajo diferido más allá de la respuesta depende de que el runtime mantenga vivo el proceso.** Trátalo como no verificado hasta verlo funcionar en un deploy: si se pierde, la respuesta no se ve afectada y solo faltan las escrituras diferidas, así que el smoke test posterior al deploy busca la fila que escribió su propia llamada. Las llamadas diferidas lanzan una excepción fuera del alcance de una solicitud (una prueba unitaria que llama directamente a un manejador); captúrala y cuenta el trabajo como no programado.

## Verificar y redirecciones

- **Nada corre en local: un servidor de desarrollo no tiene borde.** La prueba es el registro del deploy más el smoke test, que activa la regla de miembros con solicitudes sin escritura (una solicitud sin sesión que redirige, o una a un identificador que no existe), verifica que la ruta de salud siga respondiendo mientras tu dirección está rechazada, verifica que la otra superficie siga abierta, y se ejecuta al final porque rechaza tu propia dirección durante un minuto.
- **Vuelve a ejecutarlo después de cada deploy,** no solo el que agregó las reglas: se ha visto que una configuración idéntica aplica, deja de aplicar y vuelve a aplicar, lo más probable por un adaptador sin fijar.
- **Un destino de redirección sin consulta propia puede heredar la consulta original** y entrar en bucle. Da a cada redirección que descarta un parámetro una consulta propia no vacía, y fíjalo en una prueba unitaria, ya que la compuerta local no tiene borde que lo reproduzca.

## Cómo saber que funcionó

- El registro del deploy lista cada regla de limitación de tasa como válida, y el smoke test activó la regla de miembros sin una escritura.
- Una prueba unitaria fija los números de ambos conjuntos de reglas y las consultas de las redirecciones.
- Ningún código lee un encabezado de dirección reenviada distinto del que fija el host.
