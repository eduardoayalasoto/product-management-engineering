# Propuestas de capacidades: qué proponer a continuación y cuándo

Propósito: Las etapas por defecto llevan un producto hasta su primer release. A partir de ahí el agente propone una capacidad cuando se activa su disparador y el dueño da el visto bueno. El correo, los trabajos programados y una API para agentes externos son filas, no etapas.

Úsalo cuando planees una fase o te pregunten «¿qué sigue?»: propone cada fila cuyo disparador se haya activado. El detalle de las filas está en `references/capability-proposals-operations-rows.md`, `references/capability-proposals-rows.md` y `references/capability-proposals-release-rows.md`.

## Reglas

- Lee la lista cada vez que planees una fase y propone cada fila cuyo disparador se activó. «¿Qué sigue?» se responde desde aquí y desde el plan, no de memoria.
- Un prerrequisito puede activarse durante las primeras etapas. Las páginas legales no esperan al release.
- Una fila no es una afirmación de implementación. Nada está conectado hasta que un producto lo construye, y cada producto registra lo que realmente está conectado a medida que construye. El seguimiento de errores permanece nombrado y sin conectar hasta que se active su disparador.
- Nombra desde el principio la parte del dueño, porque la mayoría de las filas necesitan una cuenta, un ajuste de panel o una decisión que solo el dueño puede tomar. Una propuesta que lo oculta se atora a medias.
- Registra ahora, automatiza después. Lo que es barato de guardar e imposible de recuperar va en la primera versión: los veredictos de las personas, lo que hicieron. La maquinaria que lo consume espera a su disparador.
- Cuando el cómo de abajo no alcance, lee un producto que ya haya publicado la fila e incorpora lo que aprendió a la skill que contiene el cómo.

## Cómo es una propuesta

La primera capacidad construida de esta manera fueron los límites de inundación en el edge en un producto de preguntas y respuestas en vivo. El pedido del dueño fueron dos frases: un límite contra el abuso de unas sesenta solicitudes por minuto por IP, solo para las llamadas a la API, y un plan que cubriera qué implementar, cómo probarlo y los criterios de aceptación. El agente respondió con un plan antes de escribir código:

1. **Qué significa el pedido en esta app.** No había prefijo de API: cada escritura era una server action enviada como POST a la página actual. «Las llamadas a la API» se convirtió entonces en «limitar los POST y dejar en paz los GET»; mover las acciones bajo un prefijo solo para que coincidiera habría sido una reescritura sin sentido.
2. **Dónde el número del dueño acierta y dónde no.** Sesenta por minuto sirve para un host y no para una sala: cien teléfonos en una misma red Wi-Fi son una sola IP. Dos reglas, una por superficie, cada una con su número.
3. **Qué implementar**, archivo por archivo, incluido lo que ve el usuario cuando se rechaza una solicitud, no solo el rechazo.
4. **Cómo probarlo**, con honestidad: qué fija una prueba unitaria, qué no puede correr en local (el edge del host no existe en desarrollo, así que la prueba es el registro del deploy y una prueba de humo contra el sitio desplegado) y qué se revisa a mano en un teléfono.
5. **Criterios de aceptación** que una persona pueda verificar.
6. **Qué necesita a una persona**: el plan de hosting (acota cuántas reglas existen) y cualquier número que sea un juicio y no una medición. «Si la primera sala real en una red compartida lo dispara, cambia el número, no el diseño».

## Tabla de disparadores

| Capacidad | Propónla cuando |
|---|---|
| Monitor de disponibilidad y página de estado | se cumple el criterio de terminado del go-live; enlaza la página de estado desde el pie de página en su propio cambio |
| Límites de inundación en el edge | el primer deploy ya se hizo y existe una superficie pública de escritura |
| Páginas legales y consentimiento al registrarse | antes de pedirle algo al primer desconocido (con la puerta de entrada) |
| Tarjetas para compartir e íconos | cualquier página pública que se vaya a pegar en un chat; la puerta de entrada es una |
| Analítica de comportamiento, sin cookies | existe una página de aterrizaje y la página de privacidad puede prometerlo |
| Seguimiento de errores | los primeros usuarios reales, o el primer error de servidor que nadie vio |
| Rama de producción y procedimiento de release | el primer release a una audiencia real |
| Compuerta de CI alojado | en el go-live, o cuando una segunda persona hace push a la rama del producto, como su propio cambio |
| Correo transaccional | un flujo debe llegar a alguien fuera de la sesión |
| Webhooks de eliminación y datos personales | antes del primer cliente de pago, o de la primera solicitud de eliminación |
| Trabajo de retención o purga | la primera promesa sobre retención en una página legal |
| Tokens de API | la fase que da acceso a un agente externo |
| Servidor MCP remoto con OAuth | un agente externo debería actuar como miembro y un token pegado es la fricción, o un directorio exige OAuth |
| Repositorio público complementario | la primera página pública que necesita un lugar donde reportar un error, o el paquete MCP |
| Tiempo real | cuando la queja es el retraso del polling, no antes |
| Evaluadores validados | hay suficientes etiquetas humanas sobre salidas reales para medir la concordancia y una decisión depende del juez |
| Agente embebido desplegado | el primer agente que tiene que salir de localhost |
| Firewall de proxy y sello de origen | bloqueada hasta que se elija un host que acepte un proxy |

Cada fila, en `references/capability-proposals-operations-rows.md`, `references/capability-proposals-rows.md` y `references/capability-proposals-release-rows.md`, indica qué es, cuándo proponerla, la parte del dueño y dónde está el cómo.

## Cómo saber que funcionó

- Cada propuesta nombra su disparador, la parte del dueño y su plan de pruebas (incluido lo que no puede correr en local) antes de cualquier código.
- Ninguna fila se describe como construida salvo que las notas de integración del producto digan que está conectada.
- Los datos baratos de guardar e imposibles de recuperar (veredictos humanos, acciones de los usuarios) se registran desde la primera versión.
