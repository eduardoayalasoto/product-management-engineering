# La suite de navegador autenticada

Propósito: qué necesita la suite que inicia sesión con cuentas reales, qué restablece y las tres reglas del inicio de sesión en sí.

Úsalo cuando: construyes o reparas la suite de navegador con sesión iniciada. La tabla de arneses y la compuerta están en `references/test-harness-layout.md`.

## La ruta autenticada

La suite que inicia sesión con cuentas reales en la instancia de desarrollo del proveedor de identidad.

- **Dos ajustes y ninguna forma de fijar uno solo:** un patrón de direcciones de prueba y el código de verificación que la instancia de desarrollo acepta para cada una de esas direcciones. Sin buzón de correo, sin la cuenta de una persona real. Cada cuenta adicional se deriva de la primera.
- **La preparación global se ejecuta antes de que se abra cualquier navegador** porque un worker hereda solo el entorno que existía cuando fue creado. Obtiene el token de prueba de protección anti-bots del proveedor, crea los usuarios de prueba si faltan, en la forma de organización crea una organización para cada uno y la lleva más allá de cualquier pantalla que el proveedor ponga delante de la app (una sesión pendiente cuenta como sin sesión), da a cada rol secundario su membresía y elimina todo lo que esas cuentas poseen.
- **Una prueba de cliente nuevo cubre lo que la preparación omite:** una dirección nueva por corrida a través del propio componente de registro del proveedor hasta el primer recurso creado, con un cierre que elimina al usuario y la organización.
- **El cierre lo elimina de nuevo. Una corrida parte de nada y no deja nada;** ejecutar la suite dos veces seguidas como dos invocaciones es la verificación. Repetir pruebas dentro de una invocación no repite la preparación ni el cierre. Nunca saques una sola prueba de un grupo serial.
- **Forma individual** (un usuario por espacio de trabajo): la preparación se niega a iniciar a menos que la dirección, el código y la llave del proveedor estén fijados, obtiene el token y encuentra o crea al usuario mediante el back end del proveedor; nunca crea la fila del espacio de trabajo, que la costura de sesión de la app crea la primera vez que lo ve, como con un usuario real.
- **Tres reglas de inicio de sesión:** inicia sesión mediante el propio componente del proveedor, no por programación; espera al evento, no al campo (el cuadro del código puede mostrarse antes de que el código se envíe); haz que un rechazo silencioso se nombre a sí mismo registrando cualquier respuesta de acción que el proveedor marque como sin sesión y lanzando una excepción en el paso posterior a cada prueba.

## Cómo saber que funcionó

- La suite pasa dos veces seguidas como dos invocaciones separadas y no deja nada atrás.
- Una prueba de registro con dirección nueva llega al primer recurso creado y se limpia a sí misma.
- Un rechazo silencioso del inicio de sesión hace fallar la prueba con un mensaje que lo nombra.
