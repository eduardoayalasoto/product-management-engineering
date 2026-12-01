# Práctica de usabilidad y accesibilidad entre dispositivos

Propósito: práctica neutral respecto a la plataforma para que las pantallas sean usables por todas las personas en teléfonos, escritorios, dispositivos vestibles y pantallas espaciales, con una tarjeta de puntaje para una auditoría.
Úsalo cuando: diseñas para una clase de dispositivo para la que normalmente no diseñas, revisas una maqueta antes de construirla o puntúas una pantalla contra una vara común. La compuerta de terminado con mediciones es `references/design-qa.md`; la matemática de contraste y tamaño está en `references/design-tokens.md`.

## 1. La accesibilidad como base

| Principio | Práctica |
|---|---|
| Perceptible | Todo control e ícono tiene un nombre con significado para la tecnología de asistencia («Enviar pedido», no «Botón 1»), con una pista cuando el resultado no es obvio. Nunca uses solo el color: empárejalo con un ícono, texto o patrón (un error es color más ícono más palabras) |
| Operable | Objetivos de al menos 24 px como mínimo, alrededor de 44 px para pantallas táctiles primero; alternativas a los gestos precisos; admite control por interruptor y por voz donde la plataforma lo ofrezca |
| Comprensible | Usa los patrones estándar de la plataforma para que la gente ya sepa cómo funcionan; mantén el comportamiento predecible; etiquetas llanas |
| Robusto | Usa elementos y controles semánticos reales, no cajas genéricas con estilo, para que la tecnología de asistencia pueda interpretarlos |

**Escalado de texto.** Admite la configuración de tamaño de texto del sistema mediante estilos de texto con nombre; los layouts deben reflujar, no recortar ni truncar, y seguir siendo usables cuando el texto es varias veces más grande (planea para unas tres veces).

**Contraste sobre capas translúcidas.** Los materiales esmerilados o translúcidos y los fondos de foto cambian el contraste bajo el texto. Prueba la región subyacente más cargada, en temas claro y oscuro, y con los ajustes de reducir transparencia y aumentar contraste activados. Prefiere roles de color semánticos sobre valores hex fijos para que funcionen los temas y los modos de alto contraste.

**Movimiento y retroalimentación.** Respeta el movimiento reducido. Da retroalimentación háptica o sonora en las acciones principales (éxito, fallo, selección) donde el dispositivo lo permita, y da siempre un equivalente visual. Subtítulos o texto para cualquier contenido de audio.

**Revisiones rápidas para quien diseña**
- ¿Sigue funcionando en escala de grises?
- ¿Todo elemento interactivo es lo bastante grande?
- ¿Todo control que solo tiene ícono tiene nombre?
- ¿El layout sobrevive al tamaño de texto más grande?
- ¿Es usable con la transparencia reducida?

## 2. Ergonomía por dispositivo

| Clase de dispositivo | Entrada y distancia | Práctica |
|---|---|---|
| Teléfono | Una mano, toque, cerca | Pon la navegación y las acciones principales al alcance del pulgar (barras inferiores); mantén el contenido libre de recortes, esquinas redondeadas y el área del gesto de inicio (áreas seguras); usa superficies de estado continuo solo para estado de fondo de alto valor, como un temporizador o una entrega |
| Escritorio | Puntero y teclado, distancia media | Barra lateral para la navegación principal; menús estándar con los elementos esperados; admite varias ventanas y vistas divididas; toda acción principal tiene un atajo de teclado |
| Pantalla espacial | Mirada y manos, a un brazo de distancia | Las ventanas se sienten físicas (profundidad, luz); los controles pueden anclarse a los bordes de la ventana; los elementos dan una respuesta sutil al mirarlos; la profundidad señala importancia (más cerca es más importante) |
| Vestible | Vistazo de 2 a 5 segundos, muñeca | Un solo desplazamiento vertical; resúmenes que se leen de un vistazo; datos de alto valor en la carátula principal; imágenes a sangre completa para reducir la sensación de bordes |

| Característica | Teléfono | Escritorio | Espacial |
|---|---|---|---|
| Navegación | Barra de pestañas o de navegación | Barra lateral y barra de menús | Ornamentos y barras laterales |
| Entrada | Toque, voz | Puntero, trackpad, teclas | Mirada, manos |
| Densidad | Alta | Alta precisión | Anclada en el espacio |

## 3. Fundamentos del sistema visual

- **Materiales:** materiales delgados para elementos secundarios (barras de pestañas, botones flotantes), regulares para menús y barras laterales, gruesos para contenedores estáticos grandes. Mantén una jerarquía clara entre contenido y controles; no apiles muchas capas translúcidas.
- **Color:** roles semánticos, temas claro y oscuro, variantes de alto contraste.
- **Tipografía:** una familia del sistema por plataforma, estilos de texto en lugar de tamaños crudos, una compañera con serifa solo para contextos editoriales. No especifiques una tipografía que no tenga licencia pública para tu uso.
- **Espaciado:** múltiplos de 8 (8, 16, 24, 32); márgenes normalmente de 16 o 24; tamaño vertical mínimo de una fila tocable de unos 44.
- **Espacio en blanco:** deja aire entre capas; la sobrecarga de densidad es el defecto más común en las interfaces translúcidas.

## 4. Tarjeta de puntaje de auditoría (100 puntos)

| Sección | Puntos | Qué se revisa |
|---|---|---|
| Diseño visual | 20 | Materiales usados con mesura; los estilos de texto son semánticos; color semántico con ambos temas; espaciado sobre la cuadrícula |
| Navegación y layout | 20 | Patrones nativos del dispositivo; acciones principales al alcance; áreas seguras respetadas; suficiente espacio en blanco |
| Accesibilidad | 30 | Nombres en todos los elementos; objetivos suficientemente grandes; el layout sobrevive al texto grande; contraste en el mínimo o mejor (`scripts/contrast_targets.py`) |
| Interacción y movimiento | 20 | Movimiento fluido y natural; retroalimentación en las acciones principales; los gestos estándar funcionan como se espera |
| Funciones del dispositivo | 10 | Usa lo que el dispositivo ofrece (superficies de estado continuo, carátulas de vistazo, atajos) donde agrega valor |

| Total | Lectura |
|---|---|
| 85-100 | Listo para lanzar o revisar |
| 70-84 | Necesita pulido antes del lanzamiento |
| Menos de 70 | Riesgo alto; retrabajo sistemático |

Para la parte medible, el modo por lote de `scripts/contrast_targets.py` resta 10 puntos por cada verificación de contraste o de tamaño que falla (una convención: 90-100 lanzar, 70-80 corregir primero, menos de 70 retrabajar).

## 5. Reporte

Primero la conclusión (estatus y puntaje), luego, para cada hallazgo, qué, por qué y cómo: «Amplía el área de toque a 44 px (qué) porque los objetivos de 32 px son demasiado pequeños para el toque (por qué); agrega relleno sin agrandar el ícono (cómo)». Marca la confianza: medido por una herramienta, requiere una prueba en un dispositivo real o supuesto. Los hallazgos que dependen de ajustes que una herramienta no puede leer (etiquetas del lector de pantalla, escalado de texto, transparencia reducida) se quedan en «requiere prueba en dispositivo» hasta que alguien la haga.

## Cómo saber que funcionó

- Cada hallazgo dice qué, por qué y cómo, con una marca de confianza.
- El contraste, el tamaño de objetivo y el escalado de texto se revisaron en la región más cargada y en el ajuste de texto más grande, no se supusieron.
- El puntaje usa las cinco secciones de arriba y cada punto perdido se rastrea a un elemento con nombre.
