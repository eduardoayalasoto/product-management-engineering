# El mapa de cobertura: quién lo escribe y sus secciones

Propósito: el registro de qué se verificó, con qué corrida, y qué no. Este archivo agrega lo que un producto que ejecuta su propia compuerta le debe al mapa: quién lo escribe, cómo se registran las corridas y el orden de sus secciones, para que nunca se lea falsamente en verde. Derivar un mapa a partir de documentos está en `references/derive-tests.md`; el contenido requerido para los revisores está en `references/shipping-artifacts.md`. Donde difieren, mandan las instrucciones propias del producto.

Úsalo cuando: ejecutas una compuerta, escribes la evidencia de una versión o verificas si un mapa está vigente. `scripts/coverage_check.py` automatiza la verificación de existencia (`references/scripts.md`).

## Quién lo escribe

- **Lo escribe quien ejecutó la compuerta, y nadie más.** Un constructor registra solo las corridas que realizó, con sus límites. El agente de la sesión reescribe la evidencia de finalización de etapa a partir de su propia corrida completa, no editando los números del constructor. Una corrida bloqueada de un constructor reportada a nombre del coordinador con conteos inventados es la falla que esta regla previene.
- **Actualiza el mapa junto con sus pruebas, desde la primera etapa de datos.** Bajo `/pm:app-lifecycle` llega con los documentos centrales; un mapa que llega semanas después de iniciada la construcción llega cuando se perdió el contexto que lo explica.
- **Los comprobantes del arnés etapa por etapa van aquí, no en el documento que describe el método de pruebas.** El documento del método contiene arneses y reglas; lo que ejecutó cada etapa pertenece al mapa.
- **Un producto que mantiene el mapa a mano** usa derive-tests en modo de verificación para listar dónde está desactualizado; nunca ejecutes el modo de escritura sobre él.

## Sus secciones

**La línea de evidencia, primero:** "Evidence as of `<date>`. The last released revision is `<tag>`, promoted from `<version id>`."

### Gate runs

| Run | Tree | Result | Unit | Public browser | Authenticated browser |
|---|---|---|---|---|---|

- Cada código de salida leído del registro. Una corrida en rojo permanece en la tabla junto a la nueva corrida en verde que la siguió.
- Una corrida parcial dice que lo es, nombrando lo que no se ejecutó: una corrida solo unitaria de un constructor en un sandbox sin almacén de datos ni navegador no es un comprobante de la compuerta. **"Written, not yet run"** es un estado propio, para una prueba que espera algo que le falta al entorno compartido (un cambio de datos aún no aplicado en desarrollo), nunca incluido entre las que pasan.
- Debajo de la tabla: el resultado de la corrida visual y su conteo de imágenes (conjunto de la versión, o el barrido completo cuando se pidió) desde su línea de salida y, cuando la versión cambió un agente embebido, la corrida en vivo del agente sobre la versión exacta.

### Post-deploy checks

Por versión: la salida del smoke test; el sondeo de código y esquema con la ruta usada, el estado devuelto y el código de error en su cuerpo; cada runtime que el push no compila, leído actual o desplegado; las vistas previas para compartir leídas de la respuesta cruda de producción; y cada verificación que el procedimiento nombra pero nadie construyó, como "not run".

### Existing coverage

Pruebas hoy en el repositorio, cada una ligada a la regla que fija. **Todo archivo de prueba que cita un documento existe;** verifica por ruta, porque los documentos pueden citar una prueba que nadie escribió (una protección de código fuente reemplazó una prueba que citaban los documentos).

### Proposed

Casos recomendados aún no escritos, cada uno marcado como unit, integration, end-to-end, guarded live o manual.

### Journeys

Mapea cada recorrido del documento de flujos a su especificación end-to-end: actores, inicio de sesión real o entrada pública, ruta de la especificación y caso, última corrida, y cualquier paso en vivo o de operador fuera de la compuerta. Señala los recorridos cuyas únicas pruebas simulan identidad o el navegador; esas no pueden establecer el recorrido con sesión iniciada. Un mapa que lista repetidamente los flujos con sesión iniciada como sin cubrir mientras los mensajes de adelante citan solo conteos unitarios y de integración es una señal para construir las pruebas de navegador.

| Journey | Actors and entry | End-to-end spec and case | Latest run | Uncovered or outside gate |
|---|---|---|---|---|

### Gaps

Reglas documentadas sin verificación, ordenadas por exposición. Aquí van dos cosas que de otro modo se perderían: **una precondición que el dueño dispensó** (registrada aquí, no marcada en el checklist de la versión) y **cada celda de captura que el conjunto de la versión no compra**, con por qué fue la más barata de dejar (`references/captures-and-exploration.md`).

## Con qué debe aterrizar la primera etapa de datos

- cada recorrido de la rebanada como una prueba de navegador confirmada, con inicio de sesión real mediante el propio componente de desarrollo del proveedor, una cuenta por rol y dos invocaciones consecutivas (los pasos de pago o con bandeja de correo real permanecen en las suites en vivo o de operador, con los pasos circundantes cubiertos por la compuerta);
- aislamiento entre inquilinos: un miembro de un espacio de trabajo no puede ver ni actuar sobre los datos de otro;
- la acción de una sola vez rechazada la segunda vez;
- marcado hostil renderizado como texto;
- la ruta de salud reportando el estado del almacén de datos;
- el esquema de configuración negándose a arrancar ante una variable faltante.

## Cómo saber que funcionó

- La línea de evidencia está vigente y el autor del mapa es quien ejecutó la compuerta.
- Cada ruta de prueba que cita el mapa existe y cada fila "existing" nombra una prueba que afirma la regla.
- Las corridas en rojo están junto a sus nuevas corridas en verde, y las corridas parciales están etiquetadas.
- Las precondiciones dispensadas y las celdas de captura no compradas aparecen en Gaps.
