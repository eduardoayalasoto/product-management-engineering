# Roadmap de resultados

Propósito: reescribir un roadmap de funcionalidades y fechas como resultados, de modo que diga qué cambia, para quién y cómo se mide, dejando abierta la solución.
Úsalo cuando: un roadmap sea una lista de funcionalidades, la audiencia necesite el porqué o necesites una vista ahora, siguiente, después ligada a las metas.

Los roadmaps centrados en productos entregables crean una falsa precisión y alinean a los equipos en torno a funcionalidades; los roadmaps centrados en resultados nombran el problema del cliente y el valor de negocio esperado y permiten una ejecución flexible.

## Procedimiento

1. **Acepta el roadmap actual** en cualquier forma (lista de funcionalidades, ahora/siguiente/después, plan trimestral, hoja de cálculo, imagen). Extrae por elemento: nombre, descripción, plazo, contexto.
2. **Entiende el contexto:** metas del periodo, la audiencia (ejecutivos, ingeniería, clientes, consejo) y el formato preferido (ahora, siguiente, después; trimestral; línea de tiempo).
3. **Transforma cada elemento.** Pregunta: ¿qué resultado intenta lograr esto? ¿Qué problema del cliente? ¿Qué métrica de negocio mejora? ¿Hay una mejor forma de llegar al mismo resultado? Pregunta "¿y qué?" hasta llegar al valor real para el cliente o el negocio. Después:
   - Identifica el producto entregable (la funcionalidad o el proyecto).
   - Descubre el resultado (por qué; qué cambia).
   - Reescribe como un enunciado de resultado:

> Permitir que **<segmento>** logre **<resultado>** para que **<impacto de negocio>**.

   - Agrupa los elementos que sirven a un mismo resultado en una sola iniciativa; agrega una métrica de éxito a cada resultado.
   - Los elementos que no sirven a ningún resultado: pide al responsable que los justifique o baja su prioridad.

4. **Ejemplos de antes y después:** "Construir inicio de sesión único" se convierte en "Reducir la fricción de onboarding para cuentas grandes: 50% menos tiempo al primer valor". "Rediseñar el tablero" se convierte en "Ayudar a los usuarios frecuentes a encontrar conclusiones más rápido: 30% menos tiempo a la conclusión". "Agregar exportación de archivos" se convierte en "Permitir que los equipos compartan datos fuera del producto: 25% más reportes compartidos".
5. **Agrega contexto estratégico:** cómo se alinean los resultados con la estrategia, los supuestos sobre las necesidades del cliente, ventanas flexibles (trimestres, no fechas exactas).

## Diseño

```
Roadmap de resultados: <producto>, <periodo>. Temas estratégicos: <2-3>
Ahora (trimestre actual), por tema: resultado | métrica de éxito | iniciativas clave | estado
Siguiente (próximo trimestre): resultado | métrica de éxito | iniciativas clave | confianza
Después: resultado | métrica de éxito | iniciativas clave | dependencias
Notas de transformación: elemento original | resultado | por qué este planteamiento
Qué cambió: cómo se desplazó la narrativa
```

## Reglas

- Un resultado es comprobable y medible y tiene un estado de terminado claro.
- Varios productos entregables pueden servir a un resultado; así se pretende.
- Las versiones ejecutivas muestran solo resultados; las versiones de ingeniería pueden enumerar entregables bajo cada resultado.
- Los elementos de "Después" son menos específicos: resultados sin soluciones comprometidas.
- Fechas: ventanas, salvo que exista un compromiso con un tercero, en cuyo caso es un hito que indica qué se demuestra y quién lo confirma (`/pm:definition`).

## Después de la transformación

Ofrece agregar alineación con metas (`references/okrs.md`), identificar riesgos de los elementos de "ahora" (`/pm:risks`) o preparar una presentación para la audiencia (`/pm:stakeholders`).

## Cómo saber que funcionó

- Cada fila del roadmap nombra un segmento, un resultado y una métrica, y ninguna fila es solo el nombre de una funcionalidad.
- Los entregables sin un resultado se justificaron o se bajaron de prioridad.
- Las filas de "Después" no tienen una solución ni una fecha comprometidas.
