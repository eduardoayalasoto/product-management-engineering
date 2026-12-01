---
name: access-control
description: "Úsala cuando un producto tiene inicio de sesión, roles, una organización o tenant, tokens de API, webhooks, trabajos programados o cualquier pantalla o ruta que toque datos de alguien, o cuando alguien pregunta '¿esto es seguro?' o '¿quién puede ver y hacer qué?'. Ayuda a un product manager a especificar quién puede actuar sobre qué, registrarlo como una matriz de capacidad por actor, mantener aislados los tenants, separar los roles de los límites del plan, nombrar las clases de amenaza que tiene todo producto multi-tenant y verificar todo con pruebas de denegación."
---

# Control de acceso: quién puede hacer qué, y qué nunca debe filtrarse

**Decide quién puede actuar sobre qué, a través de cada frontera entre tenants, antes de que la primera pantalla lea datos.** Esta skill cubre la autorización y las clases de amenaza que tiene todo producto multi-tenant. Conserva el principio y sustituye el mecanismo por el de tu stack; el mecanismo cambia, la regla no.

## Qué manda, en orden

1. **Declara primero la forma del producto.** Qué es un workspace (una organización o un solo usuario), si cobra, si un público anónimo actúa sin cuenta, si el producto incorpora agentes de IA (`/pm:ai-in-product`). Escríbelo en el archivo de entrada del producto (ver `/pm:delegation`, instrucciones del proyecto), donde lo lee cada sesión.
2. **Especifica la intención como una matriz.** Capacidad por actor, con cada celda nombrando la cadena de permiso que la controla. Es lo que una auditoría posterior compara contra el código (`references/permission-docs-and-tests.md`).
3. **Aplica el modelo de abajo** para la propiedad y las credenciales, y la tabla de amenazas para todo lo demás.
4. **Trata el valor por defecto de un proveedor como una sugerencia.** Donde el valor por defecto de un proveedor de inicio de sesión o de base de datos contradiga este modelo, gana el modelo.

## El modelo en una página

Reglas completas y sus razones: `references/model.md`.

1. **Todo pertenece a un workspace, y el producto se apoya en su propia fila.** Solo la tabla de workspaces (y una tabla de autoría, si hace falta) guarda los ids del proveedor de identidad, de modo que cambiar de proveedor sea una migración pequeña.
2. **Dos credenciales, nunca mezcladas.** Una sesión de miembro, verificada en el servidor en cada solicitud. Un token anónimo, solo cuando hay un público anónimo. Las rutas de miembro nunca confían en el token; las rutas públicas nunca leen claims de sesión.
3. **El código determinista decide lo que cruza una frontera de confianza o no se puede deshacer.** Una pantalla, un cliente, un prompt o un modelo pueden proponer; una herramienta, una restricción o el código de orquestación deciden. Una puerta de dos sentidos puede apoyarse en el criterio; una de un solo sentido no.
4. **Tres funciones sostienen el modelo; ninguna ruta lee claims crudos.** Resolver la cosa y su workspace a partir de la dirección; resolver al visitante anónimo; exigir un permiso en ese workspace.
5. **Verifica permisos, no roles.** Los permisos son cadenas; los roles se mapean a ellos. Una pantalla condiciona un control con el mismo permiso que verifica su acción.
6. **Lo que dice una pantalla también está condicionado.** Ningún estado le ofrece a quien llama algo que sus permisos le niegan.
7. **El claim de organización activa dice dónde actúa quien llama, no de quién es lo que pidió.** Resuelve el recurso, encuentra su workspace y luego verifica la membresía.
8. **Los entitlements vienen de la facturación, leídos en el servidor.** Ninguna decisión de permiso o cuota los lee de tus propias tablas ni de un claim del cliente. Condiciona por funcionalidad, no por nombre de plan; ante la duda, falla hacia el plan gratuito.
9. **Los roles y los entitlements nunca se tocan.** Un rol dice quién puede actuar; una funcionalidad dice cuánto. Vende escala, no permiso.
10. **Las invariantes son restricciones de la base de datos, no código de aplicación.** Lo de una sola vez es una llave; una cuota se verifica dentro de la transacción que crea; una cuota ausente es un error.
11. **Los ids en las direcciones no se pueden adivinar, y "no encontrado" y "no es tuyo" devuelven la misma respuesta.**

## Las clases de amenaza

