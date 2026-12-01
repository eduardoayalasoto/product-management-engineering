# Datos de muestra (conjuntos de datos ficticios)

Propósito: generar datos falsos realistas para desarrollo, pruebas, demos y prototipos, con un script para poder regenerarlos con otros parámetros.
Úsalo cuando: un equipo necesite datos antes de que existan los reales, los escenarios de prueba necesiten filas (`references/test-scenarios.md`) o un demo deba contar una historia. Nunca incluyas datos personales reales.

## Procedimiento

1. **Define el conjunto de datos.** Entidades (usuarios, pedidos, eventos, productos); columnas con tipos y restricciones; número de filas (por defecto 100); relaciones entre tablas; distribuciones ("80% en el plan gratuito"); restricciones de realismo (correos únicos, fechas cronológicas).
2. **Elige la salida:** CSV (funciona en todas partes), JSON (pruebas de API, front end), inserts de SQL (poblar una base de datos de prueba) o un script generador (reproducible, ajustable).
3. **Genera con un script.** Escribe un programa que construya los datos, ejecútalo y produce el archivo. Usa valores realistas, no cadenas aleatorias: nombres verosímiles, formato de correo válido, fechas creíbles.
4. **Respeta las reglas:** identificadores únicos; consistencia de llaves foráneas; orden cronológico; restricciones de negocio; distribuciones especificadas; cardinalidad realista (1,000 usuarios no viven en 1,000 ciudades); distribuciones de precios realistas en lugar de aleatorias uniformes.
5. **Valida:** conteos, unicidad, reglas de nulos, cumplimiento de restricciones, distribución dentro de la tolerancia. Reporta lo que se verificó.
6. **Entrega** con el esquema, una muestra de cinco filas, los archivos y una nota de inicio rápido.

## Esqueleto del script (independiente del lenguaje)

```
config: número de filas, nombre de salida, semilla aleatoria
generadores de columnas: id (prefijo + contador con ceros a la izquierda), nombre, correo, marca de tiempo, categoría (elección ponderada), monto (distribución sesgada)
generate(): recorre las filas, aplica restricciones entre columnas (por ejemplo categoría X solo con calificación 1-3)
save(): escribe encabezado y filas de CSV, o JSON, o inserts de SQL
main: generar, guardar, imprimir cuántos registros se escribieron
```

Usa una semilla fija para que las ejecuciones sean repetibles; expón el número de filas y las distribuciones como parámetros.

## Diseño de la entrega

```
Conjunto de datos generado: <descripción>. Filas, columnas, formato
Esquema: columna | tipo | restricciones | distribución
Muestra: primeras 5 filas
Archivos: archivo de datos y script generador
```

## Ejemplo de especificación (solo la forma)

Retroalimentación de clientes: id, nombre del cliente, correo, fecha dentro de los últimos 90 días, calificación 1-5, categoría (error, solicitud de funcionalidad, queja, elogio), texto, línea de producto. Restricciones: calificaciones sesgadas (40% cinco estrellas, 30% cuatro, 20% tres, 10% una o dos); los errores solo con calificaciones 1-3; las solicitudes de funcionalidad solo con calificaciones 3-5; dominios de correo realistas.

## Buenas prácticas

- Haz que los datos de demo cuenten una historia: una tendencia estacional, un problema de retención, un segmento de usuarios avanzados.
- Ofrece seguimientos: más columnas, un conjunto más grande, tablas relacionadas (pedidos de estos usuarios), consultas de análisis.
- Guarda los datos y el script en la ubicación de datos de prueba del proyecto; no los mezcles con producción.

## Cómo saber que funcionó

- Los datos cargan sin errores y cumplen las restricciones indicadas.
- Ejecutar el script otra vez con la misma semilla produce el mismo archivo.
- Ningún valor corresponde a una persona real.
