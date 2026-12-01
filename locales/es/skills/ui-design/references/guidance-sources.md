# Guía externa de diseño: qué fuente manda, dónde se contradicen y qué dejar fuera

Propósito: usar guías de estilo, catálogos, herramientas de auditoría y métodos de gráficas sin dejar que ninguno se vuelva un segundo sistema de diseño. El kit manda y la guía externa aconseja; este archivo dice qué tipo de fuente manda en cada etapa y cómo resolver las contradicciones.

Úsalo cuando: un agente o revisor propone algo de una fuente externa, dos fuentes se contradicen o decides si instalar herramientas de diseño. Las listas de verificación destiladas que hacen innecesarias estas fuentes están en `references/checklists.md`.

**Sobre todas ellas:** una sugerencia llega al código solo como token o primitiva del kit, registrada en el README del kit. Donde una fuente contradice el método (`references/kit-method.md`, `references/controls-and-content.md`), gana el método. Vuelve a leer una fuente antes de apoyarte en un detalle que importa: cambian con frecuencia.

## Qué tipo de fuente manda, etapa por etapa

| Etapa | Manda | Toma | Deja fuera |
|---|---|---|---|
| Los trabajos, antes de cualquier pantalla | El mapa de trabajos (`/pm:ui-design`, antes de cualquier pantalla) | El mapa de trabajos; las reglas de datos fuera del texto | Una pantalla por tabla |
| Dirección: aún no hay aspecto, el aspecto es el problema, una página pública que debe persuadir | Un brief de dirección de diseño (`references/checklists.md`, Dirección) | Una dirección fundamentada en el tema; un plan (paleta, tipografía, layout, principios) contrastado con los valores por defecto del diseño generado antes de construir | Una dirección nueva por pantalla; una vez elegida una, deja de mandar |
| Una elección entre opciones (paleta, pareja de tipografías, tipo de gráfica, la convención de un stack) | Un catálogo con búsqueda | Candidatos entre los cuales elegir; la elección entra al kit a mano | Archivos de sistema de diseño persistidos e instaladores: un segundo sistema de diseño junto al kit |
| El kit | El método | Tokens y primitivas que cumplen cada regla del método, cada una respaldada por una prueba donde se pueda escribir una | Cualquier cosa que una fuente proponga y el método prohíba |
| Pantallas donde la gente trabaja (dashboards, administración, tablas, configuración) | La lista de verificación de pantallas de app | La única pregunta y la cara de la pantalla; el estado vacío, en cero, de carga y de error de cada bloque; color solo en datos, estado y la única acción principal; la crítica de capturas, tres rondas como máximo | La paleta y la tipografía de un sistema de páginas de marketing cuando ya existe un kit |
| Gráficas | El método de gráficas (`references/accessibility-and-charts.md`) | Primero la forma, el color al final; un validador de paleta; un solo eje; hover por defecto | Colores de estado reutilizados como colores de serie |
| Lo que dice una pantalla | `references/screens.md`, lo que una pantalla puede afirmar | Frases solo tan verdaderas como lo que recibe el renderizador; una sola función para cada resumen de un estado | |
| Antes de lanzar | `references/screens.md`, qué verificar visualmente, y luego la auditoría | Cada ancho, estado, tema y rol; la pasada rápida de accesibilidad; la auditoría con puntaje, el endurecimiento y el pulido | Una lista de verificación previa a la entrega de apps nativas para trabajo web; comandos que escriben sus propios documentos de diseño; rediseño mediante una herramienta de auditoría |
| El dueño juzga el aspecto | `references/review.md` | Afirmaciones medidas, muestras de antes y después con tokens reales, correcciones separadas de las decisiones del dueño | Opiniones sin números |
| Una página publicada para que una persona la lea, no una pantalla de producto | La guía de diseño de páginas de la plataforma | Su contrato de página y ambos temas | |

Un artefacto que maqueta una pantalla de producto igual carga y compone el kit del producto y cumple el método.

## Dónde se contradicen las fuentes y de qué lado se pone esta skill

