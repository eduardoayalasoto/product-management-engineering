# Listado en plataforma de asistentes: después de la publicación y la lista previa al envío

Propósito: lo que necesita cada tipo de cambio una vez publicado un plugin, y la lista que se debe despejar antes de cada envío.

Úsalo cuando: cambias el servidor, las herramientas o el listado de un plugin publicado, o estás por enviar. Los pasos del portal hasta la publicación están en `references/assistant-platform-review.md`.

## Después de la publicación

**Los metadatos de herramientas del servidor son ahora un contrato versionado,** escaneado a diario; una acción de rescan ejecuta uno justo después de un despliegue.

| Cambio | Haz | Los usuarios lo ven |
|---|---|---|
| Se elimina una herramienta | Despliega | Cuando un escaneo la ve desaparecida |
| Se agrega una herramienta | Despliega, rescanea | Tras pasar las verificaciones automáticas; no disponible hasta entonces |
| Descripción, esquema o anotaciones de una herramienta | Despliega, rescanea | Tras pasar; mientras tanto la definición anterior sigue vigente, herramienta por herramienta |
| Declaraciones de seguridad, metadatos de una herramienta, recursos de interfaz o política | Despliega | Tras pasar la revisión continua |
| Las instrucciones del servidor | Despliega | Tras pasar las verificaciones de las herramientas afectadas |
| Solo resultados o datos de negocio, contrato sin cambios | Despliega | De inmediato |
| Contenido de interfaz en la misma dirección de recurso | Despliega | De inmediato; el contenido en caché puede durar hasta una hora |
| Campos del listado, assets, skills, materiales de revisión, países | Un archivo nuevo con versión incrementada, mismo plugin, revisado y luego publicado (la versión actual sigue publicada) | Cuando se publica la versión aprobada |
| El origen del servidor | Un plugin nuevo | Cuando se publica |
| La ruta del servidor | Trátala como permanente; cambiarla es una conversación con soporte | |

- **Mantén el servidor compatible con las definiciones vigentes mientras una actualización está retenida:** un despliegue surte efecto de inmediato, antes de cualquier escaneo, mientras la plataforma sigue llamando con el esquema anterior. Cambia los esquemas de forma aditiva (un argumento opcional nuevo), agrega una herramienta en lugar de remodelar una, y revierte un despliegue que rompa el contrato vigente en lugar de esperar la revisión.
- **Apela un hallazgo de herramienta** en el portal: cubre los cambios de herramientas retenidos por ese escaneo, pausa las actualizaciones automáticas mientras está abierta (retírala para cambiar el servidor) y no cubre cambios de paquete, autenticación ni instrucciones compartidas. Corregir un hallazgo válido y rescanear suele ser más rápido.
- Un plugin enviado por primera vez mediante un formulario anterior: descarga el archivo de release de la versión publicada y construye la siguiente versión a partir de él.
- Cada release que cambia herramientas debe además la página de privacidad (si cambió un campo devuelto), las evals de enrutamiento y la página pública de documentación del producto.
- **El retiro es de un solo sentido:** despublicar sin reemplazo deja el plugin no disponible; borrar lo elimina en todas partes. La plataforma puede retirar plugins inactivos, inestables o que incumplan las reglas.

## Antes de enviar

- [ ] Las decisiones registradas en el registro de decisiones (inicio de sesión, endpoint, herramientas, publicador, proyecto, países).
- [ ] El verificador pasa sobre el paquete y su archivo, y una prueba fija el archivo a la carpeta.
- [ ] Cada herramienta llamada mediante un conector personalizado contra producción, con la fecha.
- [ ] Una llamada a herramienta que lleva el campo de metadatos tiene éxito (una prueba).
- [ ] Sin inicio de sesión: un listado externo tiene éxito y una llamada externa es rechazada. Con inicio de sesión: la conexión del portal tiene éxito con la cuenta de prueba.
- [ ] Ninguna entrada pide una clave, contraseña o código y ninguna respuesta lleva uno.
- [ ] Cada hoja de respuesta, incluidas las anidadas y las de error, está nombrada en la página de privacidad (una prueba, en ambos sentidos); ningún identificador interno o de diagnóstico que la siguiente llamada no necesite.
- [ ] Los hints coinciden con el comportamiento: los efectos irreversibles en herramientas propias, marcadas como destructivas; todo lo que ve el público, open-world.
- [ ] Pasan cinco y tres casos en las evals de enrutamiento y con la cuenta de prueba; el video abre sin cuenta.
- [ ] Las cuatro direcciones responden con éxito y nombran al mismo publicador; soporte llega a una persona; el token de dominio es texto plano.
- [ ] La identidad del desarrollador, la entidad de las páginas legales y el autor del manifiesto son una sola entidad; el proyecto tiene residencia global.
- [ ] El campo Authentication dice lo que declara el paquete, verificado antes de Connect; el escaneo está al día sin hallazgos requeridos.
- [ ] Con inicio de sesión: la cuenta del revisor inicia sesión desde un navegador nuevo en otra red sin código por correo, su plan permite que todos los casos tengan éxito, sus datos están sembrados.
- [ ] Producción: la superficie habilitada, cualquier modo de prueba apagado; las notas del release dicen qué cambió.

## Cómo saber que funcionó

- Tras la publicación, cada cambio de esquema fue aditivo y las definiciones retenidas siguieron funcionando.
- Cada elemento de la lista previa al envío está marcado con evidencia o registrado como exento.
- Los campos de listado cambiados salieron en un archivo nuevo con versión incrementada.
