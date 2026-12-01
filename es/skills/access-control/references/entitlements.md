# Entitlements y límites del plan

Propósito: cómo se leen las funcionalidades del plan, cómo se aplican y cómo se mantienen separadas de los roles.
Úsalo cuando: agregas un límite de plan, una funcionalidad de pago, una acción con token de API o anónima que consume un plan, o una cuota.

## Los entitlements vienen de la facturación

- Se leen en el servidor desde el proveedor de facturación; nunca de tus propias tablas ni de un claim del cliente.
- **Condiciona por funcionalidad, no por nombre de plan; ante la duda, falla hacia el plan gratuito.** Una funcionalidad desconocida o renombrada no concede nada. Nombra una funcionalidad por lo que agrega el nivel de pago, de modo que el plan gratuito sea la ausencia de toda funcionalidad.
- **Sin tabla de suscripciones y sin webhook de pago cableado a mano** para la facturación del propio producto.
- **Quien llama sin sesión** (un token de API, la autorización de un agente): lee la suscripción del workspace desde el backend de facturación, analízala de forma estricta, toma las funcionalidades de cada plan de la lista de planes del proveedor por id (no de una copia posiblemente parcial dentro de la suscripción), conserva los elementos activos o cancelados cuyo fin de periodo aún está por delante y trata cualquier error como gratuito.
- **Una acción anónima que consume el plan de un miembro** aplica una cuota estampada en el recurso cuando actúa un miembro, a partir de la sesión verificada de ese miembro; nunca se refresca desde una lectura fallida; una marca ausente concede la cuota gratuita, nunca null. El documento de arquitectura dice cuánto sobrevive la marca de un plan vencido.
- **Un worker en segundo plano que debe enrutar según el plan** puede leer un espejo que la app escribe solo a partir de una lectura verificada, nunca de un plan simulado ni de una lectura fallida. Ningún permiso ni cuota lee el espejo.
- Un producto sin facturación no tiene código de entitlements, tabla de precios ni texto de planes.

## Los roles y los entitlements nunca se tocan

Un rol dice quién puede actuar; una funcionalidad dice cuánto. Una funcionalidad nunca identifica qué miembro puede actuar, y un rol nunca lleva un límite. Condicionar una capacidad a una funcionalidad significa que una tarjeta vencida la quita a mitad de sesión, en el peor momento (por ejemplo, si la moderación dependiera de una funcionalidad de pago, dejaría varadas todas las preguntas pendientes frente a una audiencia en vivo). Vende el tamaño del equipo donde falla de forma segura (un límite de asientos aplicado al invitar). Nunca asocies una funcionalidad a los permisos propios del proveedor de identidad. Déjalo escrito en el documento de permisos aunque parezca obvio: la prosa es lo único que lo protege.

## Cómo saber que funcionó

- Ninguna decisión de permiso o cuota lee un plan de tus propias tablas ni de un claim del cliente.
- Un plan vencido quita un límite, nunca la capacidad de actuar de un miembro.
- Una prueba que no pasa ninguna cuota es rechazada, no se le concede un valor por defecto.
