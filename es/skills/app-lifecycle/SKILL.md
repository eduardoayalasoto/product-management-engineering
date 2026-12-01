---
name: app-lifecycle
description: "Úsala cuando un producto construido con IA va camino a producción o ya está en producción: 'en qué etapa estamos', 'qué sigue', 'configura producción', agregar una variable o un secreto, una migración que se encuentra con código en ejecución, configuración de inicio de sesión o de base de datos, correo transaccional, backups, una llave filtrada o el retiro de un componente. Define las etapas desde la idea hasta el producto en vivo, cada una con su criterio de terminado, las reglas para separar ambientes y las referencias de preparación para producción de datos, identidad y correo, además del ciclo de vida continuo después del lanzamiento."
---

# Ciclo de vida de la app

Un producto llega a producción por etapas, y cada etapa se cierra con evidencia, no con una línea de estatus. Esta skill da las etapas, las reglas que se cumplen en todas ellas y las referencias de las partes que duelen cuando se hacen tarde: ambientes, datos, identidad y correo. Los mecanismos son neutrales respecto a proveedores; conserva el principio y cambia por tu propio hosting, base de datos y proveedor de identidad.

## Qué manda, en orden

1. **El dueño decide qué es el producto.** El dueño elige entre opciones, aprueba el diseño y los textos legales, y da el visto bueno para un release. El agente propone, construye y aporta evidencia.
2. **Sigue el plan del producto.** Estas etapas son valores por defecto que un plan puede fusionar, dividir o reordenar. Solo el dueño omite o pospone una, y el plan registra la decisión y qué la reactiva. El diseño va antes de cualquier pantalla de la app, y la puerta de entrada nunca se mueve detrás de más fases de funcionalidades.
3. **Lee cada etapa a través de las instrucciones propias del producto**, sobre todo su forma declarada (más abajo).
4. **Usa estos valores por defecto y las referencias hasta que un disparador registrado reabra una decisión.**

## Encuentra la etapa en la que estás

Empieza por la primera etapa cuyo criterio de terminado no se cumple.

| # | Etapa | Terminada cuando |
|---|---|---|
| 0 | Brief (opcional) | El dueño reconoce el producto en una sección breve del producto; las preguntas abiertas son entradas abiertas en el registro de decisiones |
| 1 | Opciones de pantalla (opcional) | Cada decisión que cubren las opciones tiene una elección |
| 2 | Diseño | El dueño aprueba los artboards; todo valor crudo vive en design tokens |
| 3 | Pantallas con datos de muestra | Los datos de muestra llenan cada pantalla detrás de las costuras (seams) que usará el sistema real; existen las pantallas de la puerta de entrada; las verificaciones pasan; el dueño recorrió cada estado en ancho de teléfono y de escritorio |
| 4 | Configuración | La app arranca con llaves de desarrollo: instancia de identidad de desarrollo, base de datos de desarrollo, inicio de sesión de prueba listo |
| 5 | Primera rebanada real | Dos miembros de workspaces distintos no pueden ver los datos del otro; cada recorrido tiene una prueba de extremo a extremo; los documentos centrales describen la rebanada |
| 6 | Prueba en navegador | Cada fila de la matriz de permisos se ejerce con un miembro real de ese rol, un miembro de otro workspace y un visitante sin sesión; el dueño leyó la matriz |
| 7 | Publicación | El primer deploy con su ambiente; la ruta de salud reporta la base de datos; la URL no se comparte todavía con nadie |
| 8 | Puerta de entrada, roles y planes | Un desconocido podría registrarse y ver páginas legales verdaderas aprobadas por el dueño; toda capacidad se deriva de un solo módulo de planes |
| 9 | Salida a producción | Ver la evidencia de salida a producción más abajo |
| 10 | Cada release posterior | La lista de verificación del release, una revisión independiente y las verificaciones posteriores a la promoción pasan (`/pm:quality-launch`) |
| 11 | Lo que sigue | El agente propone la siguiente capacidad cuando se dispara su criterio; una vez que la gente usa el producto, el discovery corre de nuevo sobre lo que hicieron (`/pm:discovery`) |

