# Listado en plataforma de asistentes: anotaciones, texto y las pruebas

Propósito: cómo fijar los hints de las herramientas, escribir nombres, descripciones y texto del listado que una revisión acepte, y qué pruebas sostienen las reglas de datos del listado.

Úsalo cuando: anotas herramientas, escribes el texto del listado o agregas las pruebas de la revisión. Los datos restringidos, las respuestas y la página de privacidad están en `references/assistant-platform-data.md`.

## Anotaciones

Cada herramienta fija los hints read-only, destructive y open-world como booleanos explícitos. Los valores salen del servidor; una justificación nunca los cambia. Un hallazgo automático puede apelarse en el portal.

| Hint | Verdadero | Falso |
|---|---|---|
| Read-only | Estrictamente obtiene, consulta, lista, recupera, calcula o previsualiza | Crea, actualiza o borra, envía, publica, sube, encola trabajo, inicia un job o escribe logs |
| Destructive | Borrado, sobrescritura, cancelación, revocar acceso, un envío o transacción que no se puede deshacer, incluso solo en algunos modos, mediante parámetros por defecto o efectos secundarios indirectos | Herramientas de solo lectura, y solo escrituras aditivas sin efecto destructivo ni irreversible. Poder deshacer una acción no justifica por sí solo el falso |
| Open-world | Entidades públicas o abiertas: publicar en público, publicar, enviar mensajes a destinatarios externos, enviar formularios, búsqueda web | Una cuenta, workspace o catálogo privado y acotado, aunque esté alojado en otra parte. La conectividad por sí sola no lo decide |

- **Un efecto irreversible es una herramienta propia.** Una verificación automática marcó un create que cerraba la sala previa del usuario mientras estaba declarado como no destructivo; pasó a ser un create que no cierra nada y un cierre destructivo por separado.
- **Todo lo que ve el público vuelve open-world a la herramienta:** el cierre de una sala pública, o una pausa que reporta una página de estado pública.
- **Reabrir es aditivo; cerrar no:** la reapertura puede ser no destructiva, el cierre sigue siendo destructivo.
- **Las anotaciones no son consentimiento:** no otorgan permiso ni reemplazan la autorización, la validación de entradas ni la confirmación humana; para operaciones irreversibles se usa el propio aviso de confirmación del host.
- Ten lista una oración por hint por herramienta (qué es irreversible o público, y cuándo): una página de la plataforma aún puede pedirla en el envío.

## Nombres, descripciones y texto

- **Nombres de herramientas:** verbos simples y únicos para lo que hace la herramienta; sin palabras promocionales o comparativas, jerga ni ids opacos.
- **Las descripciones** dicen qué hace la herramienta, cuándo usarla, límites y efectos secundarios, y coinciden con el esquema y el comportamiento; las cláusulas de "no usar para" mantienen en silencio los casos negativos. **Sin dirigir al modelo** en ningún lugar que este lea (títulos, anotaciones, instrucciones): nada que le diga que prefiera el plugin, que se active más allá de la intención del usuario ni que desprestigie alternativas.
- **El listado:** un nombre que no sea una palabra genérica del diccionario salvo que sea la marca; sin "MCP", "server" ni "plugin" después; nada que insinúe que la plataforma lo hizo o lo respalda; sin comparaciones ni afirmaciones no verificables; no se aceptan plugins de prueba o demo.
- **Dinero:** el comercio es solo para bienes físicos; los usuarios de un producto de pago inician sesión en la cuenta que ya pagan; el plugin puede decir que una función no está en el plan del usuario y enlazar a una página informativa de planes, nunca mostrar planes, iniciar una suscripción, promover una mejora de plan ni enlazar a un checkout; sin tarifas exclusivas de la plataforma, sin una versión peor que el sitio web, sin anuncios.
- **Qué puede listarse siquiera:** algo que la plataforma no pueda hacer ya de forma nativa; apto para audiencias generales, nunca dirigido a niños pequeños; nada de la lista de prohibidos de la plataforma (por ejemplo ejecutar transferencias de dinero u operaciones bursátiles); no se aprueba un plugin que principalmente retransmita el servicio de otra empresa como capa de paso; un plugin con componentes de interfaz necesita su propio dominio, una política de seguridad de contenido que permita exactamente los dominios de los que obtiene datos y una explicación por dominio de frame; cada caso de revisión pasa en cada superficie donde se ofrece.

## Las pruebas que lo sostienen

1. **La lista de herramientas tal como se revisó:** una instantánea de nombres, títulos, descripciones, esquemas, anotaciones, declaraciones de seguridad e instrucciones, de modo que cada cambio sea un diff deliberado.
2. **Ningún secreto en la lista:** ninguna entrada cuyo nombre o descripción pida una clave, secreto, contraseña, token o código, ni hoja de respuesta con esa forma.
3. **Respuestas en lista de permitidos:** fixtures con forma real por cada herramienta, rechazos incluidos, cada hoja dentro del conjunto divulgado.
4. **La página de privacidad es igual al conjunto divulgado,** en ambos sentidos.
5. **Las anotaciones son iguales a la tabla de decisiones** de la documentación del producto, una fila por herramienta con su razón.
6. **El campo de metadatos aceptado** en initialize y en las llamadas a herramientas; para una superficie sin inicio de sesión, descubrimiento abierto y llamadas con control.
7. **El paquete fija:** el archivo es igual a la carpeta, los casos de revisión son iguales a los casos de las evals, la skill nombra exactamente las herramientas servidas.

## Cómo saber que funcionó

- Las pruebas 1 a 7 existen y fallan cuando cambia un campo, una anotación, un caso o el nombre de una herramienta sin un diff deliberado.
- Las anotaciones son iguales a la tabla de decisiones de la documentación del producto, una fila por herramienta con su razón.
- No aparece lenguaje que dirija al modelo en títulos, anotaciones, instrucciones ni texto del listado.
