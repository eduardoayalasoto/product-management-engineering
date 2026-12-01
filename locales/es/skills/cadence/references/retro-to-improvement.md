# De la retro a la mejora

Propósito: lograr que lo aprendido en una sesión o periodo cambie la configuración de trabajo (plantillas, listas de verificación, automatización, instrucciones escritas) para que la misma fricción no regrese. El resultado son correcciones hechas y verificadas, no una lista de lecciones.

Úsalo cuando: una retro o el cierre de una sesión de trabajo destapó fricción, errores o retrabajo, y quieres una corrección duradera. Para el formato de la discusión en sí, consulta `references/retro.md`.

## Paso 1: Lista lo que realmente pasó

Solo fricción de esta sesión o periodo, cada una con el momento en que ocurrió:

- Alguien corrigió el trabajo (cita la corrección).
- Existía una regla o lista de verificación y se pasó por alto.
- El trabajo se hizo dos veces o se deshizo.
- Un supuesto resultó equivocado.
- Una herramienta, script o procedimiento falló o necesitó un rodeo.
- Alguien esperó algo que se pudo haber hecho antes.

Deja fuera los éxitos y las conjeturas sobre el futuro. Un elemento sin un momento detrás es una preocupación, no evidencia.

## Paso 2: Encuentra la causa de cada una

| Causa | Cómo se ve | La corrección va en |
|---|---|---|
| Faltante | Nada se lo dijo a la persona o al asistente | El archivo que todos leen primero si toda sesión lo necesita; si no, el documento que se lee en el momento en que la regla debe cambiar una decisión, más un apuntador desde el índice |
| Presente pero no aplicada | La regla existía y se omitió cuando importaba | El camino hacia la regla (índice, paso de la lista de verificación) o la automatización |
| Hueco de herramienta | Faltaba un script, verificación o plantilla, o estaba mal | La herramienta |
| Consejo equivocado de una guía compartida | Una guía o plantilla decía algo incorrecto u omitía un paso | Las instrucciones propias del proyecto, nombrando la guía y qué hacer en su lugar |
| Caso aislado | No se repetirá | En ningún lado; dilo |

## Paso 3: Corrígelo, primero con el mecanismo más fuerte

1. **Automatiza donde la automatización pueda sostener la corrección**: un campo obligatorio, una validación, una plantilla que no se puede guardar sin el elemento, una verificación que corre antes de enviar. La prosa pierde cuando el cumplimiento depende de que alguien recuerde una oración en el momento justo.
2. **Mejora una instrucción existente antes de agregar una nueva.** Reformula la regla mal leída o muévela a donde se vea cuando aplique. Afina la redacción sin perder ninguna condición o excepción. Eliminar una regla es decisión del dueño: propónlo, no lo hagas.
3. **Agrega una regla nueva solo con un comprobante**: la fecha y lo que pasó que la enseñó.

Pon cada aprendizaje donde deba cambiar una decisión, no en un archivo general de "lecciones". Mantén cortos los archivos de primera lectura; cada línea adicional debe ganarse su lugar.

## Paso 4: Verifica las correcciones reversibles donde apliquen

Prueba una verificación automatizada con una muestra que debe dispararla y una que no. Abre la instrucción revisada en el lugar donde el lector la encontrará. Ejecuta el script nuevo. Reporta como sin verificar cualquier corrección que no pudiste comprobar. Los cambios fuera del proyecto (la configuración personal de alguien, las plantillas de otro equipo) se proponen con el texto exacto, no se hacen.

## Paso 5: Reporta

Una línea por elemento: el incidente, su causa, la corrección, cómo se verificó. Cuando nada amerita un cambio, "no se justifica ningún cambio de configuración" es un resultado válido y mejor que una regla que nunca se va a disparar. No agregues compuertas de aprobación que el dueño no querría atravesar: una verificación que pregunta demasiado entrena un sí reflejo.

## Paso 6: Conserva las correcciones donde viven

Una corrección a una guía compartida va en las instrucciones propias del proyecto, no en una edición a la copia compartida, que se sobrescribiría con su próxima actualización. Si el dueño quiere reportar el problema a quien mantiene la guía, redáctalo con el texto y el comprobante, sin identificadores de sesión, rutas ni datos personales, y deja el envío al dueño.

## Cómo saber que funcionó

- Cada corrección nombra el momento del que vino y su estado de verificación.
- Se prefirió la automatización a la prosa donde pudo sostener la corrección.
- Ninguna regla se eliminó sin la decisión del dueño.
- La siguiente sesión o periodo no choca con la misma fricción, o el reporte dice "no se justifica ningún cambio de configuración" con la razón.
