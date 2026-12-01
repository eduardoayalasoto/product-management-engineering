# Arnés de pruebas: que un resultado en verde signifique algo

Propósito: organizar las pruebas para que una corrida exitosa demuestre algo real, definir qué es la compuerta y mantener honestos los resultados. Una suite puede pasar contra el entorno equivocado, datos equivocados o una compilación vieja y no demostrar nada.

Úsalo cuando: escribas o ejecutes pruebas, demuestres un arreglo, enfrentes una corrida en rojo o inestable, o debas responder "¿está verificado?". El mapa de lo verificado está en `references/derive-tests.md`.

## La pregunta única: ¿qué simula cada arnés?

Un bug sobrevive exactamente donde todos los arneses simulan el mismo lado. Antes de agregar una suite, escribe qué vuelve real; si todo lo demás simula el mismo lado, vuelve a cubrir terreno ya cubierto.

| Arnés | Hace real | Simula | Corre |
|---|---|---|---|
| Unitario | Lógica pura: funciones de autorización, esquemas, límites, escape de caracteres, validación de configuración | Almacén de datos, identidad, navegador | En la compuerta |
| Integración | El almacén de datos de desarrollo: el esquema aplicado, reglas de denegación, aislamiento entre clientes, invariantes y condiciones de carrera mediante consultas reales | Identidad (un sustituto detrás de la misma costura) | En la compuerta |
| Catálogo del esquema | Cada relación y función, enumeradas para que los objetos futuros queden cubiertos | Identidad, fixtures | En la compuerta |
| Navegador, público | Un navegador real con perfil de teléfono contra los datos de desarrollo; el recorrido anónimo | Identidad de miembro | En la compuerta |
| Navegador, autenticado | Identidad de desarrollo real y sesiones reales, una cuenta por rol | Correo | Compuerta local |
| Visual | Un conjunto acotado de capturas de la versión, más un barrido completo si se pide | Identidad donde una captura no inicia sesión | Fuera de la compuerta, a propósito |
| Automatizaciones en vivo | El modelo real con las herramientas de cada automatización | Nada | Fuera de la compuerta: cuesta dinero |
| Smoke | Una dirección desplegada, sin escrituras | Nada | Después de cada deploy, al final |

Para un producto con dos mitades (un back end y un cliente, o un anfitrión y la herramienta de un tercero que maneja), los defectos que requieren que ambas mitades sean reales, o un reinicio a mitad de un recorrido, son invisibles cuando cada suite simula el otro lado. Construye un arnés con ambas reales que pueda matar un proceso a mitad de un recorrido, más una suite de compatibilidad que demuestre que un cliente viejo funciona contra el nuevo back end.

## La compuerta

- Ejecuta la compuerta local completa al final de la fase y antes de cada paso similar a un deploy: verificaciones de tipos, pruebas unitarias y de integración, pruebas públicas de navegador, luego pruebas autenticadas de navegador, según aplique. Compara el script real con este contrato: un script en verde puede omitir una suite. El dueño decide cualquier compuerta más angosta; registra en el plan la elección, el motivo y el disparador de revisión.
- Las corridas visuales, en vivo y de smoke están fuera de la compuerta a propósito. Nunca omitas una brecha en silencio: nombra cada suite que no se ejecutó en cada vista previa y mensaje de go, con el motivo y qué la devuelve ("Pasaron las unitarias y de integración; la suite autenticada no se ejecutó porque el entorno de pruebas no está configurado").
- Al final de una etapa ejecuta las pruebas nuevas y las tocadas y las pruebas extremo a extremo de los recorridos modificados; reserva la compuerta completa para las fases. Una compuerta de un par de minutos puede correr con cada pieza.

## Las pruebas y los documentos son parte del cambio

- **Un arreglo de bug llega con una prueba de regresión ejecutada contra el comportamiento roto.** Debe fallar antes del arreglo y pasar después; ejecuta la mitad que falla. Si pasa sin el arreglo, el bug no era lo que decía el hallazgo: revierte el arreglo y conserva la aserción.
- Otros cambios de comportamiento llegan con las pruebas que deben, colocadas en el arnés cuya columna "corre" corresponda; di cuál en el resumen.
- Cuando una regla debe cumplirse para toda entrada, pruébala como una propiedad con un número acotado de corridas y conserva cada contraejemplo como prueba de regresión. Cuando una reescritura no debe cambiar el comportamiento, ejecuta el viejo y el nuevo sobre las mismas entradas generadas y lista las diferencias aprobadas; nunca uses datos de producción.
- Cada etapa incorpora pruebas extremo a extremo de los recorridos que agrega o cambia; un script desechable no deja una verificación duradera, y una sesión simulada prueba reglas de datos, no el recorrido con sesión iniciada.
- El constructor ejecuta sus pruebas antes de entregar. Una prueba que se cambió para que pase se nombra con su motivo. El coordinador vuelve a ejecutar las pruebas tocadas al final de la etapa y la compuerta completa al final de la fase.
- Cada cambio actualiza las líneas de documentos que volvió falsas; si un documento no coincide con código que no cambiaste, dilo y deja que el dueño decida qué lado se mueve.

