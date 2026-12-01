# Distribución del arnés, el contrato de scripts y la ruta autenticada

Propósito: cómo se organizan las suites para que cada una simule algo distinto, qué comandos componen la compuerta, cómo se prueba un producto con dos mitades y qué necesita la suite de navegador con sesión iniciada. Los nombres de carpetas y scripts son una sugerencia.

Úsalo cuando: agregas un arnés, defines o auditas la compuerta, pruebas un cliente y un back end juntos, o construyes la suite que inicia sesión con cuentas reales. Los principios están en `references/test-harness.md`. La suite con sesión iniciada está en `references/test-authenticated-suite.md`.

## Cada arnés

Antes de agregar uno, escribe qué simula. Si todos los demás arneses simulan el mismo lado, vuelve a cubrir terreno ya cubierto.

| Arnés | Real | Simulado | Se ejecuta |
|---|---|---|---|
| Unit | Módulos puros: funciones de autorización, esquemas, hashing, límites, escape, el esquema de configuración, protecciones de código fuente que rechazan un patrón en el árbol, números de reglas de borde | Almacén de datos, identidad, navegador | gate |
| Integration | El almacén de datos de desarrollo: esquema aplicado, reglas de denegación, aislamiento entre clientes, invariantes y condiciones de carrera mediante consultas reales (no una prueba de migrar desde cero, salvo que se agregue una y se nombre) | Identidad, tras la misma costura | gate |
| Schema catalog | Cada relación y función enumeradas desde el catálogo para que los objetos futuros queden cubiertos: reglas de fila activas, permisos, ninguna función privilegiada fuera de una lista fijada | Sin identidad, sin fixtures; una consulta de solo lectura a la base de datos que nombra la propia conexión de la app | gate |
| Browser, public | Un navegador real, perfil de teléfono, los datos de desarrollo; el recorrido anónimo | Identidad de miembro | gate |
| Browser, authenticated | La instancia de desarrollo real del proveedor de identidad y sesiones reales, una cuenta por rol | Correo (una dirección de prueba y un código fijo) | gate local |
| Visual | Un conjunto acotado de capturas por versión (un ancho y un tema por fila) y, bajo petición, un barrido completo; 320 es un ancho de aserción, nunca un ancho de captura | Identidad donde una captura no inicia sesión | fuera de la compuerta, a propósito |
| Live agents | El modelo real con las instrucciones de cada agente y herramientas acotadas a la solicitud | Nada | fuera de la compuerta: cuesta dinero |
| Smoke | Una dirección desplegada, sin escrituras: salud, luego cada regla de borde activada con escrituras que no escriben nada | Nada | después de cada deploy, al final |

La suite del catálogo de esquema nombra su destino por la conexión que usa la app, nunca por un vínculo o archivo de configuración, se omite de forma ruidosa cuando no nombra ninguno, y su **primera aserción es que existen las propias tablas del producto**; toda otra aserción del catálogo espera una lista vacía, así que contra el proyecto equivocado o uno vacío todas pasan.

## Cuando el producto tiene dos mitades

Un back end con un cliente, o un host y la herramienta de terceros que maneja. La misma pregunta, más columnas: di para cada arnés cuál de back end, cliente, host y herramienta manejada es real, simulado o ausente.

