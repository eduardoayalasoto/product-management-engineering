# Listado en plataforma de asistentes: configuración del servidor, la skill y el fijado

Propósito: cómo declarar el inicio de sesión en el paquete, escribir la skill que enruta las solicitudes y fijar el archivo a la carpeta.

Úsalo cuando: escribes la configuración del servidor del paquete o su skill, o una subida se leyó con la autenticación equivocada. Los campos del manifiesto están en `references/assistant-platform-package.md`.

## Configuración del servidor: declara el inicio de sesión antes de la primera subida

**Declara la autenticación del servidor antes de la primera subida, incluso cuando sea "none".** El portal lee la autenticación de la versión subida y no tiene editor para ella. Un producto cuyo servidor anónimo compartía dominio con uno protegido subió sin declaración; el portal siguió el documento de recurso protegido de la raíz del dominio, leyó el plugin como de inicio de sesión y pidió una cuenta de revisor, y completar el inicio de sesión bloqueó el borrador en inicio de sesión. Una versión nueva que declaraba "none" no lo desbloqueó; solo un plugin nuevo lo hizo.

| Tipo | Significa | Portal |
|---|---|---|
| none | Sin inicio de sesión | Compatible; nunca declares como none un servidor protegido |
| sign-in | Cada llamada inicia sesión | Compatible |
| mixed | Algunas herramientas anónimas, otras con inicio de sesión (no inicio de sesión más una clave fija) | Compatible |
| fixed key | Una credencial en un header | El esquema la acepta; el portal no tiene flujo ni campo de token, así que no puede conectar |

Para sign-in y mixed, elige cómo se registra el asistente: por documento de metadatos de cliente (nada más en el paquete), por registro dinámico (nada más), o un cliente provisto (un id de cliente en el paquete, el secreto escrito en el portal, nunca en el manifiesto). Las anulaciones opcionales aplican solo cuando el descubrimiento no aporta nada (direcciones absolutas, sin credenciales ni fragmentos). Los nombres de campo distinguen mayúsculas de minúsculas. **Los headers del servidor se quedan vacíos:** el envío público rechaza los que no están vacíos.

## La skill dentro del paquete

Un envío público necesita al menos una skill válida, sea cual sea el servidor al que se conecte. También enruta solicitudes a herramientas: el modelo lee primero los metadatos de la skill. En las evals de enrutamiento de un producto, cinco de ocho casos pasaron porque los prompts que no nombraban el producto se respondían como texto; nombrar el producto en cada caso positivo los llevó a ocho de ocho, y una skill cuya descripción dice cuándo usarla y cuyo cuerpo nombra cada herramienta y el orden de llamada corrigió el enrutamiento. **Escribe la skill para el usuario que nunca nombra el producto.**

- Cada skill es una carpeta directamente bajo skills, que no empiece con punto; frontmatter con name y description (máximo 1,024); nombres únicos; el nombre combinado de plugin y skill dentro de 64; un cuerpo no vacío. Los escaneos de seguridad de las skills pueden tardar hasta dos horas.

## Fijar el archivo a la carpeta

El portal lee solo el archivo. Constrúyelo desde el contenido de la carpeta con un script, y mantén en la suite del producto una prueba que falle cuando archivo y carpeta difieran en un archivo o un byte. Dos fijados más: los casos de revisión son iguales a los casos de las evals de enrutamiento, leídos de un solo archivo; y las herramientas que nombra la skill son iguales a la lista de herramientas del servidor, de modo que una herramienta renombrada o eliminada haga fallar una prueba, no una revisión.

## Cómo saber que funcionó

- La autenticación declarada se leyó de vuelta en el portal antes de conectar.
- La skill nombra exactamente las herramientas servidas, por prueba, y los casos positivos no nombran ningún producto que el usuario no nombraría.
- Una prueba del producto mantiene el archivo igual byte a byte a la carpeta.
