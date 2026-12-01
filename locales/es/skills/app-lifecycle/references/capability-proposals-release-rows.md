# Propuestas de capacidades, filas 3: tiempo real a evaluadores

Propósito: El tercer grupo de filas de capacidades (tiempo real, CI alojado, rama de producción, agente embebido desplegado, firewall de proxy, evaluadores validados), con qué es cada una, cuándo proponerla, la parte del dueño y dónde está el cómo.

Úsalo cuando se haya disparado un disparador de la tabla de `references/capability-proposals.md` para una de estas filas y estés escribiendo la propuesta.

## Tiempo real
Suscripciones desde el navegador, que reabren la frontera entre el proveedor de identidad y la base de datos con políticas de solo lectura acotadas al recurso público.
- **Cuándo:** cuando la queja es el retraso del polling, no antes.
- **Dueño:** confirmar que el retraso es el problema; habilitar la configuración acordada del proveedor.
- **Cómo:** `references/choosing-defaults-sharing-and-operations.md` (polling); `references/data-and-database-production.md`; `/pm:access-control`.

## Compuerta de CI alojado
Una compuerta alojada conectada al despliegue solo después de que puede ejecutarse con éxito.
- **Cuándo:** en el go-live, o cuando una segunda persona empieza a hacer push a la rama del producto; se conecta después de que existan sus secretos, nunca empaquetada con un release del producto.
- **Dueño:** agregar los secretos del repositorio; configurar las verificaciones requeridas.
- **Cómo:** `/pm:quality-launch` (guardas y CI alojado).

## Rama de producción y procedimiento de release
Una rama de producción con nombre, la verificación del registro de migraciones, la compuerta local, la revisión independiente, el visto bueno del dueño y las verificaciones posteriores al deploy.
- **Cuándo:** el primer release a una audiencia real.
- **Dueño:** dar el visto bueno; conectar la rama de producción en el host; entregar la configuración del proveedor de producción.
- **Cómo:** `references/stage-front-door.md` (etapa 9); `/pm:quality-launch`; `references/environments-and-secrets.md`; `references/data-and-database-production.md`.

## Agente embebido desplegado
Un agente al que puede llegar alguien que no es el desarrollador. Mediante una llamada simple a la API de un modelo corre donde corra la app, incluida una función serverless, siempre que la ejecución en vivo más lenta quepa en el límite de tiempo de la función (mídelo, no lo supongas). Mediante un SDK de agentes que lanza un subproceso necesita un host de larga duración. En un servicio de agentes administrado el ciclo corre en el proveedor, pero la app sigue ejecutando las herramientas y sosteniendo el stream, así que el límite de tiempo de la función sigue aplicando.
- **Cuándo:** el primer agente que tiene que salir de localhost.
- **Dueño:** crear una llave del proveedor de modelos con un límite de gasto y entregarla al despliegue; para un runtime con subproceso o una ejecución demasiado larga para una función, crear además el proyecto del host de larga duración y aprobar lo que se mueve allí.
- **Cómo:** `/pm:ai-in-product`, empezando por la tarjeta del agente y luego el runtime que corresponda.

## Firewall de proxy y sello de origen
Un firewall de aplicaciones web del lado del proxy y una verificación de origen con encabezado secreto: una regla de transformación agrega un encabezado secreto, la app rechaza las solicitudes de producción que no lo traen (la ruta de salud queda exenta) y solo entonces confía en el encabezado de IP del cliente del proxy.
- **Cuándo:** bloqueada hasta que se elija un host que acepte un proxy al frente; algunos hosts exigen registros solo DNS.
- **Dueño:** elegir ese host; configurar el proxy, el firewall y la regla de transformación; entregar acceso a la cuenta. El agente genera el secreto del sello.
- **Cómo:** `/pm:access-control` (bypass del origen).

## Evaluadores validados
Un juez automatizado de las salidas del producto, contrastado con los veredictos de las personas. Su parte del primer día cuesta casi nada: guarda cada veredicto humano sobre una salida real desde el primero, porque después no se puede recuperar, y el veredicto del juez a su lado una vez que exista un juez.
- **Cuándo:** hay suficientes etiquetas humanas sobre salidas reales para medir la concordancia y una decisión depende del juez; sigue la concordancia a lo largo del tiempo desde la segunda versión del juez. Antes del uso real hay pocas etiquetas, y validar con datos de muestra mide la muestra; un dueño que preguntó «¿de verdad necesitábamos evaluadores validados en este punto?» después de que cada juez se validó primero tenía razón.
- **Dueño:** etiquetar salidas reales, o nombrar quién lo hace.
- **Cómo:** lee primero fallas reales, escribe un juez para una falla que sigue ocurriendo y valídalo cuando algo dependa de él (`/pm:ai-in-product`, `/pm:analytics`).

## Cómo saber que funcionó

- Cada propuesta nombra su disparador, la parte del dueño y el plan de pruebas antes del código.
- Tiempo real espera hasta que el retraso del polling sea la queja declarada; los evaluadores esperan hasta que existan suficientes etiquetas humanas.
- Los veredictos humanos sobre salidas reales se guardan desde el primero, exista o no un juez.
