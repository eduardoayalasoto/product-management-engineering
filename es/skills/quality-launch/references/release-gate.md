# Compuerta de versión

Propósito: definir cómo se entrega un cambio. El dueño dice go; el equipo aporta la evidencia. Este archivo contiene los principios y el orden de las compuertas; las precondiciones detalladas, el mensaje de go/no-go, el orden de promoción y el rollback están en `references/release-readiness.md`; los detalles del paso a producción, en `references/launch-checklist.md`.

Úsalo cuando: alguien diga "súbelo", "entrégalo", "libéralo", o dé una etapa o fase por terminada. Aplica a código, productos de datos, configuraciones y entregables empaquetados por igual; conserva el principio de cada regla y cambia el mecanismo según tu stack.

## Primero, las reglas propias del producto

Usa las líneas de trabajo, compuertas, backlog y archivos de registro que el proyecto ya nombra; estas reglas son valores por defecto donde él calla.

## Dos líneas, nombradas una sola vez

Nombra la línea de trabajo (donde aterriza el trabajo de las etapas) y la línea de versión (lo que sirve producción) en el documento de versión, en la primera publicación, y en ningún otro lado. Mueve la línea de versión solo por avance rápido (fast-forward), después de la compuerta local, la revisión independiente y el go del dueño. Mientras no exista una línea de versión, publicar en la línea de trabajo cuenta como un deploy.

## Los registros del producto

| Registro | Contiene |
|---|---|
| Plan | Fases de etapas, cada una con su terminado-cuando, estado de la vista previa y el único estado vigente |
| Backlog | Trabajo aplazado con su motivo y el disparador que lo reabre |
| Mapa de cobertura | Qué se verificó, en qué corrida (`references/derive-tests.md`) |
| Registro de integraciones | La configuración de cada proveedor, con capturas de pantalla |
| Registro de entornos | Qué despliegue usa qué almacén de datos, instancia de identidad y llaves, con una bitácora de eventos con fecha |
| Historial de versiones | Una sección con fecha por versión, nunca reescrita |

## Cierre de etapa y de fase

- **Una etapa** cierra con las verificaciones del coordinador: ejecutar las pruebas tocadas y nuevas, confirmar las pruebas extremo a extremo de los recorridos modificados, leer el diff, mirar las pantallas modificadas en ancho de teléfono y de escritorio y en cada tema. El constructor nunca sustituye esa mirada. Una etapa no debe una compuerta completa ni una revisión nueva. Márcala como terminada cuando su terminado-cuando se cumple con tu propia evidencia, o escribe qué la mantiene abierta.
- **Una fase** cierra en orden: (1) la compuerta completa aplicable; (2) explorar los recorridos y pantallas agregados o modificados, con una verificación renderizada, y para un recorrido nuevo o modificado de forma sustancial, un recorrido guiado por alguien nuevo y su crítica; corregir primero los defectos visuales; (3) verificación de documentos en modo de solo verificación, reportando desacuerdos sin reescribir (`references/document-app.md`); (4) revisión independiente de toda la fase, rondas nuevas hasta que se cumpla el estándar, los Bajos listados para el dueño, compuerta completa repetida si hubo una corrección después de la última corrida (`references/independent-review.md`); (5) publicar el estado aprobado para cerrar la serie (antes de alojar, mantenlo local); (6) ofrecer al dueño una vista previa y registrar si cada fase visible se probó.

## Qué debe cada momento

| Momento | Debe |
|---|---|
| Publicar en una rama o destino que despliega | La compuerta completa aplicable y una revisión independiente limpia que cubra todo lo que la publicación agrega; la publicación cierra esa ronda. "Solo súbelo" es un go para el push que nombra, así que repite en voz alta cualquier pendiente abierto |
| Una promoción a producción | Cada precondición, luego go/no-go, promover, verificar (`references/release-readiness.md`). Salir a producción es la primera promoción |

## Qué cuenta como evidencia

- Lee el código de salida del log, nunca la notificación. La compuerta es el código de salida, no los conteos impresos.
- Un reporte heredado es una afirmación. Ejecuta tú mismo la compuerta; toma el sujeto de la versión del historial de versiones.
- El mapa de cobertura lo escribe quien ejecutó la compuerta y nadie más.
- El trabajo delegado es trabajo sin revisar: lee lo que regresa. Las decisiones de producto, la aceptación de hallazgos, la finalización de etapas y los cambios operativos (deploys, cambios de datos aplicados, ajustes de proveedores, secretos) se quedan con la persona responsable.
- Lo que se dejó fuera se declara: las precondiciones que el dueño dispensa se registran como dispensadas, nunca como marcadas.
- Una salvedad es una afirmación sobre el mundo; antes de decir que algo no ha ocurrido, mira donde viviría la evidencia.