## Cuando un arreglo no funciona

Después de dos arreglos que pasan sus verificaciones y dejan igual el síntoma reportado, detente. El modelo del problema está equivocado. Escribe las explicaciones que siguen en pie, consigue una observación que las distinga (una captura de pantalla, una línea de log de la corrida de la persona, una pregunta de un minuto) y primero confirma que la persona está ejecutando tu compilación. Reproduce el síntoma original antes del siguiente arreglo y conserva esa reproducción como la prueba de regresión.

## Pruebas de frontera para funcionalidades que tocan datos

Cada ruta de datos rechaza el acceso entre clientes; las acciones de una sola vez rechazan repeticiones y las cuotas se sostienen bajo una condición de carrera; el contenido no confiable muestra el marcado hostil como texto; el trabajo repetible corre dos veces y actúa una; los tokens con alcance hacen solo lo que su alcance permite; cada página se renderiza una vez por rol, con el identificador de un cliente ajeno y sin sesión, como lo dice su fila de permisos; cada nueva función de datos se ejecuta de principio a fin una vez contra el esquema aplicado; eliminar la cuenta de un cliente con todos sus datos se prueba como una sola prueba.

## Reportar una corrida

- Lee cada código de salida del log, nunca la notificación: un wrapper puede reportar éxito mientras falló el comando interno. La compuerta es el código de salida, no los conteos impresos.
- Un reporte heredado es una afirmación; vuelve a ejecutar la compuerta antes de repetir un conteo.
- Copia los artefactos de falla de una corrida en rojo antes de volver a ejecutar, ya que el runner puede borrarlos.
- Una corrida en verde que es inestable no es un pase. Registra tanto la corrida en rojo como la corrida en verde posterior. Una prueba inestable va al backlog en su primera aparición y toca arreglarla en la segunda. Nunca la cures con un sleep, un reintento hasta que pase o un skip. Una falla cuya duración es igual a su presupuesto de tiempo es un bloqueo (hang) mientras no se demuestre lo contrario.
- El mapa de cobertura lo escribe quien ejecutó la compuerta y nadie más.

## Reglas que más se pasan por alto

- Un fallback en una prueba es un bug disfrazado: afirma el único camino verdadero.
- Una fijación no debe pasar contra una rama muerta: afirma la condición completa y mírala fallar bajo mutación.
- Una nueva precondición (algo que una persona debe hacer antes de que el producto arranque) rompe arneses que el pipeline alojado no ejecuta: siémbrala en todas partes y ejecuta esas suites antes de la versión.
- Prueba el inicio de sesión como lo encuentra un usuario nuevo, sin credenciales guardadas en la máquina.
- Un servidor reutilizado puede ser una compilación anterior a tu cambio; cuando una aserción no coincide con el código fuente que acabas de editar, revisa qué está respondiendo.
- La configuración local del desarrollador es un valor por defecto del arnés: fija cada ajuste opcional de cuyo valor depende el sentido de una suite.
- Una aserción sobre la estructura del documento no puede ver un diseño; las afirmaciones de diseño requieren geometría y una persona mirando.
- Una verificación que cubre una clase nombra quién puede llegar al estado.
- Nada más toca los datos de la compuerta mientras corre: ejecuta las suites de navegador una a la vez y mantén los trabajadores en segundo plano y las sesiones paralelas lejos de las cuentas de prueba.
- Nunca pruebes contra datos o credenciales de producción; solo el smoke sin escrituras toca producción.
- Una suite fuera de la compuerta se pudre en silencio; actualiza las specs visuales en la misma etapa que la pantalla.
- Los archivos generados pueden llegar reescritos por la herramienta que los escribió (sustitución del shell dentro de mensajes de commit); genera con la menor cantidad de capas y lee los bytes producidos.

## Cómo saber que funcionó

- Tu propia corrida cubrió las pruebas tocadas, o la compuerta completa al final de la fase, y leíste su código de salida.
- Cada prueba nueva está en el arnés cuya columna "corre" dice dónde corre, y el mensaje de go nombra cada suite que no se ejecutó.
- Cada arreglo de bug tiene una prueba de regresión que se demostró que falla antes del arreglo.
- El mapa de cobertura se actualizó a partir de la corrida completa de la compuerta, incluidas las corridas en rojo junto a sus repeticiones en verde.
