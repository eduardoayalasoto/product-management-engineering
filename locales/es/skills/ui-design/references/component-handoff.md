# Componentes, documentación y entrega a desarrollo

Propósito: organizar los componentes por nivel, documentar cada uno de la misma manera, entregar tokens y componentes a quienes construyen, y versionar el sistema sin sorprender a sus usuarios.
Úsalo cuando: defines una biblioteca de componentes, escribes su documentación o entregas un sistema de diseño al equipo que lo construye. Tokens: `references/design-tokens.md`; estructura del kit: `references/kit-method.md`.

## 1. Niveles de componentes

| Nivel | Ejemplos | Regla |
|---|---|---|
| Elementos básicos | Botón, input, ícono, etiqueta, insignia | Una sola función, solo tokens, todos los estados |
| Combinaciones | Campo de formulario, barra de búsqueda, tarjeta, elemento de lista | Componen elementos básicos; sin valores crudos nuevos |
| Secciones | Encabezado, pie de página, tabla de datos, diálogo | Layout y comportamiento propios |
| Plantillas de página | Layout de dashboard, layout de inicio de sesión | Organizan secciones; sin contenido de negocio |

Asigna tokens a componentes: un botón usa tokens de color, tamaño, borde, sombra y tipografía; un input usa color, tamaño, borde y espaciado; una tarjeta usa color, borde, sombra y espaciado; un diálogo usa color, sombra, espaciado, capa y movimiento.

**Variantes.** Tamaños (por ejemplo pequeño de 32 px de alto, mediano de 40, grande de 48, con relleno y tamaño de texto por tamaño); colores o roles (primary, secondary, ghost); estados (default, hover, active, focus, disabled, busy, error). Todo componente implementa todos sus tamaños, variantes y estados antes de su lanzamiento.

## 2. Nombres

| Cosa | Patrón | Ejemplo |
|---|---|---|
| Token | category-property-variant-state | `color-brand-500-hover` |
| Componente | PascalCase; variante como sufijo | `Button`, `ButtonGhost` |
| Clase de estilo | block__element--modifier | `button__icon--loading` |
| Carpeta por componente | componente, estilos, pruebas, ejemplos, tipos, un archivo de exportación | una carpeta, un punto de entrada |

## 3. Documentación del componente

Para cada componente escribe: nombre y propósito en una línea; cuándo usarlo y cuándo no; un ejemplo mínimo de uso; las opciones (nombre, tipo, valor por defecto, descripción); las variantes, cada una con una imagen o ejemplo pequeño; los estados; la accesibilidad (elemento semántico, etiquetas, comportamiento del teclado, foco, anuncios); los tokens usados; y los límites conocidos.

## 4. Lista de verificación de lanzamiento de un componente

- Todos los tamaños, variantes y estados construidos.
- Operable con teclado; foco visible; funciona con un lector de pantalla.
- Usa solo tokens, sin valores fijos en el código.
- Tipos o definiciones de opciones completos; ejemplos para cada variante; las pruebas pasan; documentación completa.
- Accesibilidad: elemento semántico correcto, ARIA solo donde se necesita, contraste en el mínimo o mejor, tamaño de objetivo de al menos 24 px (44 px para interfaces táctiles primero).
- Pasa la compuerta de terminado (`references/design-qa.md`).

## 5. Entrega

**Formatos:** JSON para herramientas y scripts; propiedades personalizadas de CSS para cualquier proyecto; variables SCSS para proyectos con preprocesador. Patrones de integración: importa la hoja de estilos de variables una sola vez en la raíz; expón un objeto de tema al código que da estilo a los componentes; alimenta los mismos valores a la configuración de clases utilitarias. Una herramienta de diseño puede importar el JSON mediante un plug-in de tokens para que los estilos se mantengan sincronizados.

**Lista de verificación**
- Archivos de tokens agregados al proyecto; pipeline de construcción configurado; variables importadas en la raíz; los cambios se recargan durante el desarrollo.
- Herramienta de diseño actualizada con los tokens; biblioteca de componentes alineada con los archivos de diseño; existe un taller de componentes o una página de catálogo con una historia para cada variante.
- Validación: los colores se ven como se diseñaron; la tipografía escala bien; el espaciado coincide; los breakpoints funcionan; tokens del tema oscuro si existe uno.

**Entregables:** archivos de tokens en cada formato; un readme breve con el uso; un changelog de versiones de tokens; la documentación de los componentes.

## 6. Versionado

Mantén una versión y un changelog en los metadatos del archivo de tokens.

| Cambio | Paso de versión | Migración |
|---|---|---|
| Agregar un token | Patch (1.0.x) | Ninguna |
| Cambiar el valor de un token | Minor (1.x.0) | Opcional |
| Renombrar o eliminar un token | Major (x.0.0) | Obligatoria, con un mapeo del nombre viejo al nuevo |

Anuncia los cambios mayores antes de que se apliquen, mantén funcionando el nombre viejo durante una versión cuando sea posible y registra cada cambio en el changelog.

## Cómo saber que funcionó

- Cada componente tiene los mismos campos de documentación, y cada variante y estado tiene un ejemplo.
- Quienes construyen pueden importar los tokens en su formato sin copiar valores a mano.
- Cada cambio al nombre o valor de un token está en el changelog con el paso de versión que corresponde.
