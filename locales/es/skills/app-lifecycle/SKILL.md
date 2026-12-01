---
name: app-lifecycle
description: "Úsala cuando un producto construido con IA va camino a producción o ya está en producción: «en qué etapa estamos», «qué sigue», «configura producción», agregar una variable o un secreto, una migración que se encuentra con código en ejecución, configurar el inicio de sesión o la base de datos, correo transaccional, backups, una llave filtrada o retirar un componente. Define las etapas de la idea al producto en vivo, cada una con su criterio de terminado, reglas para entornos separados, referencias de preparación para producción sobre datos, identidad y correo, y el ciclo de vida posterior al lanzamiento."
---

# Ciclo de vida de la app

Un producto llega a producción por etapas, cada una cerrada con evidencia, no con una línea de estado. Esta skill da las etapas, las reglas que se cumplen en cada una y las referencias para las partes que duelen cuando se hacen tarde: entornos, datos, identidad y correo. Los mecanismos son neutrales respecto de los proveedores; sustituye por tu propio hosting, base de datos y proveedor de identidad.

## Qué manda, en orden

1. **El dueño decide qué es el producto.** El dueño elige entre opciones, aprueba el diseño y el texto legal, y da el visto bueno a un release. El agente propone, construye y aporta evidencia.
2. **Sigue el plan del producto.** Estas etapas son valores por defecto que un plan puede fusionar, dividir o reordenar. Solo el dueño omite o aplaza una, y el plan registra la decisión y qué la trae de vuelta. El diseño precede a cualquier pantalla de la app; la puerta de entrada nunca se mueve detrás de más fases de funcionalidades.
3. **Lee cada etapa a través de las instrucciones propias del producto**, sobre todo su forma declarada.
4. **Usa estos valores por defecto hasta que un disparador registrado reabra una elección.**

## Encuentra la etapa en la que estás

Empieza en la primera etapa cuyo criterio de terminado no se cumpla.

| # | Etapa | Terminada cuando |
|---|---|---|
| 0 | Brief (opcional) | El dueño reconoce el producto en una sección de producto corta; las preguntas abiertas son entradas abiertas del registro |
| 1 | Opciones de pantalla (opcional) | Cada decisión que cubren las opciones tiene una elección |
| 2 | Diseño | El dueño aprueba los artboards; cada valor crudo vive en tokens de diseño |
| 3 | Pantallas con datos de muestra | Los datos de muestra llenan cada pantalla detrás de las costuras que usará el sistema real; existen las pantallas de la puerta de entrada; las verificaciones pasan; el dueño recorrió cada estado en ancho de teléfono y de escritorio |
| 4 | Configuración | La app arranca con llaves de desarrollo: instancia de identidad de desarrollo, base de datos de desarrollo, inicio de sesión de prueba listo |
| 5 | Primer slice real | Dos miembros de espacios de trabajo distintos no pueden ver los datos del otro; cada recorrido tiene una prueba de punta a punta; los documentos centrales describen el slice |
| 6 | Prueba en el navegador | Cada fila de la matriz de permisos es ejercida por un miembro real de su rol, un miembro de otro espacio de trabajo y un visitante sin sesión; el dueño leyó la matriz |
| 7 | Publicar | Primer deploy con su entorno; la ruta de salud reporta la base de datos; la URL no se comparte con nadie |
| 8 | Puerta de entrada, roles y planes | Un desconocido podría registrarse y ver páginas legales verdaderas y aprobadas por el dueño; cada capacidad se deriva de un módulo de plan |
| 9 | Go-live | Ver la evidencia de go-live abajo |
| 10 | Cada release posterior | La lista de verificación del release, una revisión independiente y las verificaciones posteriores a la promoción pasan (`/pm:quality-launch`) |
| 11 | Lo que sigue | El agente propone la siguiente capacidad cuando se activa su disparador; una vez que la gente usa el producto, el discovery corre de nuevo (`/pm:discovery`) |

**Evidencia de go-live.** La dirección de producción sirve el commit revisado; cada runtime junto a la app corre el build y las llaves de producción; la ruta de salud responde; las páginas servidas llevan la llave de producción del proveedor de identidad; un desconocido puede registrarse en un teléfono con el consentimiento legal mostrado y esa cuenta se relee en la instancia de identidad y la base de datos de producción; cada token pertenece a un entorno, tiene scope y está registrado, y los que tienen límite de tiempo están revocados; las llaves secretas de la configuración inicial se borran o se rotan; nada de lo que se vende está sin construir; las páginas legales coinciden con el código y están aprobadas; ningún documento llama sin construir a producción; el registro de entornos contiene el mapeo fechado de producción.