| Clase | La regla |
|---|---|
| Texto no confiable | Texto plano salvo que haga falta texto enriquecido; entonces, un sanitizador del lado del servidor con lista de permitidos. Valida la forma en ambos lados, escapa al renderizar. Verifica el origen de cada mutación. Lee los cuerpos con un solo helper con tope de bytes |
| Abuso e inundaciones | Límites por dirección en el borde, una regla por superficie; presupuestos por actor en la app, respondidos con un retraso para reintentar. Un solo wrapper de cliente para las llamadas rechazadas |
| Acceso entre tenants | Toda consulta acotada por workspace mediante las tres funciones; una prueba entre tenants en cada ruta de datos |
| Tokens filtrados | Prefijo, identificador y hash con llave del secreto; se muestra una sola vez, se compara en tiempo constante, se revoca con una marca de eliminación (tombstone), con scope y propiedad del workspace |
| Base de datos filtrada | Guarda ids y hashes, no identidades; los logs guardan ids, nunca cuerpos |
| Identidad anónima | El token es el visitante; una superficie que necesita una identidad exigible se niega a funcionar sin él y explica por qué |
| Webhooks | Verifica firmas, maneja las repeticiones de forma idempotente, procesa solo los eventos que son tuyos |
| Trabajo programado | Sin endpoint público que lo dispare; cada ejecución es idempotente |
| Secretos | Nunca en el repositorio, una dirección, un log ni un bundle del cliente; una llave filtrada se rota primero |
| Direcciones dadas por el cliente | Solo esquema seguro, resueltas una vez y rechazadas si no son públicas, redirecciones revisadas de nuevo, tiempo y tamaño acotados |
| Secretos del cliente | Cifrados antes de guardarse, atados a su fila, nunca mostrados de vuelta |
| Agentes incorporados | Acotados por herramientas, nunca por prompt; las acciones irreversibles solo se proponen; topes de costo |

Profundidad de cada una: `references/threat-classes.md`; secretos, llamadas salientes y credenciales de clientes: `references/outbound-and-secrets.md`.

## Orden de trabajo

- **El plan que introduce la base de datos nombra la tabla de workspaces, las tres funciones y la primera migración.** Las pantallas construidas antes leen fixtures detrás de las mismas costuras.
- **La primera rebanada real demuestra el aislamiento.** Dos miembros de workspaces distintos no pueden ver los datos del otro; ejecuta las pruebas que apliquen y entrégalas junto con el documento de permisos en el mismo cambio.
- **Revisa de nuevo después de todo cambio de identidad, workspace, ruta o permiso.** El documento de permisos cambia en el mismo cambio.
- **Decide primero si una regla responde "quién" o "cuánto".** Un rol va en el mapa de permisos; una funcionalidad va en el módulo del plan.
- **Audita antes de liberar.** Compara el código contra la matriz (`/pm:quality-launch`).

## Referencias

| Archivo | Contiene | Úsalo cuando |
|---|---|---|
| `references/model.md` | Formas de workspace, credenciales, aplicación determinista, las tres funciones, permisos y pantallas, invariantes, ids | Agregas inicio de sesión, un rol, un permiso, un límite de plan o cualquier ruta de datos |
| `references/entitlements.md` | Cómo se leen y se aplican las funcionalidades del plan, y por qué los roles y los entitlements nunca se tocan | Agregas un límite de plan, una funcionalidad de pago o una cuota |
| `references/threat-classes.md` | Cada clase de amenaza en profundidad, con el mecanismo que hay que buscar | Agregas una superficie pública, una mutación, un token, un webhook, un trabajo o un agente; haces una revisión de seguridad |
| `references/outbound-and-secrets.md` | Secretos propios, consulta de direcciones dadas por el cliente, almacenamiento de credenciales de clientes | Agregas un secreto, una dirección escrita por el cliente o una llave de cliente almacenada |
| `references/permission-docs-and-tests.md` | Qué deben decir los documentos de permisos, arquitectura y flujos; la matriz de pruebas; reglas que nacieron de bugs; lectura de la matriz contra la intención | Escribes o revisas esos documentos o una prueba de denegación |

Relacionadas: `/pm:ai-in-product`, `/pm:product-mcp`, `/pm:legal-privacy` (qué debe nombrar la página de privacidad), `/pm:app-lifecycle`, `/pm:quality-launch`, `/pm:risks`.

## Cómo saber que funcionó

- Un miembro de un workspace, con los ids de otro workspace en la mano, no puede ver ni cambiar sus datos, y una prueba en la compuerta de liberación lo demuestra.
- La matriz tiene una columna para cada actor, incluido un miembro de otro workspace, y cada celda nombra una cadena de permiso.
- Ningún control ni oración en una pantalla ofrece una capacidad que los permisos de quien la ve le niegan.
