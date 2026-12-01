# Etapas 5 y 6 en detalle: primer slice real y prueba en el navegador

Propósito: la larga parte media del ciclo de vida, donde las pantallas de ejemplo se convierten en un producto real detrás del inicio de sesión y la matriz de permisos se comprueba en un navegador.

Úsalo cuando construyas el primer slice real o compruebes la matriz de permisos. El primer deploy (etapa 7) está en `references/stage-publish.md`.

## 5. El primer slice real

**Produce.** Inicio de sesión que aterriza en el inicio del miembro y envía a quien visita sin sesión al inicio de sesión y de vuelta; workspaces; la primera migración; los recursos propios del miembro; la superficie pública, si existe, de la pantalla a la tabla; la suite de navegador con sesión iniciada con cada recorrido como una prueba; los documentos principales. Es la etapa larga.

**Terminado cuando** una persona puede:
- iniciar sesión como dos miembros de workspaces distintos y no ver los datos del otro;
- realizar la acción pública desde un teléfono sin cuenta, donde exista un público anónimo;
- realizar la acción de una sola vez del producto y que se le rechace una segunda vez;
- enviar `<script>alert(1)</script>` y verlo como texto;

y cada recorrido tiene un spec end-to-end confirmado cuyos pasos con sesión iniciada inician sesión mediante el componente propio del proveedor en su instancia de desarrollo, con una cuenta por rol. La suite con sesión iniciada pasa dos veces seguidas como dos invocaciones separadas con su propio setup y teardown (una suite que solo pasa en una base de datos limpia no es una suite), y la suite pública pasa sin ninguna variable de identidad. Los documentos de arquitectura, flujos, permisos y variables y el mapa de cobertura describen el slice (`/pm:records`); las líneas de documentación falsas se corrigen; la línea del plan registra la finalización frente a este terminado-cuando. No se despliega nada, así que no se debe la lista de verificación del release.

**Hacerlo bien**
- Cuando el contenido llegue desde una integración (eventos, trazas, importaciones), entrega datos de ejemplo que un workspace pueda cargar y quitar, llenando cada pantalla; un producto que empieza vacío no se puede juzgar.
- Detente si el setup no apunta solo a desarrollo: la cadena de conexión nombra desarrollo, nada está vinculado, la base de datos de desarrollo no tiene tablas, el archivo de entorno está lleno.
- Planea en una página y espera solo las decisiones sin resolver del dueño. El plan nombra la tabla de workspaces (indexada a la organización, o en la forma individual al usuario), las funciones de autorización y la primera migración (`/pm:access-control`).
- Aplica la primera migración con la herramienta de línea de comandos, con el destino explícito, nombrada según la versión que registra el ledger.
- Las pantallas conservan su forma; lo que cambia es de dónde vienen los datos y cómo se autentican las personas. Usa los componentes propios del proveedor, con el estilo del diseño, nunca reconstruidos.
- Implementa cada recorrido una vez y luego vuelve a correrlo por la puerta. Incluye actores simultáneos donde el producto los tenga (un miembro en escritorio y usuarios anónimos en teléfono compartiendo un recurso). Simular la sesión no prueba el inicio de sesión; los pasos de pago o de bandeja de entrada real se quedan en suites live o de operador con los pasos circundantes condicionados. Una racha de muchas revisiones y deploys sin una prueba de navegador de la app en ejecución prueba poco.
- Forma de organización: el global setup del harness crea una organización por cuenta de prueba, la deja más allá de la pantalla de elegir organización y da a cada rol adicional su membresía en la organización de la primera cuenta. Un inicio de sesión que tiene éxito mientras la espera de la URL del miembro agota el tiempo es el síntoma de un harness que no lo hizo. Forma individual: cada cuenta de prueba es su propio workspace, sin segundo rol.
- Revisa a mano sin bandejas de entrada: las direcciones con forma de subdirección de prueba aceptan el código de prueba, así que una persona puede ser dos miembros. "Teléfono" significa modo de dispositivo hasta que exista un deploy.
- Termina con un solo resumen: qué existe, qué cubren las pruebas, qué se dejó fuera, cómo revisa a mano el dueño. Pasa aquí una vez las instrucciones del agente; es donde por primera vez se encuentran con código real (`/pm:delegation`).
- Luego sigue adelante. El dueño usa el producto y envía una lista plana de lo que debería suceder (no de cómo construirlo); ese es el modo normal de trabajo de aquí en adelante.

## 6. Prueba en el navegador

**Produce.** La matriz de permisos comprobada en el navegador extendiendo la suite de la etapa 5: quién puede hacer qué, qué se rechaza, qué aún no está construido.

**Terminado cuando.** Cada fila de la matriz es ejercitada por un miembro real de su rol; cada página se renderiza, rechaza o redirige al inicio de sesión como dice su fila para cada rol, un miembro de otro workspace y quien visita sin sesión; las pruebas tocadas y nuevas pasan; los documentos de pruebas y el mapa de cobertura describen la prueba; el documento de permisos contiene una matriz que el dueño ha leído y una sección de "aún no implementado" que el dueño cree.

**Hacerlo bien.** Lee el documento de permisos contra la intención; esta es la parte en la que hay que ir despacio. La matriz es la base de toda prueba futura y revisión automatizada; sin ella el agente no puede distinguir un bug de una función. Haz dos preguntas por fila: ¿es esto lo que quería, y el código lo hace o solo lo dice el documento? Las elecciones de política sin resolver van al dueño como decisiones; mientras la lectura del dueño está pendiente, este terminado-cuando permanece abierto sin detener la siguiente etapa. Un permiso que existe en el modelo pero que nadie posee va en "aún no implementado", no en la matriz como si funcionara. Una fila equivocada se corrige con una oración del dueño, y el agente cambia código y documento juntos.

## Cómo saber que funcionó

- Dos inicios de sesión de workspaces distintos no pueden leer las filas del otro, y la suite con sesión iniciada pasa dos veces seguidas.
- Cada fila de la matriz de permisos se mapea a una prueba de navegador que pasa o está en "aún no implementado".
- El dueño ha leído la matriz y cree la sección de no implementado.
