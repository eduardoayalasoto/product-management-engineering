# El modelo de acceso

Propósito: las reglas completas detrás del modelo de una página de `SKILL.md`, cada una con su razón.
Úsalo cuando: agregas inicio de sesión, un workspace, un rol, un permiso, un límite de plan o cualquier ruta que toque datos.

## Workspaces y las dos formas

Todo pertenece a un workspace, y el producto declara qué es un workspace antes de la primera migración. Cada tabla de dominio cuelga de un workspace o de algo que cuelga de uno.

- **Forma organización (la predeterminada).** Un workspace es una organización, y un usuario individual es una organización de uno. Los roles viven dentro de ella. Razón: un solo tipo de workspace, un solo conjunto de roles, un solo lugar de facturación. Costo: un paso de incorporación antes de la app; el inicio de sesión automatizado de las pruebas debe pasarlo.
- **Forma individual.** Un workspace es un usuario. Sin organizaciones, sin un segundo rol, sin administración de organizaciones. La matriz tiene un solo actor miembro, y las acciones se siguen condicionando con cadenas de permiso.
- **Nada referencia los ids del proveedor de identidad salvo la tabla de workspaces**, más una tabla de miembros cuando el producto registra autoría (quién escribió una nota, quién etiquetó una fila). Esa tabla guarda solo el workspace, el id de usuario del proveedor y el id de miembro propio del producto, se crea en la primera escritura del miembro, nunca se lee para autorizar y nunca es una copia de un nombre, correo o rol. Las columnas de autor la referencian. Así, un cambio de proveedor es una migración de una o dos tablas, y un producto de forma individual conserva un camino hacia las organizaciones.
- **Crea el workspace individual de forma idempotente** al verlo por primera vez, desde la única costura de sesión, y prueba que las primeras llamadas concurrentes dejan exactamente una fila.

## Dos credenciales, nunca mezcladas

- **Una sesión de miembro prueba la membresía de un workspace.** Se verifica en el servidor en cada solicitud, nunca se decodifica para confiar en ella. Las pruebas reemplazan el verificador detrás de una sola costura.
- **Un token anónimo prueba "el mismo visitante de antes", nada más.** Aleatorio, imposible de adivinar, una fila por token, con el hash almacenado. Lo emite en la primera acción un manejador de ruta.
  - Dentro del frame incrustado de otro producto no se envía una cookie por defecto: dale a la superficie incrustada su propia cookie, con su propio nombre, atributos de sitio cruzado y política de enmarcado, y confirma con una segunda solicitud que volvió.
  - Firmar la cookie con un secreto del servidor es una decisión de tiempo de compilación; rotar ese secreto convierte a cada visitante en un visitante nuevo (las filas viejas quedan huérfanas, no perdidas).
- **Las rutas de miembro nunca confían en el token anónimo; las rutas públicas nunca leen claims de sesión; ninguna ruta lleva ambos.** Cualquier otra cookie propia se lista en el documento de permisos con sus atributos y con la declaración de que no lleva ningún identificador.

## El código determinista decide lo riesgoso o difícil de deshacer

Una pantalla, un cliente, un prompt o un modelo pueden proponer una acción. Cuando cruza una frontera de confianza o no se puede retirar (autorización, dinero, envíos, borrados, cambios en los registros de alguien), decide el código determinista del servidor.

- La aplicación crece con el riesgo: redactar un correo que la persona revisa puede apoyarse en el criterio; enviarlo, no.
- Las tres funciones y las restricciones de la base de datos son esta regla aplicada; se enuncia en general para cubrir lo que ninguna nombra.
- Los agentes incorporados son el caso para el que se escribió: una herramienta toma su identidad de quien llama en la sesión, nunca de un id que provea el modelo; lo que una herramienta debe rechazar, lo rechaza en código; un historial de conversación enviado por el cliente también es una afirmación (`/pm:ai-in-product`).

## Las tres funciones

Ninguna ruta lee claims crudos. Toda ruta llega a la identidad y a la propiedad mediante tres funciones, nombradas con sus nombres reales en el documento de arquitectura:

