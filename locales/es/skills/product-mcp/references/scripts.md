# Scripts

Propósito: documentar el único ayudante de Python 3.9+ con biblioteca estándar que verifica un paquete de listado de plugin antes de subirlo. No usa red, no edita nada y se ejecuta con `python -I scripts/check_listing_package.py --help`. Adaptado de un proyecto de licencia MIT; ver NOTICE.md.

Úsalo cuando: construyes un paquete para el directorio de una plataforma de asistentes (`references/assistant-platform-package.md`) y quieres que las reglas mecánicas se verifiquen antes de cada subida y en la propia suite de pruebas del producto.

## check_listing_package.py

```
python -I scripts/check_listing_package.py <package dir> [--zip <archive.zip>]
                                           [--manifest plugin.json] [--server-config mcp.json]
```

`<package dir>` es la carpeta cuyo contenido se convierte en el archivo: el manifiesto en su raíz, la configuración del servidor, `skills/<name>/SKILL.md` y los assets. Los errores salen con código 1.

Qué verifica:

- **Identidad y texto:** patrón y longitud del nombre, longitud de la descripción, versión semántica, nombre del autor, display name (longitud, una línea, sin "MCP", "server" ni "plugin"), límites de short y long description, una advertencia por palabras de precios o promoción.
- **Direcciones:** las cuatro direcciones del listado están presentes, son seguras y no llevan credenciales.
- **Materiales de revisión:** exactamente cinco casos positivos y tres negativos con sus campos requeridos, y una dirección segura de grabación de demo.
- **Prompts iniciales y color de marca:** como máximo tres, únicos, dentro del límite de longitud, sin menciones; el color de marca tiene al menos 2:1 de contraste contra blanco.
- **Imágenes:** el ícono y el logo existen dentro del paquete, están dentro del límite de tamaño, y para archivos PNG el ícono es cuadrado y de al menos 48 px sin ningún lado mayor a 4,096 px.
- **Configuración del servidor:** exactamente un servidor, streamable HTTP, una dirección segura, headers vacíos y un tipo de autenticación declarado explícitamente (none, sign-in, mixed). Una declaración fixed-key es un error porque el portal no puede conectarla.
- **Skills:** al menos una, con name y description en el frontmatter, nombres únicos, el nombre combinado de plugin y skill dentro de 64 caracteres, un cuerpo no vacío.
- **Nunca en el paquete:** claves llamadas credenciales de prueba, instrucciones para el revisor o un secreto de cliente en cualquiera de los dos archivos JSON.
- **Con `--zip`:** el archivo contiene exactamente los archivos de la carpeta, byte por byte, con el manifiesto en su raíz. Un archivo desactualizado o armado a mano falla aquí.

Qué no puede verificar: la identidad verificada, el token de dominio, el escaneo de herramientas de la plataforma, la cuenta del revisor, ni si una dirección realmente responde. Eso queda en la lista previa al envío de `references/assistant-platform-after-publication.md`.

Mantén la misma igualdad como una prueba en la suite del producto para que el archivo siga siendo fiel entre subidas.

## Cómo saber que funcionó

- `python -I scripts/check_listing_package.py --help` sale con 0 e imprime el uso.
- Sobre una carpeta de paquete y su archivo recién construido imprime "0 errors"; tras editar un archivo sin reconstruir el archivo sale con 1 y nombra el archivo que difiere.
- Quitar un caso de revisión positivo, o fijar un tipo de autenticación desconocido, hace que salga con 1 con esa razón.
