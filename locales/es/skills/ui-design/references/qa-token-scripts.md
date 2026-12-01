# Scripts de la compuerta de terminado y de tokens

Propósito: ayudantes de línea de comandos para la compuerta de terminado y para la matemática de tokens y contraste. Python 3.9 o posterior sin dependencias (solo biblioteca estándar), sin red; leen archivos y no escriben nada. La medición de color con luminosidad perceptual y desviación de tono se documenta aparte en `references/scripts.md`.
Úsalo cuando: una pantalla está por darse por terminada, o necesitas tokens iniciales o una cifra de contraste que puedas mostrar. Miden lo que se puede medir; una persona sigue juzgando el aspecto, el texto y el significado.

Corre cada uno con `python -I <script> --help`; cada uno trae un `--sample` integrado. Códigos de salida de las verificaciones: 0 sin bloqueante, 2 bloqueante, 3 entrada inválida.

| Script | Qué hace | Llamada típica |
|---|---|---|
| `scripts/finish_lint.py` | Escanea el código fuente en busca de manejadores inertes, enlaces muertos, textos de relleno, estilos de foco eliminados; advierte sobre hábitos de plantilla y desviación de colores crudos | `python -I scripts/finish_lint.py src/` |
| `scripts/state_matrix_check.py` | Revisa un CSV de superficies y estados contra los estados que exige cada tipo; reporta evidencia faltante y NA sin explicar | `python -I scripts/state_matrix_check.py states.csv --evidence-root .` |
| `scripts/rendered_audit.py` | Audita una instantánea medida (JSON) en cuanto a contraste sobre fondos compuestos, foco, nombres, objetivos y reflujo; respeta las dispensas con razones | `python -I scripts/rendered_audit.py snapshot.json --waivers waivers.csv` |
| `scripts/contrast_targets.py` | Verificaciones individuales o por lote de la razón de contraste y del tamaño de objetivo, con un puntaje simple | `python -I scripts/contrast_targets.py contrast "#767676" "#ffffff"` |
| `scripts/design_tokens.py` | Tokens iniciales a partir de un color de marca en resumen, JSON, CSS o SCSS | `python -I scripts/design_tokens.py "#0066cc" --style modern --format css` |

## Formas de entrada

- **CSV de estados:** `surface,kind,state,status,evidence,note`; los tipos son data_view, form, action, control, media, page; los estatus DONE, PARTIAL, MISSING, NA. Agrega estados requeridos con `--require kind:state`.
- **JSON de instantánea:** `viewport_width`, `page_scrolls_x` y `elements` con id, text, fg, bg_layers (de la más externa hacia adentro), opacity, font_px, bold, w, h, x, y, name, disabled, interactive, inline_in_text, focus_indicator (true, false o null si no se midió), focus_hidden, over_image. Expórtalo desde las herramientas de desarrollo del navegador o desde un script de pruebas; la lista de campos está al inicio del script.
- **CSV de dispensas:** `id,code,reason`; la razón debe nombrar una excepción de regla o un ticket.
- **JSON de lote de contraste:** `checks` con `type` contrast (fg, bg, large) o target (w, h, min).

## Límites

- El escaneo con expresiones regulares no detecta estilos de código inusuales y puede marcar texto en comentarios; suprime con un comentario `design-qa: allow` razonado solo cuando el hallazgo sea erróneo.
- El contraste es exacto para los colores dados, no para texto sobre imágenes o degradados.
- Los resultados de foco obtenidos con foco movido por script no están verificados; usa una pasada con teclado real.
- Las rampas de tokens son borradores mecánicos; revísalas a ojo y en pantallas reales.

Método: `references/design-qa.md`, `references/design-tokens.md`, `references/usability-and-accessibility-practice.md`.

## Cómo saber que funcionó

- Cada script corre con `--help` y `--sample` sin errores.
- Una aprobación cita líneas de veredicto, nombres de entradas y fechas, no resúmenes.
- Toda supresión y dispensa en el repositorio lleva una razón que se puede comprobar.