- **Un defecto que necesita ambas mitades reales, o un reinicio, es invisible cuando toda suite simula la otra mitad.** Construye un arnés con ambas reales que pueda matar un proceso a mitad del recorrido (sesión nueva, envío, segunda sesión, recarga, reinicio del host, reconexión). Se ejecuta solo en local, así que registra la versión de cada repositorio y cualquier cambio sin confirmar en el árbol hermano junto con su resultado.
- **Dos suites de DOM, una a cada lado de un cable, no pueden ver el cable.** Un recorrido que lo cruza necesita un arnés de navegador que haga la aserción de la llegada.
- **Un cliente viejo debe seguir funcionando contra un back end nuevo.** Un arnés de compatibilidad maneja la página real del cliente contra un stub que habla solo el conjunto de mensajes del último cliente publicado, desde un **fixture congelado**. Afirma que la página arranca limpia, que una función que el lado viejo no puede alimentar se oculta sola, que el lado nuevo no envía nada que el viejo descartaría y (el caso de contraste) que un host que sí envía el mensaje nuevo obtiene la función, de modo que la compuerta no pueda pasar rompiéndola.
- **Reproduce capturas reales:** graba el flujo de la herramienta manejada desde la propia herramienta y reprodúcelo en el navegador con ancho de teléfono y de escritorio.
- **Una verificación que cuesta dinero o compra recursos reales es una verificación de operador**, fuera de toda compuerta y ejecutada a propósito después del cambio que cubre.
- **Empareja el smoke test sin autenticación con un canario autenticado** con credenciales dedicadas después de cualquier deploy que toque el inicio de sesión, las sesiones, la propiedad, los derechos de uso o la admisión de conexiones.
- **Cuando las verificaciones alojadas ejecutan un subconjunto de la compuerta local,** escribe qué dejan fuera y por qué, y pon los comandos y resultados de la corrida local en la solicitud de revisión, para que un revisor distinga una compuerta no ejecutada de una falla.

## Configuración del navegador y el módulo de servidor compartido

- **Dos configuraciones, no dos proyectos en una:** la suite pública y la suite autenticada, de modo que la pública no necesite identidad.
- **Un módulo de servidor compartido** declara el directorio de compilación, el puerto y la dirección de la app, y cada ajuste opcional del que depende una suite, cada uno fijado en activo o inactivo, de modo que el archivo de entorno local del desarrollador no pueda decidir lo que afirma una suite. **Nunca reutiliza un servidor existente**: un puerto ocupado falla de forma ruidosa en lugar de probar un paquete viejo.
- **Las suites de navegador compilan en su propio directorio y sirven en su propio puerto,** de modo que nunca pelean con un servidor de desarrollo que tengas abierto.
- **Fija el esquema de color en todas las configuraciones y di por qué.**
- **Una suite cuyas pantallas muestran un secreto desactiva el trace y el video,** porque conservan lo que mostró la página. Las capturas de pantalla se mantienen apagadas salvo que una captura deba mostrar la pantalla; entonces enmascara el elemento del secreto o revoca el secreto en un paso final para que la imagen contenga uno muerto. Donde el ejecutor solo permite el trace como ajuste de archivo completo o de configuración completa, da a la pantalla del secreto su propio archivo o revoca el secreto al terminar la corrida.

## El contrato de scripts

- **typecheck** cubre también las pruebas, sin caché incremental. **test** es unit más integration; separa la suite de integración (aún dentro de la compuerta) cuando necesita una credencial que la corrida unitaria no debe tener. **e2e** y **e2e:auth**. **visual** fuera de la compuerta. **smoke** con la dirección siempre explícita.
- **gate** ejecuta el contrato aplicable al final de la fase y antes de los pushes que despliegan, en ese orden, para la forma y la etapa del producto. Compara el script real con este contrato; el dueño decide cualquier conjunto menor, registrado en el plan con razón y disparador de revisión. Una prueba unitaria puede fallar cuando el script de la compuerta deja de invocar una suite de navegador (verifica qué ejecutan los comandos, alias incluidos). Los nombres aquí coinciden con los scripts reales; un script que no existe no se lista.
- Sin verificaciones alojadas, la compuerta local es la compuerta; si existen verificaciones alojadas, ejecutan la compuerta menos la suite autenticada, y esa brecha la cubre la compuerta local, nunca una omisión silenciosa.

## Cómo saber que funcionó

- Cada arnés tiene una fila que nombra qué hace real y qué simula, y el script de la compuerta coincide con el contrato o registra la elección más acotada del dueño.
- La suite autenticada pasa dos veces seguidas como dos invocaciones separadas.
- Una prueba de compatibilidad falla cuando el lado nuevo envía algo que el cliente viejo congelado descartaría.