## La revisión independiente es obligatoria en cada versión

Antes de cada publicación que despliega y otra vez antes de la promoción a producción, por pequeño que sea el cambio y por verde que esté la compuerta. Cubre todo el rango no liberado en la ronda uno, después solo los cambios desde la última ronda, y repite hasta que no quede ningún hallazgo INTRODUCED por encima de Bajo y no haya ningún Alto o Crítico de cualquier antigüedad abierto. Los hallazgos preexistentes van al backlog con motivo y disparador; los Altos y Críticos se corrigen ahora. Si ningún revisor calificado puede ejecutarse, detén la versión (`references/independent-review.md`).

## Auditorías estáticas: se proponen, nunca se ejecutan sin que las pidan

Propón auditorías de seguridad y rendimiento sobre los cambios de la versión en cada versión y espera la solicitud; una pasada del producto completo solo para la primera versión, después de un refactor grande o si la piden. Corrige o manda al backlog los hallazgos; registra las auditorías rechazadas como rechazadas (`references/static-audit.md`). Rechaza el consejo de una auditoría de reescribir registros que se mantienen con cada cambio; usa los modos de solo verificación.

## Cambios de datos y de esquema

Nunca dependas de una publicación para aplicarlos, ni para no aplicarlos. Registra si la integración de la plataforma aplica cambios al publicar. Si no se ha leído, asume que sí. Aplica los cambios pendientes por la vía controlada después del go del dueño y antes de la publicación, vuelve a leer el registro, y mantén fuera de la carpeta de recogida los archivos que no piensas ejecutar. Llega a producción solo con sus datos de conexión explícitos.

## Vende solo lo que funciona

Una lista marca cada área del producto como en vivo o aún no; cada página que vende o promete la lee (planes, checkout, términos, texto de privacidad, pie de página). Lo que no está en vivo lo dice y no muestra datos de ejemplo que finjan funcionar. Una prueba falla mientras algo vendido como en vivo esté sin construir; corre fuera de la suite normal para que ningún interruptor pueda desactivarla, pasa sobre la versión exacta antes de que exista la facturación en producción y en cada promoción, y la bandera se activa el día en que la función sale en vivo.

## La vista previa del dueño

Después de las verificaciones de fase y de cualquier deploy de cierre, envía un enlace y una lista corta de acciones con resultados esperados ("Sube una foto de 6 MB como logo: la página la muestra nítida"), más lo que está sin construir o sin verificar y qué fase lo trae. Cada vista previa y cada mensaje de go nombra cada suite que no se ejecutó, con su motivo. Los comentarios de la vista previa entran a la fase en curso y no bloquean la siguiente. "Listo para probar" significa instalado en cada superficie que usa el dueño.

## Verifica: la compilación que sirve es la que revisaste

Una compilación fallida puede dejar sirviendo la versión anterior. Demuestra que sirve la nueva comprobando algo que el cambio agrega y algo que quita. Despliega solo desde una copia limpia en la punta de la línea de versión. Vuelve a verificar los controles de endurecimiento después de cada deploy, ya que un deploy puede cambiar un comportamiento que nada de tu diff tocó. Haz el smoke al final. Etiqueta después de las verificaciones, nunca antes.

## Cualquier versión, no solo un deploy web

Paquetes, instaladores, publicaciones en tiendas y clientes con back end siguen un checklist ordenado y registrado: cada paso con su comando, criterio de aprobación y evidencia; los saltos escritos con su motivo; una lista equivocada se corrige en la misma pasada. Usa el script donde exista uno. El dueño decide que una versión ocurra; una autorización se gasta con la versión que autoriza. La versión es un parche salvo que el dueño haya dicho otra cosa. Entrega primero el back end cuando un cliente necesita comportamiento nuevo del back end, y mantén cada versión del back end utilizable por el último cliente publicado. Nada sin liberar se describe en tiempo presente.

## Nunca

Forzar el movimiento de la línea de versión; promover con una omisión no aprobada, un documento desactualizado o una compuerta sin ejecutar; hacer smoke con las credenciales de una persona real o contra datos de producción; aplicar cambios de datos desde una consola; desplegar desde una copia que no sea la punta de la versión; improvisar a mano un paso con script; inferir un go; anunciar una publicación antes de que sirva la versión.

## Cómo saber que funcionó

- La versión revisada sirve en producción, demostrado con una sonda de lo agregado y otra de lo quitado, no solo con el log del deploy.
- El dueño dio un go explícito después de la vista previa, y se nombró cada suite que no se ejecutó.
- Cada precondición omitida está registrada como dispensada, con su motivo.