| Pregunta | Dicen | Esta skill |
|---|---|---|
| Vidrio | Un catálogo lo recomienda para productos de software; otros dos lo prohíben | No |
| Color en el marco de la interfaz | Una: en datos y estado, nunca una barra lateral saturada; el modo app de otra permite un riel de color | Marco neutral; el acento actúa (método) |
| Truncamiento | Las tres ofrecen puntos suspensivos o recorte de líneas | Rechazado: el texto que una persona escribió se ajusta a varias líneas, y la prueba del kit rechaza el truncamiento |
| Neutros oscuros | Una: neutro verdadero; otra: siempre teñido | El kit decide, medido con `scripts/color.py`, registrado en el README del kit |
| Tipografías | Una marca como sospechosas las familias sans más comunes; otra usa una por defecto | El kit decide; elige de forma deliberada |
| Ilustración | Una la quiere en estados vacíos; otra la prohíbe | El dueño decide a partir de muestras en el kit; ilustración real o ninguna |
| Números de paso | Una prohíbe los números de índice | Permitidos para una secuencia o jerarquía real, nunca como decoración |
| Carga | Una permite shimmer; otra no | Placeholders a tamaño real sin salto de layout (todas coinciden); el shimmer es gusto y respeta el movimiento reducido si se usa |
| Anchos | Cada una nombra los suyos | Los anchos de captura y de aserción del producto (`references/screens.md`); los de ellas son consejo |
| Severidad | Tres escalas distintas | P0 a P3 para hallazgos de diseño (`references/audit-and-hardening.md`); el código conserva la propia de la revisión |
| Peso como énfasis | Se usa para la jerarquía | Jerarquía sí, nunca una segunda señal de estado (registra la preferencia del dueño) |

## Qué dejar fuera de un producto al adoptar herramientas externas

- **Hooks e instaladores que escriben en el repositorio o en la configuración del agente.** Los hooks de edición y de parada pueden correr con independencia de la aprobación de herramientas, y un lanzador puede descargar un binario en el primer uso. Eso lo decide el dueño en cada máquina, nunca es un valor por defecto del repositorio.
- **Un segundo sistema de diseño:** archivos como un documento maestro de diseño persistido, un archivo de diseño en la raíz, una carpeta de configuración por herramienta o un vocabulario de tokens copiado. Lleva una elección útil al kit y detente ahí.
- **Red y telemetría:** un servicio de sorteo de diseño llamado en cada diseño nuevo, telemetría activa salvo que se desactive, un modo en vivo que corre un script en una shell.
- **Plugins que instalan todas las skills de su repositorio,** incluidas las que escriben documentos de marca, descargan imágenes de stock, llaman generadores de imágenes externos o traen scripts sin relación. Usa solo la skill que necesitas.
- **Configuración que arranca servicios en una versión sin fijar** (servidores de automatización de navegador o de inspección): una consulta al catálogo no necesita ninguno.
- **Paletas generadas en hex crudo** y perfiles de producto genéricos: un perfil puede asignar toda una categoría a un estilo que el método prohíbe o dejar un producto de asistente en un solo violeta. Trata una paleta como un candidato que se mide, nunca como una decisión.
- **Recetas de truncamiento,** una excepción para un riel o encabezado de color y la tipografía monoespaciada usada como disfraz. El método los rechaza.
- **Reglas pensadas para apps móviles nativas** aplicadas a trabajo web.

Sin ninguna de estas herramientas, diseña a partir del método, el brief de dirección y las listas de verificación: ellos son la auditoría.

## Cómo recibe guía un producto

- Habilita un brief de dirección en la configuración versionada del producto solo si carga sin un paso de instalación; no registres un marketplace de terceros para cada copia de trabajo.
- Instala las colecciones de terceros por máquina, según sus propias instrucciones, y úsalas cuando estén presentes; no las incluyas dentro del repositorio.
- La guía de gráficas y de diseño de páginas que viene con el asistente no necesita instalación; quien construye fuera de ese asistente nunca la ve, así que escribe en el README del kit las reglas de gráficas que el producto necesita.

## Cómo saber que funcionó

- Toda sugerencia externa en una pantalla se rastrea a un token o primitiva del README del kit, no a un estilo aislado.
- No se agregaron al repositorio archivos de herramientas ni hooks de fuentes externas sin una decisión del dueño.
- Una contradicción entre fuentes se resolvió con esta tabla o con una decisión registrada del dueño.
