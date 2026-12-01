# Etapas 3 y 4 en detalle: pantallas con datos de ejemplo y setup

Propósito: la etapa 3 convierte el diseño aprobado en una app en ejecución con datos de ejemplo; la etapa 4 configura la identidad, la base de datos y las keys de desarrollo.

Úsalo cuando construyas las pantallas con datos de ejemplo o configures desarrollo. Las etapas anteriores están en `references/stages-brief-to-design.md`.

## 3. Pantallas con datos de ejemplo

**Produce.** El diseño aprobado como una app en ejecución: primeras pantallas con contenido realista y estados vacíos, construidas a partir del kit, con datos de ejemplo detrás de las costuras que usará el sistema real. La pantalla principal del miembro está en su propia ruta (el inicio del miembro), nunca en `/`. Sin base de datos, sin inicio de sesión.

**Terminado cuando.** El recorrido de novato, la pasada de pantallas renderizadas, la crítica con capturas a 1440, 768 y 390 píxeles (tres rondas como máximo) y la auditoría con puntaje pasaron con los hallazgos de mayor severidad corregidos (`/pm:ui-design`); el dueño aprobó el aspecto y recorrió cada estado en ancho de teléfono y de escritorio; las pruebas del kit pasan; nada pide a nadie iniciar sesión.

- Las pantallas llaman a las funciones de datos y de acciones que el primer slice real hará reales, nunca a los fixtures directamente, para que el cambio solo modifique lo que hay detrás de la costura. No inventes almacenamiento mientras tanto; el plan que introduce la base de datos nombra la tabla de workspaces, las funciones de autorización y la primera migración.
- Las pantallas de la puerta de entrada llegan ahora: la landing en `/` (idéntica para todo visitante), los precios en exhibición donde el producto cobra (precios de ejemplo, marcados) y un marcador de posición tras cada enlace legal que diga que el texto llega antes del lanzamiento y no contenga ninguna oración de política. La etapa 8 las hace verdaderas (`/pm:legal-privacy`).
- Los datos de ejemplo llenan cada pantalla y pestaña; los estados vacíos se muestran a propósito junto a ellos.
- Pruebas del kit: pisos de contraste analizados desde los tokens para cada conjunto, ningún literal de color en la hoja de estilos, luego fijaciones de lo que contiene el kit (declaraciones de diálogo, variantes de botón, envoltura completa). Fija el esquema de color del harness con un comentario que diga por qué.
- Genera el andamiaje con las funciones experimentales de caché y prefetch del framework apagadas cuando tus reglas (política de nonce, lecturas dinámicas, tema leído en el servidor) las suponen apagadas; verifica la configuración y fíjala con una guarda sobre el código fuente.
- Compón cada pantalla a partir del kit; extiende una primitiva en lugar de inventar una. Un teléfono es un viewport del tamaño de un teléfono, no una ventana redimensionada.
- Completa las verificaciones de fase antes de la vista previa, envía la URL y las acciones para la revisión del aspecto, registra la vista previa pendiente e invita a hacer ajustes mientras las pantallas de ejemplo son más baratas de cambiar (una lista plana de lo que debería suceder). La retroalimentación se convierte en etapas de la fase en curso.

## 4. Setup

**Produce.** La aplicación del proveedor de identidad en una instancia de desarrollo (organizaciones activadas en la forma de organización, modo de prueba activado con el código de verificación propio del dueño y una primera cuenta de prueba); una base de datos de desarrollo propia (la de producción llega en el go-live; una rama de desarrollo de producción es decisión del dueño); la herramienta de línea de comandos que llega a desarrollo mediante su cadena de conexión; las keys en el archivo de entorno.

**Terminado cuando.** El archivo de entorno no tiene ningún marcador de posición; la herramienta y cualquier conexión de diagnóstico nombran el destino de desarrollo; la base de datos de desarrollo está vacía; la app arranca con keys de desarrollo; el modo de prueba, el código de verificación y la cuenta de prueba están listos para la suite con sesión iniciada de la etapa 5.

**Parte del dueño (clics en el dashboard).**
- Crea la aplicación de identidad en su instancia de desarrollo. Omite cualquier indicación de "add authentication" que genere una app propia en una subcarpeta.
- Activa el modo de prueba y cambia el código de verificación por defecto por uno propio: es la contraseña de todas las cuentas de prueba. Crea un usuario de prueba con una subdirección de prueba a la que el proveedor nunca envía correo; mantén el código fuera del chat y del repositorio.
- Forma de organización: activa las organizaciones y exige membresía. Costo: cada miembro nuevo se encuentra con la pantalla de elegir organización y su sesión queda pendiente (tratada como sin sesión) hasta que la termina; un navegador headless no puede, así que el harness crea la organización de cada cuenta de prueba. Forma individual: deja las organizaciones apagadas.
- Crea la base de datos de desarrollo y guarda su cadena de conexión fuera del chat en un archivo de operador sin commit; un token acotado de solo lectura puede servir para logs y advisors.
- Las keys van en el archivo de entorno y en ningún otro lugar; una key que tocó el chat se rota.

**Hacerlo bien.** Usa la herramienta de línea de comandos sin vincular para el setup y las migraciones, nombrando el destino cada vez. Verifica en lugar de suponer: la cadena nombra desarrollo y responde, nada está vinculado, la base de datos de desarrollo no tiene tablas, no quedan marcadores de posición. Consulta `references/environments-and-secrets.md`, `references/data-and-database-production.md`, `references/identity-production.md`.

## Cómo saber que funcionó

- Nada pide a nadie iniciar sesión antes de la etapa 4, y las pantallas llaman a funciones de datos en lugar de fixtures.
- El archivo de entorno no tiene ningún marcador de posición y cada comando nombra el destino de desarrollo.
- La base de datos de desarrollo está vacía y la app arranca con keys de desarrollo.
