# Artefactos de entrega

Propósito: definir el conjunto pequeño de documentos que hace revisable un producto construido para alguien que nunca lo ha visto, de modo que las auditorías y las pruebas tengan una intención registrada contra la cual comparar.

Úsalo cuando: entregues un producto, lo prepares para una revisión o auditoría, o descubras que nadie puede decir quién puede hacer qué, dónde viven los secretos o qué está probado. Haz ingeniería inversa de ellos con `references/document-app.md`; verifícalos con `references/intended-vs-implemented.md`.

## Ubicaciones y nombres: gana la configuración del proyecto

Los nombres de abajo son valores por defecto. Antes de escribir, busca las convenciones propias del proyecto: sus instrucciones para agentes o colaboradores, una carpeta de documentos existente, documentos existentes que cubran el mismo tema con cualquier nombre, un mapa de cobertura de pruebas existente y una carpeta de reportes. Sigue lo que encuentres, actualiza el equivalente existente en lugar de crear un archivo paralelo y conserva sus convenciones de nombres y fechas. Usa los valores por defecto solo donde no exista nada: documentos en una carpeta de documentación, reportes en una carpeta de reportes. Di cuál de las dos cosas hiciste.

Nunca crees un archivo cuyo nombre difiera de uno existente solo por mayúsculas y minúsculas; en algunos sistemas sobrescribe el existente. No agregues una línea de fecha de "actualizado" si el historial de archivos es la fuente de verdad.

## Organización

Un núcleo pequeño más documentos condicionales. Una capacidad que no existe recibe una línea en el documento de arquitectura ("Sin trabajo programado, por lo tanto sin documento de trabajo programado"), no un archivo vacío. Mantén cada documento corto, con muchas tablas y específico de este sistema: un mapa exacto, no un certificado de buena salud. Los documentos describen lo que está construido ahora; el historial de cambios pertenece a una bitácora o al historial de versiones.

## Documentos centrales

| Documento | Propósito | Contenido requerido |
|---|---|---|
| Arquitectura | Documento raíz: qué es el sistema y cómo se articula | Visión general del producto y supuestos; stack; cómo fluyen la identidad, las sesiones y los claims; fronteras de confianza; lista corta de riesgos conocidos, cada uno ligado a dónde aparece; índice de todos los demás documentos |
| Flujos | Recorridos donde se ejercen permisos y efectos secundarios | Por flujo: actor, precondición, resultado de éxito; secuencia de pasos entre pantalla, servidor, datos, jobs, proveedores, automatizaciones; la verificación de acceso en cada paso protegido y la denegación esperada; cruces de fronteras de confianza; cambios de estado y efectos secundarios (escrituras, mensajes en cola, llamadas salientes). Solo los flujos que tocan permisos, integridad de datos, efectos externos, dinero, privacidad u operaciones |
| Permisos | Quién puede hacer qué y dónde se aplica | Roles y claims; dónde se deriva el alcance; una matriz de recurso por operación por rol; qué almacenes de datos dependen de reglas integradas a nivel de fila y cuáles de verificaciones en código |
| Variables | Configuración y secretos asociados a su riesgo | Tabla: nombre, usado por, alcance (servidor o cliente), fuente, rotación, riesgo; confirmación de que ningún secreto se envía al cliente; checklist previo al lanzamiento |
| Mapa de cobertura | Qué está verificado hoy, qué está propuesto, qué no está cubierto | Tres secciones separadas (existente, propuesta, brechas) para que no pueda leerse falsamente en verde; cada fila: regla, comportamiento esperado incluida la denegación, evidencia, estado (existente, propuesta, ninguna); la compuerta que exige el proyecto. Se produce con `references/derive-tests.md` |

## Documentos condicionales (solo cuando existe la capacidad)

| Documento | Cuándo | Contenido |
|---|---|---|
| Mensajería | El producto envía mensajes automatizados o transaccionales | Ruta de cola a procesador a proveedor; plantillas y sus variables; reintento y backoff; dónde mirar cuando falla un envío |
| Trabajo programado | Existen jobs o tareas en segundo plano | Inventario: job, programación, función, secretos, límites, reintento; cómo se mantiene idempotente cada uno; cómo se autentican las llamadas internas; dónde ver las últimas ejecuciones |
| Vistas previas y descubribilidad | Existen páginas públicas, indexables o dirigidas a bots | Enfoque; tabla de ruta, necesita descubribilidad, solo datos públicos; cómo se sanean los metadatos dinámicos; enrutamiento de bots frente a humanos |
| Automatización | El producto incrusta agentes automatizados, flujos de trabajo, llamadas a herramientas o webhooks | Por automatización, una ficha: disparador, dueño, automática o aprobada; entradas que puede leer; herramientas exactas que puede llamar (la superficie de herramientas es en sí una barandilla dura); qué se orienta por instrucciones frente a qué se aplica en otro lado; contrato de salida y manejo de fallas; qué es de la app frente a qué solo sugiere la automatización; controles (compuertas de aprobación, rastro de auditoría, límites de tasa, reintentos, interruptor de apagado). Se escribe antes de construir la automatización y se actualiza con cada cambio de una herramienta, instrucción o límite. La superficie de mayor riesgo |

## Reglas

- Indexa cada documento producido en el documento de arquitectura.
- Mantén fuera de los documentos del sistema los ejemplos y las plantillas terminadas; describen este sistema, no el método.
- Mantén las instrucciones de operación para las personas o asistentes que trabajan en el sistema separadas de la documentación del sistema; aquellas se derivan de estos documentos.
- Cada cambio actualiza las líneas que volvió falsas; si un documento no coincide con código que no cambiaste, dilo y deja que el dueño decida qué lado se mueve.

## Cómo saber que funcionó

- Un revisor que nunca ha visto el producto puede responder solo con los documentos quién puede hacer qué, dónde vive cada secreto y qué está probado.
- Cada documento coincide con el sistema tal como está construido; los documentos condicionales existen solo donde existe la capacidad, y la ausencia de los demás está registrada en una línea.
- El documento de arquitectura indexa a todos los demás documentos.
- No se creó ningún archivo en una ubicación o con un nombre que entre en conflicto con las convenciones propias del proyecto.
