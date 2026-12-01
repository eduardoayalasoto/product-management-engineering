# Monitoreo de disponibilidad

Saber que el producto está caído antes que sus usuarios: qué revisar, desde dónde, cómo se enrutan las alertas y cómo se comunica el estado. Úsalo cuando publiques una app, agregues una ruta de salud o una tarea programada, configures monitoreo, o alguien pregunte "¿está caído?".

Vigila producción desde fuera y avisa a alguien que pueda actuar. Conserva el servicio de monitoreo que el dueño ya usa; estas reglas se cumplen en cualquier servicio con varias ubicaciones de revisión, aserciones de contenido, heartbeats y una API. Propón el monitoreo una vez terminada la salida a producción (`/pm:app-lifecycle`), en un cambio propio, y enlaza la página de estado desde el pie de página. Después agrega monitoreo para cada nueva tarea programada y cada runtime.

## Lo que se cumple, en cualquier servicio

1. **Una sola ubicación es una máquina de falsas alarmas.** Un parpadeo entre un verificador y el host parece una caída. Confirma una falla desde una segunda ubicación antes de despertar a alguien.
2. **"Arriba" no es "funcionando".** Una página puede responder con éxito mientras fallan los webhooks de pago, una base de datos está en pausa, un certificado o dominio está por vencer, o el proveedor de inicio de sesión está caído. Revisa el contenido, no el código de estatus: una ruta de salud que demuestre que la base de datos respondió, con una aserción sobre ese campo. Vigila el vencimiento de certificados y dominios y cada dependencia sin la cual el producto no puede funcionar.
3. **Las tareas programadas fallan en silencio.** Cada tarea hace ping a un heartbeat al tener éxito; el monitor alerta cuando el ping no llega dentro de su periodo de gracia. Para tareas programadas en la base de datos, haz ping al tener éxito o afirma, en la ruta de salud, la antigüedad de la última ejecución exitosa (`/pm:app-lifecycle`).
4. **Un monitor que corre sobre lo que monitorea no puede dar fe de ello.** Si producto y monitor comparten host, base de datos o región, la caída que importa derriba a ambos. Corre las revisiones y la página de estado fuera de la infraestructura del producto.
5. **Sin ruta de alerta, la falla es lo normal.** La configuración está terminada solo cuando una falla controlada y su aviso de recuperación llegaron a la persona que debe actuar.
6. **Las URL de heartbeat, los tokens y las URL de webhook son secretos.** Cualquiera que tenga una URL de heartbeat puede reportar viva una tarea muerta. Nunca pongas una en un chat, un commit, un log ni un comando. Cuando una herramienta devuelve una, va directo al almacén de secretos y de ahí en adelante se usa mediante su variable (`$JOB_HEARTBEAT_URL`). Emitir una nueva no siempre retira la anterior: verifica, y rota cuando haya exposición.
7. **Una disponibilidad con huecos no es 100%.** Los minutos sin revisión son desconocidos, no arriba, y un monitor en pausa no mide nada. Reporta el tiempo cubierto junto a cada porcentaje.

## Configurarlo

1. **Haz el inventario de dependencias.** Dirección pública y ruta de salud, base de datos, proveedor de identidad (incluido su host de inicio de sesión: el inicio de sesión puede fallar mientras cada página responde con éxito), webhooks de pago, cada tarea programada, cada otro runtime. Cada uno recibe una revisión o un heartbeat.
2. **Decide qué muestra la página de estado antes de crear nada.** Pública, solo para miembros o ninguna, y qué componentes. Una página pública publica algo, así que es decisión del dueño. Algunos servicios crean el monitor y su página pública en una sola llamada: dile al dueño qué mostraría. Las tareas programadas y los servicios internos normalmente se quedan fuera de una página pública.
3. **Concilia antes de crear.** Lista los monitores existentes y compara los destinos. Un monitor sobre el mismo destino que afirma menos (solo código de estatus, donde se requiere un campo de la base de datos) no es la revisión: crea el completo y haz que se elimine el más débil. Lee de vuelta una creación cuya respuesta se perdió antes de reintentar, y reutiliza su llave de idempotencia donde el servicio la acepte.
4. **Crea las revisiones de contenido, vencimiento, tareas, dependencias y runtimes externos**, guardando cada URL de heartbeat como secreto en el momento en que se devuelve. Si la llamada de creación del servicio publicaría una página que el dueño rechazó, el dueño crea esa parte en el panel; rechazar una página nunca significa quedarse sin monitor.
5. **Define la ruta de alertas con el dueño**: quién recibe las alertas, por qué canal. Los canales suelen ser un paso del panel que solo una persona puede dar; dilo y espera.
6. **Compruébalo.** Provoca una falla a propósito y observa llegar la alerta, luego termínala y observa llegar la recuperación. Una revisión que falla desde todas las ubicaciones (un 200 esperado en una ruta que responde 404) también ejerce la confirmación desde una segunda ubicación. Un heartbeat al que nunca se le ha hecho ping puede no alertar jamás, porque los plazos pueden empezar en el primer ping: haz un ping una vez mediante el secreto guardado tal como lo hará la tarea, y luego omite una ejecución. Limpia lo que creó la prueba. Mientras tanto, reporta la configuración como "aún no comprobada".
7. **Registra cada monitor y su comprobación** en el registro del ambiente: destino, adónde van las alertas, qué se comprobó y en qué fecha.

## Reportar el estado

Reporta qué se revisó, desde dónde y durante cuánto tiempo. "Caído" y "desconocido" son distintos, igual que "arriba" y "aún no revisado". Una página de estado que no ha corrido su primera revisión no es "todos los sistemas operativos".

Cuando hay un incidente abierto: indica qué ven los usuarios, desde cuándo (en la zona horaria del verificador), qué se está haciendo y cuándo llega la siguiente actualización. Cierra con el tiempo de recuperación y la causa cuando se conozca, y haz una revisión sin culpas (`/pm:measure-operate`).

## Límites que debes nombrar al dueño

Los agentes a menudo no pueden administrar canales de alerta, eliminar monitores, invitar a compañeros, cambiar la facturación ni publicar actualizaciones de incidentes. Las direcciones de los verificadores pueden no estar publicadas, por lo que un sitio que solo admite direcciones en lista de permitidas no puede revisarse. Di cuáles de estos aplican al servicio en uso.

## Cómo saber que funcionó

- Una falla controlada, confirmada desde una segunda ubicación, llegó a la persona que debe actuar, y también su recuperación.
- Cada tarea programada tiene un heartbeat o una aserción en la ruta de salud sobre la antigüedad de su última ejecución exitosa.
- Las cifras de disponibilidad indican su cobertura.
