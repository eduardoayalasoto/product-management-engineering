# Portales de revisión de plataforma

Propósito: cómo prepararse para un portal de revisión de plugins de asistentes, pasarlo y convivir con él.
Úsalo cuando: envías, cambias o respondes a una revisión de un listado en un directorio de plataforma.

## Un portal de revisión de plataforma, en general

- **Identidad:** verifica primero la identidad que publica (individual o empresa); solo los dueños o los miembros con permiso de escritura pueden enviar; algunas regiones o ajustes de residencia bloquean el envío, así que revisa los ajustes del proyecto.
- **Verificación de dominio:** sirve el token exacto que muestra el portal, como texto plano, en la ruta well-known del host del servidor o de un padre elegible.
- **Las direcciones del listado** (privacidad, términos, soporte, sitio) responden 200 e identifican al mismo publicador que el envío.
- **Un solo endpoint universal,** no uno por cada workspace de cliente.
- **Escaneo:** importa el nombre, título, descripción, esquemas, esquemas de seguridad y anotaciones de cada herramienta, y las instrucciones, y envía esa instantánea. "Authorization required" tiene dos causas: que el servidor rechace al escáner (ver `references/anonymous-surface.md`), y que el portal interprete mal un servidor sin inicio de sesión; corrige la causa, no el mensaje.
- **Información de revisión:** ejecuta primero cada caso de prueba contra la cuenta de prueba. Los rechazos citan salidas que no coinciden con el comportamiento esperado o que agregan información que la solicitud no pidió, incluidos identificadores personales. Graba un video contra producción. Escribe notas de versión. Proporciona una cuenta de revisor si hay inicio de sesión.
- **Una revisión a la vez por listado;** para cambiar algo que está en revisión, espera o cancela.
- **Rechazo:** corrige y reenvía, o apela respondiendo con razonamiento e información nueva. Si el listado no admite una actualización, el recurso es un listado nuevo con la misma identidad y dominio.
- **Después de la publicación los metadatos de las herramientas son un contrato versionado,** escaneado a diario. Mantén el servidor compatible con las definiciones vigentes mientras una actualización esté retenida: cambia los esquemas de forma aditiva (un argumento opcional nuevo), agrega una herramienta en lugar de darle otro propósito a una existente. Un despliegue surte efecto de inmediato, antes de cualquier escaneo.

## Cómo saber que funcionó

- Cada caso de prueba se ejecutó contra la cuenta de prueba antes del envío.
- El video de revisión se grabó contra producción.
- Los cambios de esquema desde la publicación fueron aditivos.
