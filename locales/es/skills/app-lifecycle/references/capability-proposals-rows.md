# Propuestas de capacidades, filas 2: correo a repositorio complementario

Propósito: El segundo grupo de filas de capacidades (correo transaccional, webhooks de eliminación, trabajo de retención, tokens de API, servidor MCP remoto, repositorio complementario), con qué es cada una, cuándo proponerla, la parte del dueño y dónde está el cómo.

Úsalo cuando se haya disparado un disparador de la tabla de `references/capability-proposals.md` para una de estas filas y estés escribiendo la propuesta.

## Correo transaccional
Entrega propiedad de la app con acuses duraderos y reintentos idempotentes.
- **Cuándo:** un flujo debe llegar a alguien fuera de la sesión.
- **Dueño:** crear la cuenta del servicio de correo, verificar el dominio remitente y su DNS, entregar las credenciales de envío.
- **Cómo:** `references/transactional-email.md`; `/pm:access-control` (modelo de amenazas); el documento de flujos y, una vez que exista la capacidad, el documento de correos (`/pm:records`).

## Webhooks de eliminación del proveedor de identidad y datos personales
Manejo verificado y a prueba de repeticiones de la eliminación de usuarios y organizaciones para los datos del espacio de trabajo.
- **Cuándo:** antes del primer cliente de pago, o de la primera solicitud de eliminación.
- **Dueño:** configurar el endpoint del webhook y los eventos, agregar su secreto de firma, confirmar las obligaciones de eliminación.
- **Cómo:** `references/identity-production.md`; `/pm:access-control` (webhooks: verifica firmas, maneja las repeticiones de forma idempotente, procesa solo los eventos que son tuyos).

## Trabajo de retención o purga
Un trabajo que hace cumplir la promesa de retención, idempotente (una llave única por ejecución o un acuse por unidad de trabajo), sin endpoint de cron público.
- **Cuándo:** la primera promesa sobre retención en una página legal.
- **Dueño:** elegir el periodo de retención; configurar la cuenta del programador y sus credenciales.
- **Cómo:** `/pm:access-control` (trabajo programado); `references/changes-backups-and-recovery.md` (datos que guarda el producto); el documento de cron una vez que exista el trabajo.

## Tokens de API
Tokens propiedad del espacio de trabajo, con scope, que se muestran una sola vez, con hashes con pepper y marcas de revocación (tombstones).
- **Cuándo:** la fase que da acceso a un agente externo.
- **Dueño:** sin cuenta de proveedor; el agente genera el pepper y el dueño lo agrega al entorno de despliegue.
- **Cómo:** `/pm:access-control` (tokens filtrados); `references/environments-and-secrets.md` (los valores generados se generan, nunca se dejan como marcadores de posición).

## Servidor MCP remoto con OAuth
Una ruta MCP a la que llegan agentes externos (conectores personalizados, inspectores) con el proveedor de identidad como servidor de autorización, actuando como un miembro con sesión iniciada y con los permisos de ese miembro, en lugar de un token pegado. Cada llamada está autenticada; una superficie que responde sin inicio de sesión es una decisión de producto con sus propios costos, no parte de esta fila. Sus herramientas llevan descripciones, títulos, anotaciones y esquemas de salida que los directorios califican, fijados por una prueba.
- **Cuándo:** un agente externo debería actuar como miembro y un token pegado es la fricción, o un directorio de conectores exige OAuth.
- **Dueño:** aplicar y volver a leer la configuración de la aplicación OAuth en cada instancia de identidad y, cuando se apruebe, ejecutar una concesión real de conector en un cliente contra producción; elegir superficies de distribución adicionales; para los directorios seleccionados, enviar desde las cuentas verificadas propias del dueño y entregar una cuenta de revisor con datos de muestra donde se exija inicio de sesión. Algunos directorios también piden verificación de identidad con el nombre exacto que usan las páginas legales.
- **Cómo:** `/pm:product-mcp`; `references/identity-production.md`.

## Repositorio público complementario
Un repositorio público para el gestor de incidencias del producto y, si el dueño elige esas superficies, su paquete MCP (un wrapper stdio de la API REST), entrada en el registro, manifiesto del paquete de escritorio o fichas en directorios. Su README dice qué existe, que las incidencias son públicas y que los pull requests están cerrados; una vez que existe el paquete, empieza por lo que hace el servidor porque los directorios leen el README. Sus propias instrucciones para agentes contienen el procedimiento de release del paquete. Enlázalo desde soporte y el pie de página, y actualiza las superficies publicadas después de los releases que cambian la API.
- **Cuándo:** la primera página pública que necesita un lugar donde reportar un error, o el paquete MCP.
- **Dueño:** dar el visto bueno para crearlo (es público desde el primer segundo); más adelante, la publicación con doble factor en el registro de paquetes y el inicio de sesión en el registro MCP.
- **Cómo:** `/pm:product-mcp`.

## Cómo saber que funcionó

- Cada propuesta nombra su disparador, la parte del dueño y el plan de pruebas antes del código.
- El manejo de eliminaciones, la retención y los tokens se proponen antes del primer cliente de pago o de la promesa que los necesita.
- Ninguna fila se llama construida hasta que las notas de integración digan que está conectada.