Omite las etapas 0 y 1 cuando una propuesta aceptada las resolvió. Una parte de una etapa que la forma no tiene se omite; omitir una etapa completa es decisión registrada del dueño. Cuando el estado del plan falta o está desactualizado, verifica el código, el deploy y la compuerta; un reporte heredado es una afirmación.

## Ordena el trabajo según lo que verá el dueño

- Optimiza el tiempo para aprender: el menor número de trabajos clave, pulidos en el camino común, frente a usuarios reales tan pronto como funcionen (`/pm:discovery`, `/pm:definition`).
- Las versiones visibles y baratas van temprano (página de aterrizaje, páginas legales provisionales, precios mostrados, datos de ejemplo); la lógica difícil espera hasta que el producto lo merezca.
- Planea para los casos que la gente encuentra; declara el resto como supuestos. Construye para un caso raro solo cuando no cubrirlo significa datos perdidos, un secreto filtrado, el entorno equivocado o dinero.
- Construye las pantallas de la puerta de entrada junto con las primeras pantallas y hazlas verdaderas antes de más fases de funcionalidades; mientras no exista la facturación, no nombres ningún precio.
- Agrupa las etapas en fases que el dueño pueda probar; los límites caen en los pushes que despliegan.

## Qué se cumple en cada etapa

- **Prueba una premisa no probada en vivo** con una sonda de unos minutos antes de construir sobre ella.
- **Las pruebas y la documentación llegan con el cambio.** Una corrección llega con una prueba que fallaba antes de ella, y cada línea de documentación que volvió falsa se corrige.
- **Una etapa se cierra con la evidencia del coordinador**, no con la afirmación de un builder; las verificaciones de fase terminan antes del push de cierre.
- **Las vistas previas nunca bloquean la siguiente fase.** Marca cada fase visible como probada por el dueño o no; solo las decisiones exclusivas del dueño (diseño, opciones, texto legal, visto bueno del release) esperan.
- **Recomienda detenerte a usar el producto una vez que cumple su trabajo clave**, nombrando el costo restante y qué resolvería el uso real.
- **Revisa cada push que despliega y cada release antes de que llegue a los usuarios**, con sesiones que nunca vieron el build (`/pm:quality-launch`, `/pm:delegation`). Propón auditorías de seguridad y de rendimiento sobre los cambios de un release; nunca las ejecutes sin que te las pidan.
- **Mantén con el coordinador las decisiones de producto, los deploys, las migraciones aplicadas, la configuración de proveedores, los secretos y las credenciales de producción.** Un builder construye, prueba y corrige (`/pm:delegation`).

## Declara la forma antes de construir

Pon esto en las instrucciones del producto en la etapa del brief (`references/product-shapes.md`):

- Modelo de espacio de trabajo: organización (un usuario solo es una organización de uno) o individual.
- Facturación: a través del proveedor de identidad, o ninguna para un producto gratuito.
- Visitantes anónimos que actúan sin cuenta: sí o no.
- Agentes de IA embebidos: ninguno, o el nombre de cada uno, su trabajo y las acciones que solo puede proponer (`/pm:ai-in-product`).
- La ruta del home de miembros donde aterriza el inicio de sesión.

Registra en el registro de decisiones cada valor por defecto reabierto y su disparador (`/pm:records`). Omite solo lo que la forma excluye: sin visitantes anónimos se omiten los tokens anónimos; individual omite las organizaciones y el segundo rol; sin facturación se omiten los límites de plan y los precios; sin agentes se omite todo lo relativo a agentes.

## El ciclo de vida continuo

- **Cambios.** Todo cambio de esquema es un archivo de migración; toda variable nueva recibe un marcador de posición, una fila de documentación y una línea de esquema. Nombra la ventana entre aplicar una migración y que todos los runtimes estén en vivo.
- **Actualizaciones.** Fija las herramientas en una versión; actualiza a propósito y fecha lo que exigió una plataforma.
- **Backups.** Declara el punto de recuperación, ensaya una restauración, mantén un runbook de reconstrucción desde cero.
- **Secretos.** Rota revocando al final, mantén el mapa de copias, registra cada evento.
- **Monitoreo.** Después del go-live propón un monitor de disponibilidad, una página de estado y un latido por cada trabajo programado (`/pm:measure-operate`).
- **Datos de comportamiento.** Una vez que la página de privacidad pueda prometerlo, propón analítica (`/pm:analytics`).
- **Retiro.** Borra lo que prometiste borrar, revoca tokens, cierra cuentas, archiva registros y luego sigue el procedimiento de fin de vida de `/pm:measure-operate`. No prometas ninguna eliminación automática hasta que exista el trabajo.