**Evidencia de salida a producción.** La dirección de producción sirve el commit revisado; cada runtime junto a la app corre el build de producción con las llaves de producción; la ruta de salud responde; las páginas servidas llevan la llave de producción del proveedor de identidad; un desconocido puede registrarse desde un teléfono con el consentimiento legal visible y esa cuenta se lee de vuelta en la instancia de identidad y la base de datos de producción; cada token pertenece a un solo ambiente, tiene alcance acotado y está registrado, y los de duración limitada se revocan; las llaves secretas de configuración se eliminan o se rotan; nada de lo que se vende está sin construir; las páginas legales coinciden con el código y están aprobadas; ningún documento sigue describiendo producción como no construida; el registro de ambientes contiene el mapeo fechado de producción.

Omite las etapas 0 y 1 cuando una propuesta aceptada ya las resolvió. Se omite la parte de una etapa que la forma del producto no tiene; omitir una etapa completa es decisión registrada del dueño. Cuando el estatus del plan falta o está desactualizado, revisa el código, el deploy y el gate: un reporte heredado es una afirmación.

## Ordena el trabajo por lo que verá el dueño

- En un producto nuevo, optimiza el tiempo para aprender: la menor cantidad de tareas clave, pulidas en el camino común, frente a usuarios reales en cuanto funcionen (`/pm:discovery`, `/pm:definition`).
- Pondera el valor visible contra el costo. Las primeras versiones visibles y baratas van pronto: landing page, páginas legales provisionales, precios mostrados, datos de ejemplo. La lógica difícil llega cuando el producto lo vale.
- Planea para los casos que la gente encuentra y declara el resto como supuestos. Construye para un caso raro solo cuando no atenderlo significa perder datos, filtrar un secreto, usar el ambiente equivocado o perder dinero.
- Construye las pantallas de la puerta de entrada junto con las primeras pantallas y hazlas verdaderas antes de más fases de funcionalidades; mientras no exista facturación, no menciones ningún precio.
- Agrupa las etapas en fases que el dueño pueda probar (producto con datos de muestra, primera rebanada real, puerta de entrada y salida a producción), con fronteras en los push que despliegan.

## Lo que se cumple en cada etapa

- **Prueba en vivo una premisa no comprobada antes de construir sobre ella**, en una prueba de unos minutos.
- **Las pruebas y los documentos llegan con el cambio.** Un arreglo llega con una prueba que fallaba antes de él; corrige cada línea de documentación que quedó falsa.
- **Una etapa se cierra con la evidencia del coordinador**, no con la afirmación de un constructor. Las verificaciones de fase (gate completo, verificaciones visuales, revisión de docs, revisión nueva) terminan antes del push de cierre.
- **Las vistas previas nunca bloquean la siguiente fase.** Marca cada fase visible como probada o no por el dueño; solo esperan las decisiones exclusivas del dueño (diseño, opciones, texto legal, visto bueno de release).
- **Recomienda detenerte a usar el producto en cuanto cumpla su tarea clave**, nombrando el costo restante y las preguntas que el uso real resolvería.
- **Revisa cada push que despliega y cada release antes de que llegue a los usuarios**, con sesiones que nunca vieron el build (`/pm:quality-launch`, `/pm:delegation`). Propón auditorías de seguridad y de desempeño sobre los cambios del release; nunca las ejecutes sin que te las pidan.
- **Deja con el coordinador las decisiones de producto, los deploys, las migraciones aplicadas, la configuración del proveedor, los secretos y las credenciales de producción.** Un constructor construye, prueba y corrige (`/pm:delegation`).

## Declara la forma antes de construir

Pon esto en las instrucciones del producto en la etapa de brief; cada etapa posterior lo lee:

