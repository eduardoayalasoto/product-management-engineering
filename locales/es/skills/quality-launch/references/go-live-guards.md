# Salir en vivo, vender solo lo que funciona, protecciones y monitoreo

Propósito: la primera promoción en orden, la verificación de que nada de lo vendido está sin construir, la ruta de salud y su monitor, y las dos reglas sobre nuevas protecciones y verificaciones alojadas.

Úsalo cuando: el producto pasa de un enlace compartido con nadie a uno que usan desconocidos, una página vende o promete algo, agregas una protección automática o propones verificaciones alojadas. El procedimiento de promociones posteriores está en `references/release-readiness.md`; las personas y la comunicación están en `references/launch-checklist.md`.

## Salir en vivo: la primera promoción

Entra en ella cuando el dueño diga que el producto está listo para una audiencia real, después de que existan la puerta de entrada y sus páginas legales.

1. **Recursos de producción, separados de desarrollo:** el dominio en su orden; una instancia de producción del proveedor de identidad con sus propias llaves, sus registros de correo y el consentimiento expreso a los documentos legales al registrarse; una cuenta de pagos real cuando el producto cobra; un almacén de datos de producción vacío cuyos cambios esperan el adelante como todo cambio de producción; valores de producción listos para el host, con **secretos generados de nuevo, nunca copiados de desarrollo**. Los valores de producción entran al host solo en el paso 3, después de que la línea de trabajo esté fijada a valores de desarrollo y exista la línea de versión; antes de eso el host despliega la línea de trabajo a producción, de modo que valores puestos antes hacen que su siguiente push lea y escriba datos de producción. Cada cambio en un panel de control recibe una captura de pantalla.
2. **La primera versión tiene todo el producto como rango:** la ronda 1 de la revisión cubre todo lo que contiene el producto, ejecutada antes de que exista la línea de versión, con las auditorías de todo el producto propuestas. Di en el encargo que nada está en vivo, de modo que todo hallazgo es introducido. Ejecuta la verificación de lanzamiento de pago sobre la versión exacta antes de que exista la facturación de producción.
3. **Con el adelante del dueño, crear la línea de versión es la promoción**, desde una copia limpia en la versión que la última ronda liberó: aplica cada cambio de datos y relee el registro; fija la línea de trabajo a valores de desarrollo; crea la línea de versión desde esa versión y nada más, y apunta los deploys de producción del host a ella; pon los valores de producción en el host y luego inicia un deploy de producción nuevo (una variable cambiada surte efecto solo en un deploy nuevo, y los valores de tiempo de compilación solo con una recompilación); asocia el dominio propio, espera su certificado y verifica que el deploy nuevo sirve en él. Reapuntar un nombre que ya sirve algo se nombra en el mensaje de adelante y espera el adelante.
4. **Propón verificaciones alojadas** como su propio cambio, ahora que hay audiencia.
5. **Terminado cuando** la dirección de producción sirve la versión revisada (sondeos de adición y eliminación); cada runtime junto a la app ejecuta la compilación de producción con las llaves de producción; la ruta de salud responde ok; las páginas llevan la llave pública de producción del proveedor de identidad; un desconocido puede registrarse desde un teléfono con el consentimiento legal a la vista, y esa cuenta se lee de vuelta en la identidad y el almacén de datos de producción; cada token pertenece a un solo entorno, tiene alcance y está registrado, los de duración limitada están revocados y la herramienta de línea de comandos del proveedor tiene la sesión cerrada; las llaves temporales de producción están borradas o rotadas; nada de lo vendido está sin construir; las páginas legales coinciden con el código y el dueño aprobó su texto; ningún documento sigue describiendo producción como sin construir (buscado por frase); el registro de entornos contiene el mapeo verificado con su fecha.
6. **Luego propón el monitor de disponibilidad** en producción.

## La verificación de lanzamiento de pago: vende solo lo que funciona

Una lista en el código marca cada área como en vivo o aún no. Toda página que vende o promete lee esa lista: la tabla de planes y sus líneas, el pago, los términos, el texto de privacidad, el pie de página. Lo que no está en vivo dice "próximamente", no se puede configurar y no muestra datos de ejemplo que finjan funcionar. Contrasta cada frase legal con el código en ambos estados de cada indicador.

Una prueba falla mientras algo vendido o prometido como en vivo esté sin construir. Se ejecuta **fuera de la suite normal** como su propio comando, de modo que ninguna variable u omisión pueda apagarla, y pasa sobre la versión exacta antes de que exista la facturación de producción y en cada promoción posterior. **El indicador cambia el día en que la función sale en vivo**, junto con cada frase de "aún no" sobre ella, porque un indicador rezagado miente en el otro sentido. Mover un área a "aún no" es una decisión de producto con sus páginas por actualizar.

## La ruta de salud y el monitor de disponibilidad

La ruta existe desde el primer deploy; el monitor se propone una vez que se cumple el "terminado cuando" anterior, ya que desarrollo no tiene nada que vigilar.

- **La ruta de salud responde éxito con un estado de configuración y almacén de datos solo cuando la configuración se analizó y el almacén de datos respondió, y con un estado de servicio no disponible en caso contrario.** Devuelve un conteo, nunca una fila. Mantenla en esa dirección y con esa forma para que un servicio de monitoreo la encuentre.
- **El monitor verifica esa ruta y hace la aserción sobre el campo del almacén de datos, no solo sobre el código de estado**, confirmado desde una segunda ubicación, con un latido (heartbeat) para cada trabajo programado y una ruta de alerta probada con una falla controlada. Hasta que ese simulacro se haya ejecutado, reporta el monitor como aún no probado.
- **La página de estado es decisión del dueño** (pública, solo miembros o ninguna), tomada antes de que el servicio de monitoreo cree una. Una pública se enlaza desde el pie de página.
- **Captura la configuración del monitor y registra la dirección de la página de estado**; qué sondea y a quién avisa viven en el servicio de monitoreo, así que ese registro es el único lugar donde el siguiente lector lo aprende. Reapúntalo si el dominio propio llega después.

## Protecciones y verificaciones alojadas

- **Nunca entregues una protección nueva de cierre ante fallas en el mismo cambio que el producto que protege.** Una verificación que nunca ha pasado es indistinguible de una compilación rota, y el host puede seguir sirviendo en silencio el deploy anterior. Entrega el producto, confírmalo y luego conecta la protección como su propio cambio.
- **La compilación deliberadamente no depende de verificaciones alojadas.** La compuerta local más un adelante humano es toda la compuerta. Propón verificaciones alojadas al salir en vivo o cuando una segunda persona empiece a hacer push a la línea de trabajo. Ejecutan lo que ejecuta la compuerta excepto la ruta autenticada, y se conectan como su propio cambio después de que existan sus secretos.

## Cómo saber que funcionó

- El registro de la primera versión muestra el orden anterior, con los valores de producción ingresados solo después de fijar la línea de trabajo.
- La prueba de lanzamiento de pago pasa sobre la versión exacta y no forma parte de la suite normal.
- El simulacro del monitor (una falla controlada que generó una alerta) está registrado, o el monitor se reporta como no probado.
- Ninguna protección se entregó en el mismo cambio que aquello que protege.