## Referencias

Todas están en `references/`; los temas divididos se continúan entre sí y cada archivo dice dónde.

| Archivos | Úsalos cuando |
|---|---|
| `stages-brief-to-design.md`, `stages-sample-screens-and-setup.md`, `stages-slice-and-proof.md`, `stage-publish.md`, `stage-front-door.md`, `stages-go-live-to-next.md` | Hagas o revises una etapa más allá de su criterio de terminado: qué produce, cómo hacerla bien, la parte del dueño |
| `product-shapes.md`, `product-section-and-brief.md`, `decision-log-and-strategy.md` | Declares la forma; escribas la sección de producto, el brief, el registro de decisiones o la estrategia |
| `product-plan.md`, `stage-brief.md` | Escribas el plan con estimaciones y estado; des instrucciones a un builder |
| `choosing-defaults.md`, `choosing-defaults-ui-primitives.md`, `choosing-defaults-sharing-and-operations.md`, `choosing-defaults-front-door.md` | Propongas elecciones iniciales o te desvíes de una |
| `capability-proposals.md`, `capability-proposals-operations-rows.md`, `capability-proposals-rows.md`, `capability-proposals-release-rows.md` | Respondas «qué sigue» después del primer release |
| `environments-and-secrets.md`, `variables-and-schema-in-depth.md`, `env-schema-and-host-values.md` | Configures un entorno, agregues una variable, escribas el esquema, valores del host, rotes una llave, auditoría de fugas |
| `provider-access-who-holds-what.md`, `domain-and-first-users.md`, `operator-commands-and-preview.md` | Una credencial de proveedor para un agente, un dominio, scripts de operador, ramas, vistas previas para el dueño |
| `changes-backups-and-recovery.md` | Una migración que el código desplegado encuentra, backups, un incidente, una llave filtrada, un runbook de reconstrucción |
| `data-and-database-production.md`, `database-access-model-and-proof.md`, `database-test-suites-and-realtime.md` | Una tabla, consulta, login de base de datos o segundo runtime; probar el modelo de acceso |
| `database-migrations-and-promotion.md`, `database-diagnostic-connection-and-promotion.md`, `database-backups-keys-and-mapping.md` | Escribir y aplicar migraciones, promover con cambios de esquema, llaves y backups de la base de datos |
| `database-gotchas-in-depth.md`, `database-connections-and-flaky-tests.md` | Un error de base de datos que no tiene sentido; TLS, conexión o pruebas inestables |
| `identity-production.md`, `identity-roles-and-billing-recipe.md`, `identity-billing-in-code-and-tests.md`, `identity-billing-checks-and-gotchas.md` | Inicio de sesión, organizaciones, roles, planes y entitlements; crear la instancia de identidad de producción |
| `identity-signed-in-test-suite.md`, `identity-headers-and-public-keys.md`, `identity-gotchas-and-records.md` | La suite de navegador con sesión iniciada, encabezados de seguridad, validación de llaves, un inicio de sesión que se porta mal |
| `transactional-email.md` | Correo de alertas o transaccional, «se envió dos veces» o «nunca llegó» |

## Skills relacionadas

`/pm:start` (ciclo de vida más amplio), `/pm:access-control` (el modelo de acceso que estas referencias hacen cumplir), `/pm:legal-privacy`, `/pm:ui-design`, `/pm:quality-launch` (compuerta de release), `/pm:measure-operate` (monitoreo, fin de vida), `/pm:records` (plan, registro de decisiones), `/pm:delegation` (límites del builder).

## Cómo saber que funcionó

- El agente puede nombrar la etapa actual y su evidencia de terminado faltante a partir del código, el deploy y la compuerta, y no de una línea de estado.
- Nada de lo construido pertenece a una etapa posterior a la que nombra el plan.
- Desarrollo nunca llega a los datos de producción, y cada variable que lee el código tiene un hogar registrado en cada entorno.
