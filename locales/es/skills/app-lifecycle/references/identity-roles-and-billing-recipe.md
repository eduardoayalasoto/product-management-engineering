# Identity: organizaciones, roles y el archivo de planes

Propósito: cómo se combinan organizaciones, roles, planes y features con un proveedor de identidad alojado que tiene billing. Un rol dice quién puede actuar y una feature dice cuánto, y las dos nunca se tocan (`/pm:access-control`). Extiende `references/identity-production.md`; el código, las pruebas y las verificaciones continúan en `references/identity-billing-in-code-and-tests.md` y `references/identity-billing-checks-and-gotchas.md`.

Úsalo cuando configures organizaciones o roles o construyas el archivo de planes. Se comprobó con planes de organización; la forma individual no está comprobada, así que un producto individual declara billing none hasta que alguien escriba esa receta.

## Organizaciones

En la forma de organización, cada workspace es una organización del proveedor, incluido el de un usuario solo. La membresía obligatoria se activa en la configuración inicial, antes de la primera migración y antes del billing. Costo: cada miembro nuevo se encuentra con la pantalla de elegir organización del proveedor y su sesión queda pendiente (tratada como sin sesión) hasta que la termina; un navegador headless no puede, así que el harness deja a las cuentas de prueba más allá de ella. La organización en la que está una persona es el workspace dueño de sus datos, así que el ajuste es estructural desde la fase que añade roles; verifícalo en lugar de suponerlo. La verificación de feature evalúa la entidad que esté activa, que con membresía obligatoria es siempre la organización, así que la suscripción que paga y el workspace que se limita no pueden discrepar. En la forma individual las organizaciones permanecen apagadas.

## Roles

- Los roles existen solo dentro de una organización. Cada instancia trae un rol admin y uno member. Deja admin tal cual: es lo que recibe quien crea una organización y no se puede eliminar.
- El segundo rol suele ser el rol member por defecto renombrado, key incluida. Un producto cuyo segundo rol es un simple miembro conserva el valor por defecto.
- Los permisos del producto son cadenas en su propio módulo de permisos, mapeadas desde los dos roles. Cualquier otra cadena de rol no otorga nada.
- No definas los permisos del proveedor, y nunca ates una feature a uno. Con billing activo, el proveedor condiciona los permisos por feature, así que una suscripción vencida quitaría una capacidad en silencio (un moderador que pierde el derecho de aprobar dejaría cada pregunta de una sala en vivo pendiente para siempre).
- Para vender el tamaño del equipo usa un límite de asientos en el plan de organización, aplicado al momento de invitar sin código. Nunca vendas un rol como feature.
- Las operaciones de billing propias del proveedor verifican un permiso del sistema ("manage billing") en su tabla de precios, checkout y la pestaña de billing del modal de organización, sin importar lo que diga el mapa de roles de la app. Otórgalo solo al rol admin, en cada instancia. Los permisos del sistema no están en los claims de la sesión, así que la verificación de feature del servidor no puede probarlos; nunca ates una feature a un permiso para imitar uno.
- Registra los roles en la instancia, a qué se mapea cada uno y cuáles tienen manage-billing.

## El modal de organización y las páginas personalizadas

La administración de la organización es el modal del proveedor, nunca una página que construyas; su pestaña de miembros invita con cualquier rol que defina la instancia. Lo que le falta entra como una página personalizada dentro de él, cuyos datos se mueven solo mediante acciones de servidor que vuelven a resolver al llamador y vuelven a verificar el permiso. Haz coincidir el layout de una página personalizada con el de las páginas integradas: compón el kit dentro del layout del proveedor, vuelve a medir las páginas integradas en cada ancho de captura (tamaño y peso del título, líneas divisorias, columna de etiquetas, el breakpoint donde las secciones se apilan y la navegación se colapsa), usa el token divisor del kit si la línea es demasiado tenue en modo oscuro, y captura cada página personalizada junto a una integrada. Un diálogo tuyo dentro del modal comparte su teclado; consulta `references/choosing-defaults.md`.

## Billing, solo cuando el producto cobra

El billing corre únicamente a través del billing del proveedor: sin webhook de pago, sin tabla de suscripciones, sin precio en el código de la aplicación. El único lugar donde se escribe un precio es el archivo de billing, que la herramienta del proveedor aplica y una prueba lee de vuelta.

**Planes y features: un solo archivo.** Los planes y las features viven en un archivo JSON en el repositorio, se aplican a cada instancia con la herramienta del proveedor y nunca se reconstruyen a mano en el dashboard.
1. Organizaciones activadas, con membresía obligatoria, antes de habilitar el billing.
2. Parte el archivo desde la instancia (un config pull de las keys de billing). El bloque de billing contiene billing de organización habilitado, billing de usuario deshabilitado, un mapa de features y un mapa de planes. La key de una feature es su slug; su nombre es solo una etiqueta. Cada plan tiene un tipo de pagador de organización, precios en centavos (mensual, y anual por mes), visibilidad y su lista de slugs de feature. Free más un plan de pago, ambos para organizaciones, incluso antes de que el producto piense cobrar. Deja el billing de usuario apagado: un plan comprado por una persona pertenece a una persona que no posee datos del workspace.
3. Mantén separados dos tipos de feature. Las features con gate son los slugs que lee el código, una por gate, nombradas por lo que añade el nivel de pago (hasta diez salas abiertas, hasta mil participantes por sala), ocultas en la tabla de precios e incluidas en el token. Free no lleva ninguna: Free es su ausencia, lo que hace que el mapeo falle de forma segura, y una feature nombrada por lo que Free tiene lo invierte. Las features de visualización son las líneas del texto visible de un plan: visibles, fuera del token, leídas por ningún código, para que el texto pueda reformularse sin tocar un slug sobre el que el código aplica un gate.
4. Vista previa y luego aplicar: un config patch con el archivo y una bandera de dry-run, lee lo que enviaría y luego ejecútalo sin la bandera. Producción son los mismos dos comandos con la bandera de instancia de producción. Siempre aplica el patch con el bloque de planes: un patch que llevaba solo features volvió a asociar a Free cada feature no listada.
5. Léelo de vuelta: desarrollo en una prueba; producción, para la que ninguna prueba debe tener una key, al go-live y después de cada patch de producción con un config pull comparado contra el archivo. Registra ambos, fechados: planes, cada slug con gate y lo que desbloquea, y quién aplicó producción. (Un producto salió a producción una vez sin que los slugs de producción se leyeran de vuelta porque su única prueba de lectura rechazaba una key de producción.)

Dos cosas se quedan en el dashboard: conectar la cuenta de pagos de producción (desarrollo usa la pasarela de prueba del proveedor) y otorgar manage-billing. Los precios son del dueño, se cambian en el archivo y se aplican; un precio editado solo en el dashboard hace fallar la lectura de verificación hasta que el archivo coincida.

## Cómo saber que funcionó

- El archivo de billing leído de vuelta desde cada instancia coincide con el repositorio.
- Ninguna feature está atada a un permiso del proveedor.
- Los roles, su mapeo y quién tiene manage-billing están registrados.
