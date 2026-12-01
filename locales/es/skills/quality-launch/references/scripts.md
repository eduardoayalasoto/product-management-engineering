# Scripts

Propósito: tres ayudantes en Python 3.9+ con biblioteca estándar que hacen repetibles las partes mecánicas de la revisión y la versión. Ninguno usa la red, ninguno edita un archivo del producto y cada uno se ejecuta con `python -I <script> --help`. Cada uno está adaptado de un proyecto con licencia MIT; consulta NOTICE.md.

Úsalo cuando: necesitas el sujeto de una ronda de revisión calculado en lugar de descrito, un registro de ejecución de versión creado o verificado, o verificar que existan las pruebas citadas por un mapa de cobertura.

## review_subject.py

Escribe todo lo que un revisor nuevo debe leer, a partir del historial de versiones, en un solo archivo dentro del directorio git del repositorio (nunca se confirma), e imprime su ruta y su conteo de líneas.

```
python -I scripts/review_subject.py --cwd <repo> --subject <range> [--net] [--exclude GLOB ...] [--out FILE]
```

- `--subject` es `A..B`, `<sha>^!`, o una referencia de cabeza sola (todo el historial: cada archivo que contiene la cabeza más cada línea que su historial eliminó, para una primera versión; el primer commit se incluye).
- El archivo siempre termina con el árbol sin confirmar: los cambios con seguimiento y cada archivo sin seguimiento con su contenido hasta un tope de tamaño, porque un archivo sin seguimiento es la forma en que un cambio queda sin revisar.
- Un rango que contiene merges recibe el diff acumulado, ya que un registro con parches oculta lo que cambió un merge. `--net` reemplaza los parches por commit con el diff acumulado (para código escrito y luego eliminado dentro del rango). `--exclude` es repetible y deja fuera las rutas que no son el cambio.
- Rechaza un rango vacío con un árbol limpio (nada en el rango no es nada que revisar), advierte cuando los archivos sin seguimiento dominan y fija las opciones de lectura neutrales (sin color, sin referencias reemplazadas, umbral de archivo grande elevado) para que la configuración personal no pueda cambiar lo que lee el revisor.
- Da el archivo al revisor con el encargo de cinco partes (`references/independent-review.md`); bórralo cuando termine la ronda.

## release_log.py

Crea y verifica el registro "Release run" de `references/release-runbook.md`.

```
python -I scripts/release_log.py new --version 1.4.0 [--steps FILE] [--out FILE]
python -I scripts/release_log.py check LOG.md
```

- `new` imprime un checklist numerado (`- [ ] 3. step | evidence:`). Los quince pasos predeterminados son genéricos; `--steps` toma un paso por línea para usar los tuyos.
- `check` termina con código 1 cuando un paso está abierto, marcado sin evidencia, o marcado `[~]` sin una razón después de `skipped:`. Una versión no está cerrada mientras termine con código 1.

## coverage_check.py

Una primera pasada mecánica de la verificación del mapa de cobertura de `references/coverage-map.md`; no escribe nada y no ejecuta pruebas.

```
python -I scripts/coverage_check.py MAP.md [--root DIR] [--require-evidence-line]
```

- Recolecta las rutas entre acentos graves que parecen archivos de prueba y reporta las que faltan bajo `--root` (predeterminado: la carpeta del mapa).
- Reporta las filas de tabla marcadas "existing" que no citan ninguna ruta de prueba y, con la opción, una línea "Evidence as of" ausente cerca del inicio.
- No puede saber si una prueba afirma la regla; esa lectura sigue siendo trabajo del revisor (`references/derive-tests.md`, modo de verificación).

## Cómo saber que funcionó

- Cada script imprime su uso con `python -I <script> --help` y termina con código 0.
- El archivo de sujeto de una ronda de revisión lista los archivos sin seguimiento del árbol de trabajo, y `release_log.py check` termina con código 0 solo cuando cada paso tiene evidencia o una omisión registrada.
- `coverage_check.py` termina con código 1 cuando el mapa cita una prueba que no existe.
