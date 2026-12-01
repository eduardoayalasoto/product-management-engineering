# Revisión del trabajo delegado

Propósito: decidir si un resultado delegado puede aceptarse, con base en evidencia que inspeccionaste y no en el reporte del delegado.
Úsalo cuando: una persona, equipo o agente de IA devuelve un entregable, un resumen, una actualización de registro o un "terminado".

## Principio

Un reporte es una afirmación. La aceptación necesita evidencia que el revisor vio o volvió a ejecutar. Ajusta el nivel de evidencia a lo que está en juego (niveles en `/pm:records` y `/pm:quality-launch`: declarado, visto, probado, aceptado).

## Revisa en este orden

1. **¿Ocurrió el trabajo?** Abre el archivo, registro o libro; revisa fechas y autores. Una corrida sin acceso puede devolver un reporte convincente sin ningún cambio detrás.
2. **Compara con el brief.** ¿Se cumplió el objetivo? ¿Se respetó cada restricción y trampa? ¿Se respetó el alcance (nada cambió fuera de él)? ¿Se recortó algo que el brief no pidió recortar? Cuenta los elementos antes y después (filas, secciones, escenarios) para detectar borrados silenciosos.
3. **Contrasta las afirmaciones que sostienen la conclusión con fuentes primarias.** Cifras, fechas, dueños, citas. Todo lo que no tenga fuente se vuelve `[pendiente: confirmar con <rol>]`, nunca un hecho supuesto.
4. **Vuelve a ejecutar las verificaciones que nombraste.** Recalcula los totales, relee la fuente, repite los pasos. Reemplaza con tu propio resultado cualquier evidencia que escribió el delegado.
5. **Busca lo que falta.** Huecos que el delegado no señaló; casos límite; documentos derivados que ahora discrepan (`/pm:records`, propagación).
6. **Clasifica los hallazgos.** Correcciones que puedes aceptar tú mismo, decisiones de producto que solo el dueño puede tomar (mantenlas separadas), bloqueos, elementos diferidos.
7. **Decide:** aceptar, aceptar con cambios (lístalos), devolver con razones específicas, o detener. Escribe una línea de estatus con fecha arriba del traspaso.

## Evidencia requerida, por tipo de afirmación

| Afirmación | Acepta con |
|---|---|
| "Actualicé el registro o documento" | Las filas cambiadas vistas en el archivo, con fecha y autor |
| "Las cifras concilian" | Tu propio recálculo desde la fuente |
| "Un interesado estuvo de acuerdo" | La nota, mensaje o minuta donde se dijo; si no, márcalo como pendiente |
| "Una dependencia se entregó" | El artefacto recibido, visto en el lugar de destino |
| "Probado" o "validado" | La verificación que ejecutaste o el resultado que leíste; "escrito, no ejecutado" no es probado |
| "Nadie más hace esto" o "no existen datos" | Una búsqueda en fuentes primarias que puedas repetir; trátala como extraordinaria |
| "Corregido" | Comportamiento visto después del cambio; si dos correcciones fallaron, detente y repiensa la causa |

## Reglas prácticas

- No subas "acciones para el dueño" sin tocarlas: haz todas las que puedas y escala solo lo que requiere a una persona (dinero, una aprobación, un juicio de gusto).
- Una objeción de quien construye que en realidad es una decisión de producto va al dueño como decisión.
- Revisión independiente significa una persona distinta o una sesión nueva de agente que no produjo el trabajo y no ve tu argumento a favor.
- Los hallazgos de un revisor también son afirmaciones; pondera tú mismo la severidad antes de actuar.
- Cuando recibes un traspaso, conserva el texto del delegado tal como se escribió y agrega tu propia sección debajo.

## Cómo saber que funcionó

- Cada elemento aceptado cita la evidencia que inspeccionaste o volviste a ejecutar, no "el delegado dijo".
- Las correcciones, decisiones del dueño y bloqueos están listados por separado, y la línea de estatus tiene fecha.
- Ninguna cifra, dueño o fecha entró a un registro sin una fuente o una marca de pendiente.