- Modelo de workspace: organización (todo workspace es una organización, un usuario individual es una organización de uno) o individual.
- Facturación: a través del proveedor de identidad, o ninguna en un producto gratuito.
- Visitantes anónimos que actúan sin cuenta: sí o no.
- Agentes de IA integrados: ninguno, o el nombre de cada uno, su tarea y las acciones que solo puede proponer (`/pm:ai-in-product`).
- La ruta de inicio de miembros a donde llega el inicio de sesión.

Registra en el registro de decisiones cada valor por defecto reabierto y su disparador (`/pm:records`). Omite solo lo que la forma declarada excluye: sin visitantes anónimos se omite el manejo de tokens anónimos; individual omite las organizaciones y el segundo rol; sin facturación se omiten los límites de plan y todo lo de precios; sin agentes se omite todo lo relativo a agentes.

## El ciclo de vida continuo

Salir a producción inicia la vida del producto; estas son sus obligaciones recurrentes.

- **Cambios.** Todo cambio de esquema es un archivo de migración; toda variable nueva recibe un placeholder, una fila en la documentación y una línea en el esquema. Nombra la ventana entre aplicar una migración y que cada runtime esté en vivo (`references/changes-backups-and-recovery.md`).
- **Actualizaciones.** Fija las versiones de las herramientas y de las skills de agente del proveedor; actualiza a propósito. Fecha lo que una plataforma hizo o exigió.
- **Backups y recuperación.** Declara el punto de recuperación, ensaya una restauración y mantén un runbook para reconstruir desde cero cuando el producto corra más de lo que construye su host.
- **Secretos.** Rota en el orden de revocar al final, mantén el mapa de copias, registra cada evento.
- **Monitoreo.** Tras salir a producción, propón un monitor de disponibilidad, una página de estado y un heartbeat por cada tarea programada (`/pm:measure-operate`).
- **Datos de comportamiento.** Una vez que existe una landing page y la página de privacidad puede prometerlo, propón analítica de producto (`/pm:analytics`).
- **Retiro.** Retirar un componente o el producto tiene sus propios ganchos: elimina lo que prometiste eliminar, revoca tokens, cierra cuentas, archiva registros y luego sigue el procedimiento de fin de vida de `/pm:measure-operate`. Ninguna pantalla ni página legal promete eliminación automática hasta que exista el trabajo que elimina.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/environments-and-secrets.md` | Configuras un ambiente, agregas una variable, rotas una llave, entregas una credencial de proveedor a un agente, apuntas un dominio, antes de salir a producción |
| `references/changes-backups-and-recovery.md` | Escribes una migración que el código desplegado va a encontrar, promueves un release, planeas backups, manejas un incidente o una llave filtrada, escribes un runbook de reconstrucción |
| `references/data-and-database-production.md` | Agregas una tabla, consulta, migración o credencial de base de datos; das acceso a la base a otro runtime; un error de base de datos que no tiene sentido |
| `references/identity-production.md` | Agregas inicio de sesión, organizaciones, roles o facturación; un inicio de sesión que no hace nada o aterriza mal; creas la instancia de identidad de producción |
| `references/transactional-email.md` | Agregas correo de alertas o transaccional, eliges un proveedor, "se envió dos veces" o "nunca llegó" |

## Skills relacionadas

`/pm:start` para ubicar el producto en el ciclo de vida más amplio, `/pm:access-control` para el modelo de acceso que estas referencias hacen cumplir, `/pm:legal-privacy` para páginas legales y consentimiento, `/pm:ui-design` para las etapas de diseño, `/pm:quality-launch` para el gate de release, `/pm:measure-operate` para monitoreo y fin de vida, `/pm:records` para el plan y el registro de decisiones, `/pm:delegation` para los límites de los constructores.

## Cómo saber que funcionó

- El agente puede nombrar la etapa actual y su evidencia de cierre faltante a partir del código, el deploy y el gate, en lugar de una línea de estatus.
- Nada de lo construido pertenece a una etapa posterior a la que nombra el plan.
- El desarrollo nunca alcanza los datos de producción, y cada variable que lee el código tiene un lugar registrado en cada ambiente.
