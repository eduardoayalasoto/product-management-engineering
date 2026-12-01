# Requisitos a partir de código existente

Propósito: reconstruir por ingeniería inversa un documento de requisitos a partir de una base de código en funcionamiento o heredada, en lenguaje de negocio, con el detalle suficiente para que alguien pueda reconstruir cada pantalla y cada endpoint.
Úsalo cuando: existe un producto pero no su especificación (traspaso, auditoría, migración, documentación de un prototipo). Para comparar lo que promete una especificación con lo que hace el código, usa `/pm:quality-launch` (lo previsto frente a lo implementado).

## Dos audiencias

Las personas de negocio necesitan saber qué hace el sistema, no cómo. Quienes construyen necesitan el detalle suficiente (campos, reglas, interfaces) para reproducirlo. Escribe en lenguaje llano e incluye un detalle técnico solo cuando cambia el comportamiento visible: rutas de interfaces, reglas de validación, condiciones de permisos.

## Fase 1: escaneo global

1. **Estructura.** Encuentra las pantallas o rutas, los componentes compartidos, la configuración de rutas, la capa de servicios que llama a las interfaces, los almacenes de estado o de datos, los archivos de traducción (los nombres que se muestran suelen vivir ahí) y, en el código de servidor, los controladores, manejadores, esquemas y modelos de datos. Identifica primero el framework; el enrutamiento y el estado difieren.
2. **Inventario.** Una tabla de pantallas: ruta, título, nivel de menú, archivo fuente. Para trabajo solo de servidor, una tabla de endpoints: ruta, método, manejador, módulo responsable, si requiere autenticación. El enrutamiento basado en archivos infiere la ruta a partir de las carpetas. Una primera pasada puede salir de `scripts/code_inventory.py` (`references/scripts.md`); confirma cada fila en el código.
3. **Contexto global.** Captura el estado global (usuario, permisos, banderas), el layout compartido y las guardas, las constantes y enumeraciones, la configuración base de las interfaces (encabezados, manejo de errores), los modelos de datos con sus relaciones y el middleware (autenticación, límites, registro, reglas de origen cruzado).

## Fase 2: un documento por pantalla (o grupo de endpoints)

| Dimensión | Respuesta |
|---|---|
| Visión general | Qué hace en una oración; dónde se ubica; qué trae a una persona aquí |
| Layout | Regiones (filtros, tabla, panel de detalle, barra de acciones, pestañas) y su disposición |
| Campos | Cada campo: nombre, tipo, obligatorio, valor por defecto, validación, significado de negocio; en tablas: columnas (formato, ordenable, filtrable) y acciones por fila; en filtros: tipo, opciones |
| Interacciones | «Acción, luego respuesta del sistema»: carga, búsqueda y restablecimiento, crear, editar, eliminar, paginación y ordenamiento, acciones masivas, cambios de estado, importación y exportación, campos vinculados (elegir A cambia las opciones de B), visibilidad según permisos, sondeo periódico |
| Interfaces | Cada llamada: nombre, método, ruta, disparador, parámetros clave, notas |
| Relaciones | Enlaces y parámetros de entrada; navegación de salida; datos compartidos y disparadores de actualización |
| Reglas | Todo lo que no cabe en otro lugar |

**Nombres de campos:** toma primero el texto que se muestra a las personas (texto fijo en el código, luego valores de traducción, luego etiquetas y placeholders); los nombres de variables al final, con un nombre de pantalla razonable.

**Forma de la interacción:** acción, respuesta, validación, llamada a la interfaz, camino de éxito, camino de fallo.

**Interfaces reales o simuladas.** Si la llamada es real, documéntala. Si la pantalla usa promesas retrasadas que devuelven datos fijos, archivos de datos de prueba o carpetas de simulación (mock), la interfaz aún no existe: deriva la interfaz necesaria a partir de la pantalla (método, ruta sugerida, disparador, entradas con tipo y obligatoriedad, salidas, lógica de negocio) y márcala como **mock, verificar con el responsable**.

**Lógica oculta que hay que buscar:** campos que aparecen solo para algunos tipos, botones condicionados por rol o estado, reglas de formato (decimales de moneda, formatos de fecha, etiquetas de estado), orden y tamaño de página por defecto, retraso al escribir en un campo (debounce), intervalos de actualización automática, estados de error y vacío.

**Enumeraciones:** enumera cada valor y su significado, incluidos los dispersos entre constantes, configuraciones de opciones de formularios y mapeadores de respuestas.

## Fase 3: ensamblar

```
prd/
  README                  system overview, modules, screen inventory with links, permission model, shared patterns
  pages/NN-name           one document per screen or endpoint group, numbered
  appendix/enumerations   every enumeration, status code and type map
  appendix/relationships  navigation map between screens
  appendix/interfaces     complete interface list, real versus mock
```

Escribe los modales y los paneles laterales dentro de la pantalla padre. Nombra las pantallas por lo que hacen para la persona, nunca por nombres de componentes. Enlaza entre documentos con vínculos relativos. Marca todo lo incierto como por confirmar, con la razón.

## Lista de verificación de calidad

| Área | Revisión |
|---|---|
| Completitud | Cada ruta tiene un documento; están listados todos los campos, columnas, acciones, interfaces y valores de enumeraciones; se describen el comportamiento de carga y las relaciones; las interfaces reales y las mock están separadas |
| Exactitud | Las rutas, etiquetas, validaciones, condiciones de permisos y rutas de interfaces coinciden con el código; sin valores de enumeración inventados; los elementos inciertos están marcados |
| Legibilidad | Lenguaje de negocio; cada documento de pantalla se sostiene solo; interacciones como acción y respuesta; la visión general se lee para una persona no técnica |
| Código de servidor | Método, ruta y autenticación por endpoint; campos del esquema con tipo, obligatoriedad, validación; relaciones del modelo; trabajos en segundo plano con disparador y calendario; orden del middleware; comportamiento que difiere según el ambiente |

| Omisión común | Detección | Corrección |
|---|---|---|
| Contenido de modales | Busca diálogos, paneles laterales, modales | Agrégalo a la pantalla padre |
| Campos vinculados | Renderizado condicional atado a valores de campos | Agrégalo a las interacciones |
| Permisos ocultos | Revisiones de rol, guardas, visualización condicional | Agrega condiciones de visibilidad |
| Datos mock obsoletos | Compara las formas de los datos de prueba con los tipos declarados | Márcalo como mock |
| Estados de error faltantes | Límites de error, bloques catch, avisos de error | Agrega caminos de fallo |
| Pantallas sin enlazar | Compara los parámetros de ruta con las llamadas de navegación | Completa las relaciones |

## Cómo saber que funcionó

- Cada pantalla o endpoint del inventario tiene un documento, y cada fila de campos se rastrea a una línea del código.
- Las interfaces mock están etiquetadas y las enumeraciones listan todos los valores encontrados.
- Una persona ajena a ingeniería puede describir qué hace cada pantalla después de leer su visión general.
