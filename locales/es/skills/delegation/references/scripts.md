# Scripts verificadores para instrucciones de agentes y máquinas Windows

Propósito: cuatro scripts pequeños de Python con la biblioteca estándar que verifican de qué depende un agente delegado o de larga duración: qué tan grandes son sus archivos de instrucciones, si algo que debería leer es inalcanzable, si los archivos de texto se dañaron en silencio y qué le pasó realmente un shell a un programa.

Úsalo cuando mantengas archivos de instrucciones (`references/agent-instructions.md`), ejecutes agentes en Windows (`references/windows-shell.md`) o quieras una verificación barata en una puerta de pruebas.

## Scripts

Los cuatro están en `scripts/`, requieren Python 3.9 o posterior, usan solo la biblioteca estándar, no hacen llamadas de red e imprimen su uso con `python -I <script> --help`. Ejecútalos con `-I` (modo aislado) para que nunca se importe un módulo suelto del directorio de trabajo. Copia un script al repositorio que estás verificando y ejecuta esa copia en la puerta.

| Script | Qué hace | Códigos de salida |
|---|---|---|
| `scripts/check_budgets.py` | Lee `budgets.json` en la raíz del repositorio (un mapa de una ruta o patrón glob a un límite de palabras). Cuenta palabras por archivo, falla cuando un archivo excede su límite o una llave no coincide con ningún archivo, y lista cada marcador `(review YYYY-MM)` cuyo mes ya pasó para que la regla se vuelva a ganar o se elimine | 0 todo dentro del presupuesto; 1 excede el presupuesto, llave sin coincidencia, o `budgets.json` faltante o ilegible |
| `scripts/check_reachable.py` | Parte de los archivos de entrada que carga cada sesión (`AGENTS.md` por defecto; pasa `--entry` para otro nombre), sigue enlaces markdown, rutas entre acentos graves e importaciones `@file.md`, y reporta los archivos markdown bajo los directorios de alcance a los que ninguna cadena llega. Una referencia a un directorio llega a su `README.md`, `SKILL.md` o `INDEX.md`, o si no, a sus archivos `.md` directos | 0 todo alcanzable (o `--why` encontró una cadena); 1 archivos inalcanzables (o `--why` no encontró ninguna); 2 error de uso |
| `scripts/check_text.py` | Marca mojibake (UTF-8 decodificado como página de códigos de Windows y vuelto a escribir), una marca de orden de bytes UTF-8, finales de línea CRLF, retornos de carro sueltos y UTF-8 inválido. Omite archivos binarios. Nunca repara el mojibake; `--fix-crlf` convierte CRLF a LF y no cambia nada más | 0 sin problemas; 1 al menos un archivo tiene un problema |
| `scripts/probe_argv.py` | Imprime un objeto JSON con los argumentos que recibió el programa, su directorio de trabajo y las codificaciones de sus tuberías, para medir qué le hizo un shell a un comando | siempre 0 |

### Uso

```
python -I scripts/check_budgets.py --root . [--today YYYY-MM]
python -I scripts/check_reachable.py <repo> [--entry FILE] [--scope DIR] [--exclude GLOB] [--why FILE]
python -I scripts/check_text.py FILE_OR_DIR ... | --changed [REPO] | --fix-crlf FILE ... | --self-test
python -I scripts/probe_argv.py <the same arguments the real command gets>
```

- **check_budgets.** Ejemplo de `budgets.json`: `{"AGENTS.md": 3000, "docs/payments.md": 1000}`. Un archivo que coincide con varias llaves toma la primera. Las fechas de revisión vencidas se reportan pero no hacen fallar la ejecución, así que una sola ejecución las lee todas. Úsalo para que los archivos de instrucciones no crezcan sin que nadie lo note; el presupuesto del archivo que siempre se carga es el que importa (`references/agent-instructions-rules.md`).
- **check_reachable.** Valores por defecto: entrada `AGENTS.md` (repite `--entry` para otras); alcance `docs/` y `knowledge/` donde existan. Usa `--exclude` para archivos de datos como capturas en bruto, `--scope` repetible para otras carpetas y `--why docs/TESTS.md` para imprimir la cadena que llega a un archivo. Cada archivo inalcanzable necesita una referencia desde el archivo que un agente tiene abierto cuando la regla aplica, o se propone al dueño para retirarlo (`references/agent-instructions-router.md`).
- **check_text.py.** `--changed` revisa los archivos modificados y sin seguimiento de un repositorio (requiere git). `--crlf-ok .bat,.cmd` lista las extensiones donde se acepta CRLF (por defecto `.bat` y `.cmd`). `--self-test` ejecuta casos integrados que muestran cada detector disparándose y los casos limpios quedándose callados. Cuando reporte mojibake, restaura el archivo desde la última versión buena y rehaz la edición; no intentes revertir la codificación.
- **probe_argv.py.** Colócalo donde iría el programa real, en el mismo shell con los mismos argumentos, por ejemplo un argumento con barra inicial para ver la conversión de rutas de Git Bash o un token `-c.section.key=value` sin comillas para ver si PowerShell lo divide (`references/windows-shell.md`).

## Cómo saber que funcionó

- `python -I scripts/check_text.py --self-test` imprime PASS para cada caso y `0 failure(s)`.
- Un archivo deliberadamente demasiado grande hace que `check_budgets.py` termine con 1 y nombre el archivo; un archivo al que nada enlaza hace que `check_reachable.py` termine con 1 y lo nombre.
- `probe_argv.py` ejecutado en el shell que usa tu agente imprime los argumentos exactamente como pretendías que llegaran.
