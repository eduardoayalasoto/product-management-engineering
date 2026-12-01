# Voz del producto y textos de UX

Propósito: declarar cómo habla el producto mismo: etiquetas, botones, errores, estados vacíos, notificaciones, incorporación y textos de ayuda.

Úsala cuando: llenes la sección de producto de `.pm/voice.md`, escribas texto de interfaz o revises textos en `/pm:ui-design`.

## Dimensiones por declarar

| Dimensión | Decide |
|---|---|
| Lector | Rol, experiencia, estado de ánimo cuando aparece el texto (tranquilo, con prisa, bloqueado) |
| Persona | «tú» para el usuario, «nosotros» solo cuando un equipo realmente actúa; si no, nombra al sistema |
| Registro y calidez | Claro y útil; formal para productos regulados |
| Humor | Nunca en errores ni permisos; opcional en estados vacíos y de éxito |
| Ritmo | Botones: verbo, de 1 a 3 palabras. Etiquetas: sustantivo, de 1 a 3 palabras. Errores: dos frases cortas |
| Vocabulario | Una palabra por concepto, tomada del glosario; sinónimos prohibidos |
| Números, fechas, unidades | Formato según la configuración regional; unidades siempre visibles; siglas desarrolladas o evitadas |
| Malas noticias | Qué pasó, por qué si se sabe y qué hacer a continuación; nunca culpar al usuario |
| Pedir | Decir para qué se necesita el dato |
| Emoji, exclamaciones, mayúsculas | Reglas; por defecto ninguno |
| Canales | Interfaz, notificación, correo, artículo de ayuda: qué cambia entre ellos |

## Patrones

| Elemento | Regla | Ejemplo |
|---|---|---|
| Botón | Verbo más objeto | «Guardar cambios» |
| Error | Causa y luego solución | «El archivo pesa más de 50 MB. Elige uno más pequeño.» |
| Estado vacío | Qué va aquí y luego la acción | «Aún no hay reportes. Crea el primero.» |
| Notificación | Qué cambió, para quién, cuándo | «Tu exportación terminó a las 14:05.» |
| Incorporación | Un paso, una idea, se puede omitir | «Elige el equipo al que reportas.» |
| Confirmación | Nombra la consecuencia | «¿Eliminar 3 reportes? No se puede deshacer.» |

## Accesibilidad del lenguaje

Frases cortas, palabras sencillas, sin modismos; textos de enlace que se entienden solos; textos de error que no dependen del color ni de la posición; el mismo término en todas partes para que los lectores de pantalla y la traducción se mantengan consistentes; sin texto dentro de imágenes.

## Consistencia del glosario

Mantén un glosario de los objetos del producto (término, definición, sinónimos prohibidos, traducción). Una palabra nueva en la interfaz se agrega primero al glosario. La revisión de textos compara cada etiqueta con el glosario.

## Ejemplo trabajado (neutro, declarado)

> Lector: analista de operaciones, con frecuencia con prisa. Persona: «tú». Registro: claro y útil. Humor: ninguno. Errores: causa y luego solución, sin culpar. Términos: «reporte», nunca «tablero» ni «vista». Fechas: formato de la configuración regional.

Antes: «¡Ups! Algo salió mal con tu solicitud :(»
Después: «No se pudo guardar el reporte porque el nombre ya está en uso. Cámbialo e inténtalo de nuevo.»

## Ejercicios de reescritura

1. Reescribe «Entrada inválida» como un error con causa y solución.
2. Convierte «¿Estás seguro?» en una confirmación que nombre la consecuencia.
3. Escribe un estado vacío para una lista de reportes y otro para una búsqueda sin resultados.
4. Sustituye tres sinónimos de un mismo concepto por el término del glosario.

## Cómo saber que funcionó

- Dos pantallas cualesquiera usan la misma palabra para la misma cosa.
- Cada error dice qué pasó y qué hacer a continuación.
- Los ejercicios de reescritura pasan, y el texto se lee correctamente con un lector de pantalla.