1. **Resolver la cosa** a partir de la dirección: devuelve la cosa y su workspace dueño. Las rutas públicas empiezan aquí.
2. **Exigir al visitante** (solo con un público anónimo): devuelve la fila del visitante después de que un token válido regresa en una cookie. El bootstrap solo emite la cookie; no admite a nadie, no crea ninguna fila y no completa ninguna acción.
3. **Exigir acceso al workspace** para un permiso: lanza un error salvo que quien llama tenga ese permiso en ese workspace. En la forma individual, quien llama tiene todos los permisos por ser el usuario del workspace, y el permiso se verifica de todos modos, de modo que un segundo actor encuentre después una compuerta.

Orden en toda solicitud protegida: resolver la cosa, encontrar su workspace, verificar el permiso ahí y luego actuar.

## La organización activa no es el dueño

El claim de organización activa dice dónde actúa quien llama, nunca de quién es lo que pidió. Resuelve a partir de la dirección, encuentra el workspace, verifica la membresía y responde a un extraño con el mismo "no encontrado" que a un id inexistente.

## Permisos, roles y lo que dice una pantalla

- **Los permisos son cadenas; los roles se mapean a ellos; verifica permisos, no roles.** El mapa vive en un solo módulo. Los roles del proveedor de identidad no contienen nada más allá de ese mapa.
- **Las pantallas leen booleanos derivados de permisos, uno por permiso, nunca nombres de rol.**
- **Un control se condiciona con el mismo permiso que verifica su acción**, no con uno vecino que hoy tienen los mismos roles; la coincidencia de hoy se vuelve el hueco de mañana cuando un rol gana solo al vecino.
- **Lo que dice una pantalla también está condicionado.** Un control que quien mira no puede ver es una laguna; una oración que lo promete es una mentira sobre la que actuará. Afírmalo como una capacidad ("ningún estado le ofrece a quien llama algo que sus permisos le niegan"), no estado por estado: el defecto vive en el estado que nadie listó.
- **Un permiso que existe pero nadie tiene** va en la sección "aún no implementado", no en la matriz.
- **La administración de organizaciones usa las pantallas propias del proveedor de identidad**; lo que les falta entra como una página personalizada cuyas acciones vuelven a resolver a quien llama y a verificar el permiso.

## Las invariantes son restricciones de la base de datos

Las verificaciones de la aplicación son una carrera; la base de datos es donde una garantía se sostiene bajo concurrencia.

- Una acción de una vez por visitante es una llave primaria.
- Una cuota se verifica dentro de la transacción que crea: el servidor pasa la cuota como parámetro obligatorio a una función que bloquea la fila del workspace dueño, cuenta y lanza un error con nombre al llegar al límite.
- Una cuota ausente es un error, nunca un entitlement (el parámetro por defecto es null y se rechaza null).
- Un límite de uno puede ser un índice único; un límite de N necesita una verificación de conteo con la fila dueña bloqueada, y entonces toda escritura debe pasar por la función (una actualización directa la eludiría; dilo en el documento de arquitectura).
- Declara el orden de bloqueo dondequiera que haya más de un bloqueo.
- Demuéstralo bajo concurrencia: diez creaciones simultáneas contra un límite de uno dejan un solo ganador.
- La seguridad a nivel de fila es un respaldo, nunca el aislamiento; el aislamiento son las tres funciones.

## Ids, respuestas de no encontrado y lecturas públicas

- Los ids en las direcciones no se pueden adivinar; "no encontrado" y "no es tuyo" devuelven la misma respuesta.
- Las páginas a las que se llega con un id imposible de adivinar se excluyen de la indexación de buscadores, llevan una vista previa neutra y se mantienen fuera de los sitemaps.
- Una lectura pública devuelve una lista de permitidos, nunca una fila; nada de lo que un miembro escribió para miembros llega a una superficie pública.
- La ruta de salud devuelve un conteo, nunca una fila.
- Toda página y acción protegida verifica por sí misma; el middleware adjunta la sesión y no protege nada por ruta, y una verificación solo en el layout no es una verificación.
- La puerta de entrada no lee ninguna sesión: es igual para todos y nunca redirige a un visitante con sesión iniciada; el inicio del miembro es su propia ruta.

## Cómo saber que funcionó

- Cada regla de arriba corresponde a una oración en el documento de permisos y a una prueba o restricción que la sostiene.
- Una búsqueda de lecturas de claims crudos en el código de las rutas no encuentra ninguna fuera de las tres funciones.
- Una prueba de carrera contra una cuota de uno deja exactamente un ganador.
