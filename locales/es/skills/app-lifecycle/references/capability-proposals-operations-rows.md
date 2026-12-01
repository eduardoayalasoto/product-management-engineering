# Propuestas de capacidades, filas 1: monitoreo a tarjetas para compartir

Propósito: El primer grupo de filas de capacidades (monitor de disponibilidad, límites contra inundación, seguimiento de errores, analítica, páginas legales, tarjetas para compartir), cada una con qué es, cuándo proponerla, la parte del dueño y dónde está el cómo.

Úsalo cuando se haya disparado un disparador de la tabla de `references/capability-proposals.md` para una de estas filas y estés escribiendo la propuesta.

## Filas

### Monitor de disponibilidad y página de estado
Una sonda externa de la ruta de salud (configuración y alcance de la base de datos), con una página de estado que eligió el dueño (pública por defecto, enlazada desde el pie de página), más una verificación externa de cada otro runtime: la ruta de salud de un worker y una verificación de latido ausente (dead-man) en cada trabajo programado, porque ninguno reporta a través de la ruta de salud de la app.
- **Cuándo:** una vez que se cumple el criterio de terminado del go-live; no antes, porque desarrollo no tiene nada que vigilar.
- **Dueño:** elegir página de estado pública, solo para miembros o ninguna antes de crear nada, y a quién se alerta; crear el monitor donde el servicio no deja que lo haga un agente.
- **Cómo:** `/pm:measure-operate`; `references/choosing-defaults-sharing-and-operations.md`; `references/changes-backups-and-recovery.md` para lo básico de incidentes.

### Límites de inundación en el edge
Reglas por IP separadas, solo para métodos de escritura, en las superficies de miembros y públicas, respaldadas por presupuestos por actor dentro de la app.
- **Cuándo:** el primer deploy ya se hizo y existe una superficie pública de escritura.
- **Dueño:** nada más allá de conectar el host.
- **Cómo:** `references/choosing-defaults-sharing-and-operations.md`; `/pm:access-control` (abuso e inundaciones en el modelo de amenazas); las notas del host del producto.

### Seguimiento de errores
Captura y alertas de las fallas que encuentran los usuarios; nada se conecta hasta que este disparador se active.
- **Cuándo:** los primeros usuarios reales, o el primer error de servidor que nadie vio.
- **Dueño:** crear el proyecto, entregar las credenciales de despliegue, configurar los destinatarios de las alertas.
- **Cómo:** `references/environments-and-secrets.md` (variables); registra la conexión en las notas de integración del producto.

### Analítica de comportamiento, sin cookies
Grabaciones de sesión y mapas de calor en un documento de aterrizaje estático e independiente, con las cookies apagadas y ambos consentimientos de almacenamiento denegados; la etiqueta permanece apagada si no hay id de proyecto.
- **Cuándo:** existe una página de aterrizaje y la página de privacidad puede prometerlo.
- **Dueño:** crear el proyecto, apagar las cookies y dejar constancia de la configuración con una captura de pantalla, pedir al proveedor que enmascare los parámetros de URL que nombre el agente (o decidir con el asesor legal si se graban), y luego entregar el id de proyecto.
- **Cómo:** `/pm:analytics`; `references/choosing-defaults-sharing-and-operations.md`.

### Páginas legales y consentimiento al registrarse
Términos y privacidad verificados contra el código, con el consentimiento expreso del proveedor de identidad al registrarse. Cuando otro producto de la misma empresa ya tiene páginas legales, conserva su texto base (responsable, derechos, autoridad, ley aplicable, cuentas, uso aceptable, pago, responsabilidad), reescribe todo lo relativo al tratamiento a partir del código de este producto y agrega una prueba unitaria que ancle las páginas a él: falla cuando el código llega a un proveedor que la política no nombra o cuando se publica un área que la política llama no construida.
- **Cuándo:** antes de pedirle algo al primer desconocido, junto con la puerta de entrada; la URL del deploy no se comparte con nadie hasta entonces.
- **Dueño:** entregar responsable, contacto y datos reales de los proveedores; aprobar el texto; activar la configuración de consentimiento del proveedor.
- **Cómo:** `/pm:legal-privacy`; `references/stage-front-door.md`; `/pm:ui-design` (lo que una pantalla puede afirmar). Una promesa que todavía no tiene un trabajo detrás se registra en el backlog.

### Tarjetas para compartir e íconos
Imágenes para compartir e íconos basados en archivos, tarjetas neutras para URL imposibles de adivinar, verificadas desde las respuestas crudas, un ícono vectorial bien formado y un favicon raster versionado en el repositorio.
- **Cuándo:** cualquier página pública que se vaya a pegar en un chat; la puerta de entrada ya es una.
- **Dueño:** nada.
- **Cómo:** `references/choosing-defaults-sharing-and-operations.md`.

## Cómo saber que funcionó

- La propuesta de cada fila indica su disparador, la parte del dueño y dónde está el cómo.
- Una fila de monitoreo se propone solo después del go-live, y una fila de páginas legales antes de que llegue el primer desconocido.
- Ninguna fila se describe como construida hasta que las notas de integración digan que está conectada.
