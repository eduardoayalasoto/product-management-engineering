# Formas de producto: lo que un producto declara primero y lo que cada forma omite

Propósito: cada etapa posterior al brief lee la forma que el producto declara. Las etapas son las mismas para todo producto; una parte de una etapa que la forma no tiene se omite, nunca la etapa.

Úsalo cuando declares la forma en la etapa del brief, antes del setup, o cuando una etapa parezca pedir algo que el producto no tiene.

Declara la forma antes del setup. El modelo de workspace en particular decide cómo se configura el proveedor de identidad y cómo se indexa la tabla de workspaces; un producto no crece hacia él a medias.

## Las declaraciones

- **Modelo de workspace**: organización o individual.
  - **Organización** (por defecto): cada workspace es una organización del proveedor de identidad, incluido el de un usuario solo (una organización de uno que nunca necesita conocer la palabra). Los roles viven dentro de ella. La membresía obligatoria se activa en el setup, antes de la primera migración.
  - **Individual**: la fila del workspace se indexa a un usuario del proveedor de identidad. Sin organizaciones, sin administración de organizaciones, sin segundo rol.
  - En cualquier caso todo pertenece a un workspace, y nada más que la tabla de workspaces referencia el id de organización o de usuario del proveedor (más una tabla de miembros donde se registra la autoría). El producto se indexa por su propia fila, nunca por el id de un proveedor. Eso hace que un cambio de proveedor sea una migración de una o dos tablas y deja a un producto individual un camino hacia las organizaciones cambiando la key de una fila (`/pm:access-control`).
- **Billing**: a través del proveedor de identidad (el valor por defecto; el workspace paga mediante el proveedor) o ninguno, para un producto que el dueño hace gratuito. Los procedimientos de billing están comprobados con planes de organización; el billing en la forma individual (planes de usuario) no está comprobado, así que un producto que cobra adopta la forma de organización hasta que alguien escriba y compruebe esa receta.
- **Público anónimo**: sí o no. Visitantes que actúan sin cuenta, identificados por un token anónimo.
- **Agentes embebidos**: no, o cada agente por nombre, con su trabajo y las acciones que solo puede proponer (el clic de una persona las ejecuta). Su ficha contiene el resto y va antes de su construcción (`/pm:ai-in-product`).
- **Inicio del miembro**: la ruta en la que aterriza el inicio de sesión, como `/dashboard` o el sustantivo propio del producto.

Luego los **valores por defecto reabiertos**: nombra cada elección por defecto (`references/choosing-defaults.md`) que este producto cambia: la elección, el disparador que se activó, qué la reemplaza y la entrada fechada del registro de decisiones que contiene las opciones y el razonamiento. Si no hay ninguna, dilo en una línea.

## Qué omite cada forma

- **Sin público anónimo**: todo usuario inicia sesión. Omite la mitad de token anónimo de la autorización, su variable de secreto de cookie, la mitad anónima del recorrido público en el navegador y la regla de borde de la superficie pública. La superficie pública son la landing y las páginas legales, más precios donde el producto cobra.
- **Modelo de workspace individual**: el workspace es un usuario. Omite organizaciones en el setup, la mitad de organización del harness autenticado, el segundo rol y la administración de organizaciones. La matriz tiene un actor miembro, que aun así tiene permisos con nombre y cada acción sigue verificando uno, de modo que un segundo actor o un paso a organizaciones se encuentra con un gate.
- **Sin billing**: omite los límites de plan y todo entitlement, y no construyas ningún precio (ni tabla, ni página, ni enlace, ni texto de planes en la landing). La landing y las páginas legales siguen aterrizando. Un producto sin billing no tiene código de entitlements.
- **Sin superficie que cambie mientras una persona mira**: omite el feed por polling.
- **Sin agentes embebidos**: omite todo lo relativo a agentes, su host, topes de costo y la prueba con modelo en vivo en el release.
- **Sin superficie pública de escritura**: una regla de flood en el borde en lugar de dos.

## La forma individual, tal como se comprobó

- La fila del workspace se indexa al id de usuario del proveedor y se crea al verlo por primera vez mediante un `ensure_workspace` idempotente: verificar la forma del id, insertar con do-nothing en conflicto y luego seleccionar.
- Se llama desde la única costura de sesión, que exige que las dos lecturas del proveedor sobre el llamador nombren al mismo usuario y lee un correo solo cuando es el principal verificado.
- Una prueba de integración demuestra una sola fila bajo primeras llamadas concurrentes.
- La fila se crea en la primera visita al inicio del miembro, nunca en `/`.
- En el harness autenticado sin organizaciones, cada cuenta de prueba es su propio workspace.
- Aún abierto: el reinicio del workspace no está comprobado y la forma no puede cobrar.

## Qué forma proponer

- Un producto con equipos sigue siendo una organización.
- Un producto individual puede ser cualquiera. Las organizaciones de uno cuestan una pantalla de onboarding frente a la app y un harness que deje a las cuentas de prueba más allá de ella, y compran un tipo de workspace, un conjunto de roles y una pestaña de billing. La forma individual no necesita nada de eso pero aún no puede cobrar.
- Organización es el valor por defecto y se mantiene hasta que la sección del producto declare otra cosa. La elección es del dueño, registrada en el registro de decisiones con opciones reales (`/pm:records`).

## Cómo saber que funcionó

- La sección del producto declara los cinco elementos y los valores por defecto reabiertos (o "None").
- No se hizo trabajo de ninguna etapa para una parte que la forma excluye.
- Solo la tabla de workspaces referencia los ids del proveedor.
