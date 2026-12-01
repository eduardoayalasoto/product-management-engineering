# Listado en plataforma de asistentes: el paquete

Propósito: qué va en el paquete que lee el portal de una plataforma de asistentes, campo por campo en su tipo, cómo declarar el inicio de sesión, la skill interna y cómo fijar el archivo a la carpeta. Las reglas de abajo son las que declaran esos portales y las que encontraron los envíos; las páginas vigentes de la propia plataforma prevalecen sobre ellas.

Úsalo cuando: construyes o cambias un paquete de plugin para el directorio de una plataforma de asistentes. El lado del servidor está en `references/assistant-platform-server-and-oauth.md`; las reglas de datos en `references/assistant-platform-data.md`; el portal en `references/assistant-platform-review.md`. `scripts/check_listing_package.py` verifica las reglas mecánicas (`references/scripts.md`). La configuración del servidor, la skill y el fijado están en `references/assistant-platform-server-config.md`.

## Dos formas de entrar

| | Conector personalizado | Plugin de directorio |
|---|---|---|
| Cómo lo obtiene un usuario | Agrega la dirección del servidor en el asistente (si la política del workspace lo permite) | Lo encuentra en el directorio por enlace o por nombre |
| Qué entregas | Un servidor MCP remoto | El servidor y un archivo: manifiesto, configuración del servidor, al menos una skill, assets, materiales de revisión |
| Inicio de sesión | Lo que ofrezca el descubrimiento del servidor | Declarado en el paquete: ninguno, inicio de sesión o mixto |
| Revisión | Ninguna | Escaneos automáticos, luego personas, luego rescans diarios mientras está listado |

Conéctalo primero como conector personalizado contra producción: ya cubre gran parte del camino, y el video de revisión se graba así. Antes de la aprobación el plugin solo corre como instalación local en la app de escritorio o en un agente de código, nunca en la web.

## Decide esto primero y regístralo en el registro de decisiones

| Decisión | Por defecto | Por qué antes de la primera subida |
|---|---|---|
| Quién inicia sesión | Inicio de sesión en el servidor que el producto ya tiene, si tiene cuentas | El portal lee la autenticación de cada subida, y una conexión existente puede bloquearla |
| Qué endpoint | Uno por plugin, en un host que conservarás | Solo se puede conectar un servidor por plugin y el origen nunca puede cambiar: un origen nuevo es un plugin nuevo |
| Qué herramientas | Las acciones cotidianas, menos cualquiera que reciba o devuelva un secreto | Reglas de datos restringidos, y la revisión lee la lista de herramientas del propio servidor |
| Quién publica | La entidad legal que nombran la política de privacidad y los términos, verificada en la plataforma | El directorio muestra la identidad verificada elegida al crear el borrador, diga lo que diga el archivo |
| Qué proyecto | Uno con residencia global de datos | Los proyectos con residencia regional pueden no poder enviar plugins con servidores |
| Dónde está disponible | En todas partes (omite la lista de permitidos) | Una lista de permitidos se aplica en la publicación |

## Estructura

```
<package>/
  plugin manifest        identidad, listado, revisión, publicación
  server configuration   el único servidor remoto y cómo inicia sesión
  skills/<name>/SKILL    al menos una skill
  assets/                ícono y logo
```

- **El archivo es el contenido de la carpeta, no la carpeta;** el manifiesto está en su raíz. Una coincidencia byte a byte con la carpeta es lo que una prueba puede sostener.
- **Un servidor conectado por plugin,** streamable HTTP, en la dirección segura de producción.
- **Mantén un solo formato de manifiesto.** Cuando un manifiesto raíz lleva ajustes específicos de la plataforma, la plataforma ignora los ajustes de un manifiesto alternativo más antiguo; no se combinan.
- **Lo que no se puede enviar:** referencias a apps o hooks de ciclo de vida. Agregar un servidor a un plugin existente que solo tiene skills no está soportado, así que un plugin que tendrá servidor lo tiene desde la primera subida.

## Campos del manifiesto (lectura más estricta donde las páginas discrepan)

| Campo | Regla |
|---|---|
| name | Letras minúsculas, dígitos y guiones simples, máximo 64; el id estable y el prefijo del nombre de cada skill. Un nombre distinto en una actualización es rechazado |
| description | Requerida; mantenla dentro de 1,024 caracteres |
| version | Versión semántica; increméntala en cada subida (un plugin nuevo puede etiquetarse 1.0.0 diga lo que diga el manifiesto) |
| author name | La entidad legal que publica; el directorio muestra la identidad verificada, y una discrepancia fue motivo de rechazo |
| display name | Máximo 30, una línea; sin "MCP", "server" ni "plugin" al final |
| short description | Máximo 30 (el subtítulo); long description máximo 4,000 sin precios, pruebas gratuitas, descuentos ni promociones |
| developer name | Máximo 80; reemplazado por la identidad verificada al crear el borrador |
| category | Una de la lista de la plataforma; omitida significa other |
| capabilities | Máximo 20 cadenas, como read y write |
| direcciones de website, support, privacy, terms | Las cuatro son requeridas para la revisión del servidor; seguras, sin credenciales, cada una con respuesta exitosa, cada una nombrando al mismo publicador |
| default prompts | Máximo 3, cada uno de máximo 128 caracteres, únicos, sin menciones; reemplazan las capturas de pantalla |
| brand color | Al menos 2:1 de contraste contra blanco (variante oscura contra la superficie oscura) |
| icon y logo | Archivos en el paquete; PNG, JPEG, WebP o SVG; máximo 5 MiB; íconos cuadrados y de al menos 48 px; rásters de máximo 4,096 px |
| screenshots | Solo cuando el escaneo reporta una plantilla de salida de interfaz; ancho exacto y alto acotado; de lo contrario ninguna |
| review test cases | **Exactamente 5 positivos** (descripción, prompt, herramientas disparadas como nombres separados por comas, comportamiento esperado; adjuntos opcionales) y **exactamente 3 negativos** (descripción, prompt: solicitudes donde el plugin no debe actuar, con el rechazo o alternativa segura esperada). Se rechazó un borrador cuyos casos vivían solo en documentos |
| demo recording address | Requerida para la revisión del servidor; abre sin cuenta; muestra los casos de uso principales y las herramientas en las plataformas compatibles |
| commerce | Declara si vende; solo bienes físicos, sin ventas adicionales freemium |
| release notes | Qué cambió esta versión; requeridas en el envío final |
| countries | Códigos en mayúsculas; omitido conserva la segmentación; lista vacía elimina las restricciones |

**Nunca en el archivo:** credenciales de prueba, instrucciones para el revisor (el archivo es rechazado con cualquiera de las dos), ni ningún secreto. Las credenciales del revisor van en los detalles de revisión del portal. Los casos importados y el enlace del video son de solo lectura en el portal y se reaplican en el envío, así que cambiar uno significa un archivo nuevo; omitir casos conserva los guardados, un objeto vacío los borra.

## Cómo saber que funcionó

- El verificador pasa sobre la carpeta y su archivo, y una prueba del producto los mantiene iguales byte a byte.
- La autenticación declarada se leyó de vuelta en el portal antes de conectar.
- Cinco casos positivos y tres negativos están en el manifiesto y son iguales al archivo de las evals de enrutamiento.
