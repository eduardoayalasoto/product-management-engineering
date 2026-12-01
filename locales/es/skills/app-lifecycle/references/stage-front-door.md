# Etapa 8 en detalle: la puerta de entrada, roles y planes

Propósito: hacer que el producto sea seguro para desconocidos: organizaciones y el segundo rol, billing, y la landing pública y las páginas legales, seleccionados según la forma declarada.

Úsalo cuando construyas roles, planes, la landing o las páginas legales. El go-live, los releases y lo que sigue están en `references/stages-go-live-to-next.md`.

## 8. La puerta de entrada, roles y planes

Tres bloques, elegidos según la forma declarada:

| Bloque | Aplica cuando |
|---|---|
| A. Organizaciones y el segundo rol | el modelo de workspace es organización |
| B. Billing: límites de pago y la página de precios | el billing es mediante el proveedor, en la forma de organización; se omite con none |
| C. La puerta de entrada pública: landing y legal | siempre |

El bloque C nunca se mueve detrás de más fases de funciones. Sus pantallas existen desde la etapa 3 con datos de ejemplo; aquí se vuelven verdaderas. Un plan puede dividir la etapa: bloque C primero, bloque B antes del go-live, bloque A cuando el producto lo merezca. El bloque C entonces retira la visualización de precios de ejemplo (página, enlaces, tarjetas de planes, cada precio de ejemplo en el código fuente), y las páginas públicas no nombran ningún precio hasta que el bloque B construya los precios a partir del archivo de billing. Donde el dueño ya opera un producto sobre el mismo stack, parte de su puerta de entrada.

**Terminado cuando**, por bloque. A: los límites de organización y ambos roles se hacen cumplir en el servidor, y las acciones del segundo rol funcionan en cada superficie que muestre su efecto. B: cada límite de plan se hace cumplir bajo concurrencia, cada capacidad se deriva del módulo de planes y quienes visitan sin sesión leen los precios del archivo de billing. C: quienes visitan sin sesión reciben la landing y las páginas legales terminadas, aprobadas por el dueño, en un teléfono, y antes del bloque B ningún precio, ruta o tarjeta de plan; un enlace pegado renderiza una tarjeta de vista previa; nada alcanzado por un id imposible de adivinar es indexable; las pruebas tocadas y nuevas pasan.

**Parte del dueño, primero (bloques A y B).** Algunos ajustes del dashboard cambian en silencio lo que el código puede hacer; hazlos antes de construir.
- Organizaciones antes del billing. Los planes de usuario y los planes de organización viven en pestañas separadas, los slugs se acotan por pestaña y un plan no puede pasar de una a otra. Habilita primero el billing y construirás los planes en la pestaña equivocada dos veces.
- Verifica que la membresía siga siendo obligatoria; desde aquí es estructural, porque la organización en la que está una persona es el workspace que posee sus datos.
- Segundo rol: renombra el rol member por defecto del proveedor como el segundo rol del producto, o conserva el valor por defecto donde el segundo rol es un simple miembro. Deja el rol admin tal cual.
- Nunca definas los permisos propios del proveedor ni ates una feature de billing a uno. Los permisos del producto son cadenas en su propio código mapeadas desde los roles; de lo contrario una suscripción vencida quitaría una capacidad en silencio. Los roles deciden quién puede actuar; las features deciden cuánto.
- Planes: Free más un nivel de pago en la pestaña de organización, incluso antes de cobrar. Free no lleva nada que lea el código; es la ausencia de features de pago. Nombra una feature por lo que añade el nivel de pago, nunca por lo que tiene Free, de modo que un slug mal escrito solo pueda costarle a alguien algo que pagó. Los planes viven en un archivo de billing que aplica la herramienta del proveedor, siendo cada key el slug que lee el código; las features con gate permanecen ocultas en la tabla de precios y las líneas visibles son solo de visualización. Si se construye a mano, un slug se deriva del nombre visible y puede no coincidir con nada, dejando caer en silencio a las cuentas que pagan a Free.
- ¿Debe ser de pago el segundo rol? Condicionar el acto a una feature deja que una tarjeta vencida detenga el acto en el peor momento. Vende el tamaño del equipo como un límite de asientos en el plan, aplicado al momento de invitar sin código.
- Los precios son del dueño, escritos una sola vez en el archivo de billing. El código de la aplicación no tiene ninguno; una prueba unitaria rechaza cualquier literal de moneda en el código fuente.
- La herramienta de línea de comandos del proveedor solo tiene sesión iniciada para el apply de billing y su lectura de verificación, y luego se cierra sesión: su sesión alcanza todas las instancias, producción incluida.
- Una dirección de contacto pública opcional se queda vacía hasta que exista el buzón; cada dato de contacto que prometen las páginas legales debe funcionar antes de compartir la puerta de entrada.

