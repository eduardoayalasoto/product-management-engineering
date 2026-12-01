# Preparación de la versión

Propósito: el procedimiento ordenado para una promoción a producción: precondiciones, mensaje de go/no-go, promoción, verificación, registro y rollback. Los principios están en `references/release-gate.md`; lo adicional del primer paso a producción está en `references/launch-checklist.md`.

Úsalo cuando: vayas a promover una versión revisada a producción o a las personas que la usarán, o debas demostrar que una versión estaba lista.

## 1. Precondiciones (no-go si alguna es falsa)

Publica cada punto con su evidencia. Un punto que el dueño dispensa se registra como dispensado, nunca como marcado.

- [ ] La compuerta completa aplicable pasó en local sobre la versión exacta, con cada código de salida leído del log. Una falla que ya estaba en rojo antes de esta versión sigue siendo una falla: heredada, no causada, y aun así se debe arreglar antes de la promoción.
- [ ] Ninguna suite es inestable. Una corrida en rojo seguida de una en verde se registra como ambas.
- [ ] La revisión independiente se ejecutó sobre todo el rango no liberado contra una copia quieta, y la última ronda no tiene ningún hallazgo INTRODUCED por encima de Bajo ni ningún Alto o Crítico de cualquier antigüedad (`references/independent-review.md`).
- [ ] Los documentos describen el producto tal como es, mapa de cobertura incluido. Ejecuta la verificación de documentos y la de cobertura en modo de solo verificación; corrige cada discrepancia del lado que el dueño elija; un documento desactualizado nunca se aplaza. Cuando la versión cambia un estado que todos los documentos describen (ahora existe producción, una capacidad salió en vivo), busca en todos los documentos la redacción anterior y corrígelos en una sola pasada.
- [ ] Si el producto vende o promete algo, todo lo vendido como en vivo está construido (la prueba de vender solo lo que funciona pasó sobre la versión exacta).
- [ ] Cada elemento del backlog cuyo disparador de revisión activa esta versión se atendió o recibió un nuevo disparador con su motivo.
- [ ] Las auditorías de seguridad y rendimiento sobre los cambios de la versión se propusieron al dueño; los hallazgos se corrigieron o pasaron al backlog; las auditorías rechazadas se registraron como rechazadas.
- [ ] Las instrucciones de operación se revisaron para esta versión: se propone eliminar las partes obsoletas, el contenido que pertenece a los documentos se movió con un apuntador, se agregaron las lecciones de esta fase y el estado está vigente.
- [ ] Si se agregó o cambió una automatización respaldada por un modelo, su verificación en vivo pasó sobre la versión exacta con entradas realistas, con tiempo y costo registrados, y su ficha coincide con su comportamiento.
- [ ] El ejemplo de configuración y el documento de variables listan cada ajuste que el producto lee, y el despliegue tiene valores para ellos.
- [ ] Todo cambio de esquema o de estructura de datos es una migración con versión; ninguna aplicada se editó; sin ediciones desde consola. El registro de migraciones de producción no muestra nada pendiente, o una corrida de prueba nombra lo pendiente.
- [ ] La configuración modificada de proveedores tiene una captura de pantalla vigente enlazada desde el registro de integraciones.
- [ ] Los terminado-cuando que esta versión cierra los ejecutó una persona, en un teléfono real donde dice teléfono.
- [ ] Una persona exploró los recorridos, pantallas y superficies compartidas modificados, en cada tema y ancho y como cada rol afectado; al salir a producción o tras un cambio amplio, cada pantalla y estado. Una corrida de capturas en verde prueba que las capturas se completaron, no que las pantallas se vean bien.
- [ ] Lo que se dejó fuera se declara, no se oculta.

## 2. Go o no-go

Publica el checklist con su evidencia y un párrafo: qué se entrega, qué cambió en el almacén de datos, qué cambió en los tableros de los proveedores, qué vigilar y cualquier rollback que pudiera hacer falta y que nunca se ha ensayado. Una vez que el producto tenga usuarios, nombra también la ventana de migración: lo que se rompe entre el cambio de datos y el momento en que la nueva compilación sale en vivo, y cualquier efecto de datos de una sola vez.

Nombra cada suite que no se ejecutó, con su motivo, cualquier decisión del dueño y el disparador de su siguiente ejecución. Nombra cada fase visible que el dueño no ha probado. El dueño responde go o no-go en el chat. El silencio no es un go, y un go dado en otro lado (una página de decisiones, un ticket) no libera un paso irreversible.

## 3. Promover

