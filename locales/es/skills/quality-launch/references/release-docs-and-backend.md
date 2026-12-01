# Documentos de la versión, control de pendientes y el back end primero

Propósito: la pasada de documentos, el barrido del backlog y el orden de back end primero que completan una versión de varios artefactos una vez terminado el candidato.

Úsalo cuando: ejecutas los pasos 5 a 7 del registro de una versión, o un cliente necesita comportamiento nuevo de su back end. El registro, quién decide y las verificaciones del candidato están en `references/release-runbook.md`.

## B. Documentos y control de pendientes: una pasada, luego una revisión

5. **Verificación de documentos desactualizados en cada documento de cara a la versión:** README, texto de la ficha, instrucciones del asistente, documento de arquitectura, documento de pruebas, la descripción y los metadatos del paquete. Cuando la versión cambia un estado que todos los documentos describen (ya existe producción, un servicio se movió, una capacidad entró en vivo), busca en todos ellos las frases del estado anterior y corrígelas en una sola pasada, no línea por línea conforme los revisores las señalan.
   - Una ficha generada se regenera, nunca se edita a mano, y una prueba mantiene el archivo versionado igual a la salida del generador.
   - Relee el texto de marketing público contra lo que se entrega antes de cada promoción a producción; en una página de precios una promesa desfasada es peor que un ticket de soporte.
   - Luego ejecuta una ronda independiente de documentos con una sola pregunta: ¿qué frases afirman un comportamiento que el producto no tiene? Nombra el rango, di que es solo documentación, excluye la prosa que habrías escrito distinto y las omisiones que no engañan. Una reescritura hereda las afirmaciones que no examina.
6. **Sección del changelog y versión**, concisas.
7. **Barrido del backlog: cierra cada entrada que la versión resolvió.** Tacha el encabezado con la versión en que se entregó, di qué se entregó y dónde vive, conserva el diagnóstico original debajo y nunca borres la entrada. Verifica sus premisas, no solo su estado; una premisa desactualizada lleva al siguiente lector a planear contra un mundo que ya no existe. Mejor: cierra la entrada en el cambio que la corrige, y deja que el barrido sea el respaldo. Una entrada cuyo disparador de revisión activa esta versión se atiende o se reprograma con un disparador nuevo y la razón; un disparador que queda activo es un aplazamiento que nadie decidió.

## C. El back end primero, siempre que el cliente necesite algo nuevo de él

- **Un cliente que depende de comportamiento nuevo del back end no se publica hasta que ese back end esté en producción.** Un back end anterior a un mensaje nuevo lo descarta en silencio: sin error, los datos simplemente nunca llegan.
- **Cada versión del back end sigue siendo utilizable por el último cliente publicado.** Los cambios de protocolo son aditivos; el cliente condiciona una nueva función a haber recibido lo que la alimenta (detección de capacidades), nunca a un número de versión, y se degrada en lugar de mostrar un control que el otro lado no puede atender. No subas la versión del protocolo para proteger un orden que controlas: ordena la versión, no rompas el contrato. Una suite de compatibilidad con fixtures congelados lo sostiene (`references/test-harness-layout.md`).
- **El orden:** compuerta del back end, deploy de desarrollo, smoke test, promoción a producción, todo runtime que el push no compila puesto al día (una flota, un host a la vez), smoke test de producción, pruebas de versión del cliente, etiqueta y publicación del cliente. Registra el id de versión de cada repositorio junto con cualquier resultado entre repositorios.
- **Promueve por fast-forward, nunca mediante el merge de una solicitud de merge.** Un commit de merge en la línea de versión rompe la regla de fast-forward, y la siguiente promoción ya no puede hacer fast-forward.
- **Cuando dos repositorios comparten un archivo de contrato, mantenlo idéntico byte a byte** y fija su versión con una prueba en cada uno. Todo cambio de contrato sube la versión y necesita el acuerdo explícito de cada lado antes de que empiecen las compilaciones. Sondea el parser de cada cliente publicado antes de ampliar una respuesta; si un cliente la rechazaría, entrega primero la tolerancia del cliente.
- **Un smoke test sin autenticación no puede ver la ruta autenticada.** Tras un deploy que toca el inicio de sesión, las sesiones, la propiedad, los derechos de uso o la admisión de conexiones, ejecuta también el canario autenticado con credenciales de canario dedicadas. Un entorno de desarrollo en otra instancia de identidad no es evidencia sobre el inicio de sesión de producción; dilo.

## Cómo saber que funcionó

- Cada documento de cara a la versión se buscó por frases del estado anterior y se ejecutó una ronda independiente de documentos.
- El back end que lleva el comportamiento nuevo está en producción antes de publicar cualquier cliente que dependa de él.
- Cada entrada del backlog que la versión resolvió está tachada con su versión.