**Hacerlo bien**
- Aplica gates sobre features, nunca sobre nombres de plan o roles. Un llamador sin feature de pago está en Free; una feature faltante o renombrada falla hacia Free. Haz cumplir los límites dentro de la transacción (`/pm:access-control`).
- B: la tabla de precios del proveedor es el checkout, con sesión o sin ella. Sin sesión muestra tarjetas sin botones, así que la página aporta su propio llamado a la acción más un breve resumen renderizado en el servidor que lee el módulo de planes.
- La landing es igual para todo visitante y no lee ninguna sesión. Enfócate en los miembros que operan el producto: para quién es, beneficio principal, jobs y dolores, antes y después, objeciones prácticas. Investiga productos comparables pero no nombres a ningún competidor.
- Toda página pública es phone first; afirma el layout (una columna, sin scroll lateral), no solo el DOM. Las páginas públicas comparten una misma navegación.
- Páginas legales: términos y privacidad escritos para las jurisdicciones atendidas (`/pm:legal-privacy`). Parte de las páginas de un producto hermano si existen: conserva el texto estándar de la empresa, reescribe el tratamiento de datos a partir del código de este producto, añade una prueba unitaria que falle cuando el código llegue a un proveedor que la política no nombra. Solo cookies esenciales. Cada oración coincide con lo que el código hace hoy; nombra una herramienta de analytics solo en el cambio que añade su etiqueta. Tras el lanzamiento, activa la casilla de consentimiento legal del proveedor con las URL de las páginas.
- Vende solo lo que funciona: una lista de lanzamiento leída en cada página de venta, los ítems no construidos mostrados como próximamente, prueba independiente aprobada antes del billing o la promoción (`/pm:quality-launch`).
- Búsqueda y compartición: base de metadata absoluta, título y descripción por página, canonical por página indexada, una imagen de vista previa basada en archivo por segmento, la tarjeta afirmada sobre la respuesta cruda. Mantén los recursos con id imposible de adivinar fuera del archivo robots y del sitemap.
- Usa modos de prueba para usuarios, invitaciones, roles y suscripciones; nunca crees un cobro real.

**Revisa a mano lo que las pruebas no ven.** Que el nivel de pago realmente otorgue más (suscríbete en modo de prueba con la tarjeta de prueba, haz lo de pago en el navegador y por token de API, cancela, verifica que el acceso se mantenga hasta el fin del periodo; un rechazo significa pestaña equivocada o slug que no coincide). La puerta de entrada en un teléfono real. Un enlace pegado en un chat: una tarjeta vacía suele significar que la URL de la aplicación no está definida. Luego vuelve a leer el documento de permisos como en la etapa 6.

## Cómo saber que funcionó

- Ninguna página de cara a desconocidos nombra un precio, herramienta o capacidad que el código no entregue.
- La landing se renderiza igual para todo visitante en un teléfono y un enlace pegado muestra una tarjeta de vista previa.
- Un workspace de prueba suscrito recibe más que uno gratuito y lo pierde solo al fin del periodo.