Promueve la versión que revisó la última ronda limpia, nunca la punta de la línea de trabajo, que puede contener trabajo agregado mientras corría la ronda. Desde una copia limpia en esa versión: primero aplica los cambios de datos pendientes después del go y vuelve a leer el registro; luego mueve la línea de versión solo por avance rápido (`merge --ff-only`, o empuja la versión exacta a la línea de versión). Un avance rápido rechazado significa que la línea divergió: arréglalo, nunca fuerces. Una compilación fallida nunca sale en vivo, por eso la verificación empieza demostrando qué compilación está sirviendo.

## 4. Verifica, en este orden

1. **La compilación nueva es la que sirve.** Lee de la respuesta de producción algo que esta versión agrega y algo que quita, elegidos a partir del cambio (una página intacta puede servir bytes idénticos). Una adición por sí sola puede venir de una caché que guarda dos compilaciones; una eliminación no. Cuenta ocurrencias en vez de líneas. Si ningún byte servido cambia, registra "no se puede sondear por contenido" y lee el identificador de la compilación. Detrás de una caché o CDN, sondea una ruta que nunca se cachee.
2. **Código y datos coinciden.** Una lectura por una ruta que no puede existir (un identificador imposible de adivinar) debe devolver el not-found propio del producto, lo que prueba un viaje de ida y vuelta al almacén de datos. Cualquier otra cosa es una sonda fallida; encuentra la causa antes de cualquier escritura en producción.
3. **Cada runtime que el push no compila está al día.** Mantén una tabla de cada runtime, qué empaqueta del código compartido, cómo se despliega y cómo leer si está atrasado. Compara la identidad de cada compilación con la versión; vuelve a desplegar los atrasados uno por servidor, cada uno confirmado como listo antes del siguiente; registra cada uno con la versión desde la que se compiló. Los jobs programados locales ejecutan solo la copia liberada.
4. **Controles de endurecimiento verificados de nuevo.** Un deploy puede cambiar un comportamiento que nada de tu cambio tocó; una dependencia sin fijar es un insumo de versión sin rastrear. Un control transitorio es peor que uno ausente.
5. **Tarjetas para compartir y publicaciones:** lee los metadatos de vista previa de la respuesta cruda de cada página pública; renderiza en un navegador real los componentes de terceros antes de la versión.
6. **Smoke, al final:** ruta de salud y límites del borde. Corre al final porque puede bloquear tu propia dirección durante un minuto.
7. **Actualiza las publicaciones** tras cualquier cambio en una superficie de herramientas expuesta.

## Etiqueta y registra

Etiqueta después de las verificaciones, nunca antes. El mapa de cobertura registra la corrida de la compuerta, las rondas de revisión y estas verificaciones. El plan recibe el nuevo estado; la narrativa de la versión anterior pasa al historial de versiones. La bitácora de entornos registra solo los eventos de entorno que causó esta versión.

Sección del historial de versiones (con fecha, con referencias, nunca reescrita): entregado (lo que recibieron los usuarios); datos (cambios aplicados, cualquier ventana de exposición); rondas y compuertas (hallazgos, correcciones, puntos aceptados con sus entradas de backlog); reglas que enseñó (movidas a instrucciones o documentos, nombradas con un apuntador); evidencia (dónde están registradas las corridas).

## Rollback, por runtime, planeado de antemano

Corregir hacia adelante a través del checklist es el valor por defecto. Un rollback nunca ensayado se nombra en el go/no-go de cualquier versión que pudiera necesitarlo.

- **Código:** vuelve a desplegar la versión anterior una vez que se sabe que corre contra el esquema actual; corrige hacia adelante después.
- **Un runtime que el push no compila:** a menudo es una reversión liberada por el checklist; una versión anterior puede ser rechazada por diseño, así que levanta esa guarda de forma deliberada para un deploy o libera la reversión.
- **Esquema:** solo hacia adelante. Nunca edites una migración aplicada; escribe una compensatoria.
- **Configuración:** restaura el último valor bueno conocido y recompila si estaba compilado dentro. Una captura de pantalla registra la intención, no el valor en vivo.
- **Una llave sospechosa de filtración:** rótala de inmediato, actualiza cada copia que lee un deploy, vuelve a desplegar cada runtime que la contiene y regístralo. Si la llave se está usando en tu contra, revócala primero.

## Cómo saber que funcionó

- Cada precondición tiene evidencia o una dispensa registrada, y el mensaje de go nombra cada suite que no se ejecutó.
- La verificación demostró que la compilación revisada está sirviendo, con una sonda de lo agregado y otra de lo quitado, y que código y datos coinciden.
- Existe una ruta de rollback para cada runtime, y los no ensayados se nombraron en el mensaje de go.
- El historial de versiones y el mapa de cobertura registran las verificaciones.
