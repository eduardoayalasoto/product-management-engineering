# Elegir valores por defecto, continuación: tarjetas para compartir, actualizaciones en vivo, límites de tasa, monitoreo, analítica

Propósito: Valores por defecto sobre lo que ven los desconocidos en un enlace pegado, cómo funcionan las actualizaciones en vivo y los límites de tasa, y cómo se vigila y se mide el producto en ejecución.

Úsalo cuando configures los metadatos para compartir, las actualizaciones en vivo, el límite de tasa, el monitoreo o la analítica, o cuando quieras desviarte de alguno. La primera mitad y las reglas para reabrir están en `references/choosing-defaults.md`; la puerta de entrada y las páginas legales están en `references/choosing-defaults-front-door.md`.

## Tarjetas para compartir: ninguna página declara sus propios metadatos sociales

El layout raíz lleva solo campos verdaderos globalmente (tipo, nombre del sitio, idioma, clase de tarjeta); cada página declara un título y una descripción y el framework arma la tarjeta a partir de ellos. La imagen de cada segmento es una imagen para compartir basada en archivo, cuyas fuentes vienen de archivos instalados leídos una vez, nunca de una descarga en el momento de la solicitud. Una guarda de código fuente rechaza las llaves de metadatos sociales en cualquier otro lugar bajo el directorio de la app, y la aserción lee el cuerpo crudo de la respuesta, nunca el DOM. Una página a la que se llega por un id imposible de adivinar recibe una tarjeta neutra y una directiva no-index. Se declara un enlace canónico por cada página indexada y nunca en el layout raíz, porque un canónico en la raíz lo heredan todas las páginas que no declaran ninguno y cada página no-index nombraría entonces una URL distinta como canónica.

Razón: los frameworks combinan los metadatos de forma superficial sobre el objeto resuelto, así que una llave a nivel de página puede descartar en silencio la imagen basada en archivo. Íconos que la acompañan: un ícono vectorial bien formado y un favicon raster versionado en el repositorio, generado a partir de él. Reabrir: nunca.

## Polling, no tiempo real

Haz polling cada cinco segundos mientras la pestaña está visible, en pausa durante la mutación del propio visitante, sobre una función de snapshot pública y un objeto de datos de lista permitida (un objeto tipado que enumera exactamente lo que puede devolver una lectura pública; nada de lo que un miembro escribió para miembros llega a una superficie pública).

Razón: las lecturas públicas acotadas ofrecen actualizaciones en vivo sin reabrir la frontera de base de datos del navegador (ningún navegador sostiene jamás una llave de base de datos). Reabrir: cuando la queja es el retraso de cinco segundos, no antes; entonces decide tiempo real como una pregunta aparte (`references/data-and-database-production.md`). Un producto sin ninguna superficie que deba cambiar mientras una persona mira no tiene ni lo uno ni lo otro.

## Dos reglas por IP en el edge, solo métodos de escritura, una por superficie

Una regla para la superficie de miembros y una para la superficie pública, llevadas por funciones de edge de paso (passthrough); presupuestos por actor en la base de datos detrás de ellas. Las rutas HTTP responden 429 con un encabezado retry-after; las server actions devuelven un retraso de reintento estructurado, tomado solo del presupuesto por actor, porque un rechazo en el edge nunca llega a la acción y llega al navegador como una llamada rechazada que un solo wrapper de cliente convierte en el error de la pantalla.

Razón: en algunos hosts las opciones de método y límite de tasa existen solo en la configuración en línea de una función de edge, y una superficie pública suele compartir una sola IP (cien teléfonos en el Wi-Fi de un recinto son una sola dirección). Reabrir: un producto sin superficie pública de escritura necesita una regla, no dos.

En un host sin reglas de edge, mueve el límite por IP a la primera capa que controles: un proxy al frente donde el host lo acepte (el sello de origen en `references/capability-proposals.md`) o, donde el propio proxy del host fija la dirección del cliente y nada llega a la app sin pasar por él, un presupuesto por IP en la app con esa dirección como llave. De lo contrario los presupuestos por actor quedan solos hasta que llegue un proxy, y la sección de producto lo dice. La regla del modelo de amenazas detrás de esto es la de `/pm:access-control`.

## El monitoreo es la ruta de salud más un monitor externo

La ruta de salud verifica la configuración y el alcance de la base de datos, devuelve un conteo y nunca una fila, y es la única ruta que un sello de origen debe eximir. Una capa de proxy no protege nada por ruta; cada página verifica por sí misma. El monitor sondea la ruta de salud, en el servicio que el dueño ya use o en uno nuevo. Una página de estado pública enlazada desde el pie de página es el valor por defecto, confirmada por el dueño antes de crearla, porque en algunos servicios crear el monitor lo publica y el agente no puede retirarlo. El seguimiento de errores se nombra y se deja sin conectar (`/pm:measure-operate`).

El monitor externo vigila cada runtime que corre el producto, no solo la app. Un worker, un segundo host o un trabajo programado no reportan nada a través de la ruta de salud de la app. Dale a cada uno una verificación propia desde fuera: una ruta de salud para lo que atiende solicitudes y, para el trabajo programado, una verificación de latido ausente (dead-man: un latido que envía el trabajo y un monitor que alarma cuando se detiene). Donde el inicio de sesión corre en los hosts del proveedor de identidad bajo tu dominio, agrega también una allí. Una verificación que el sistema se hace a sí mismo no es testigo cuando lo que está caído es el sistema.

Razón: una página de aterrizaje que responde 200 oculta una base de datos muerta, y una ruta de salud en verde oculta un worker detenido. Experiencia: una revisión de infraestructura colocó «nada fuera vigila producción» como su primer riesgo, con un único watchdog que solo leía sondas, nunca la app, el host de estado, el emisor de alertas ni a sí mismo. Cuándo: se propone una vez que se cumple el criterio de terminado del go-live, no antes, porque desarrollo no tiene nada que vigilar. Reabrir: el servicio, cuando el dueño use otro; amplía cuando llegue el seguimiento de errores.

## Analítica de comportamiento, sin cookies

Usa un documento de aterrizaje estático e independiente con entradas seguras de URL y referrer y salidas con carga completa (`/pm:analytics`). Ambas mitades: cookies apagadas en el proyecto de analítica y ambos consentimientos de almacenamiento denegados desde la página. Una prueba unitaria prohíbe la palabra «granted» en el componente y verifica que la denegación se encole antes de la etiqueta; una prueba de navegador lee el almacén de cookies y el web storage. La analítica queda totalmente apagada cuando el id de proyecto está vacío.

Razón: el producto se entrega solo con cookies esenciales; si además puede prescindir de un banner de consentimiento es decisión del dueño con su asesor legal. Reabrir: cualquier cookie no esencial trae el banner.

## Cómo saber que funcionó

- Una verificación de la respuesta cruda muestra la tarjeta de cada página pública con título, descripción e imagen, y en el código fuente no existen llaves sociales a nivel de página.
- Cada runtime, incluidos los workers y los trabajos programados, tiene una verificación externa, y el monitor se propuso solo después del go-live.
- La analítica no carga nada cuando su id de proyecto está vacío.
