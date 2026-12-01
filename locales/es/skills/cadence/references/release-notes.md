# Notas de versión

Propósito: convertir tickets, especificaciones o changelogs internos en notas breves escritas para quienes usan el producto.

Úsalo cuando: algo se liberó y los usuarios, clientes o equipos internos necesitan saber qué cambió y qué deben hacer.

## Paso 1: Reúne el material en bruto

Lee cada ticket, entrada de changelog o descripción dentro del alcance. De cada cambio, extrae tres datos:

- Qué cambió (capacidad nueva, mejora, corrección).
- A quién afecta (qué segmento de usuarios o rol).
- Por qué les importa (el beneficio).

Si un cambio no tiene efecto visible para el usuario, déjalo fuera de las notas; consérvalo en el changelog interno.

## Paso 2: Categoriza

| Categoría | Contiene |
|---|---|
| Nuevo | Capacidades que antes no existían |
| Mejorado | Mejor comportamiento de algo que ya existía |
| Corregido | Problemas resueltos, descritos como los vivieron los usuarios |
| Cambio incompatible | Todo lo que requiere acción del usuario: migraciones, interfaces modificadas, opciones eliminadas |
| Obsoleto | Lo que está programado para retirarse, con la fecha y la alternativa |

## Paso 3: Escribe cada entrada

- Empieza por el beneficio, no por el cambio técnico.
- Lenguaje llano: sin nombres clave internos, números de ticket ni nombres de componentes.
- De una a tres oraciones por entrada.
- Incluye una imagen solo si se proporcionó una.
- Para un cambio incompatible, di exactamente qué debe hacer el usuario y para cuándo.

Ejemplos de transformación (ilustrativos):

| Técnico | Para el usuario |
|---|---|
| Se agregó una capa de caché frente a las consultas de los reportes | Los reportes ahora abren notablemente más rápido, así que pasas menos tiempo esperando. |
| Se corrigió una condición de carrera cuando dos personas aprueban la misma solicitud | Se corrigió un problema por el que una aprobación podía fallar cuando dos personas actuaban al mismo tiempo. |
| Se eliminó el formato de exportación heredado | El formato de exportación anterior se retira el [fecha]. Usa el formato estándar; así se cambia. |

## Paso 4: Estructura

```
# [Producto] - [versión o fecha]

## Nuevo
- **[Nombre]**: qué hace y por qué ayuda.

## Mejorado
- **[Área]**: qué mejoró y cómo ayuda.

## Corregido
- Se corrigió [problema en términos del usuario].

## Cambios incompatibles (si los hay)
- **Se requiere acción**: qué hacer, para cuándo, dónde pedir ayuda.

## Obsolescencias (si las hay)
- [Qué], se retira el [fecha]; usa [alternativa].
```

Omite las secciones vacías.

## Paso 5: Tono y formato

Adapta la voz del producto: profesional para usuarios de negocio, cercana para consumidores, precisa para desarrolladores. Produce Markdown por defecto y conviértelo a otro formato solo cuando te lo pidan.

## Verificaciones antes de enviar

- Cada entrada se remonta a un cambio real que se liberó.
- Nada sin liberar se describe en tiempo presente.
- Sin identificadores internos ni nombres de personas.
- Los cambios incompatibles van al inicio de las notas o están señalados, no enterrados.
- Se nombra un contacto o canal de soporte, y soporte vio las notas primero (`/pm:quality-launch`).
- El texto es un borrador hasta que el dueño lo apruebe.

## Cómo saber que funcionó

- Cada entrada dice qué cambió para el usuario y qué debe hacer, si acaso.
- Las notas no contienen números de ticket internos ni nombres clave.
- Cada cambio incompatible lleva una acción y una fecha.
- Una persona que no estuvo en el equipo puede leer las notas y entender el impacto.
