# Scripts de investigación de mercado

Propósito: ayudantes de línea de comandos para calificar alternativas, listar citas y dimensionar grupos aproximados de usuarios. Python 3.9 o posterior sin dependencias (solo la biblioteca estándar), sin red y sin escribir nada en disco.
Úsalo cuando: quieras una primera pasada repetible que luego contrastas con la evidencia; ninguno de estos reemplaza la lectura de la fuente.

Ejecuta cada uno con `python -I <script> --help`; todos traen un `--sample` integrado.

| Script | Qué hace | Llamada típica | Códigos de salida |
|---|---|---|---|
| `scripts/weighted_matrix.py` | Calificación ponderada por nombre a partir de un CSV de calificaciones por dimensión; rangos por celda; marca el desacuerdo entre calificadores de más de dos puntos; ventaja y brecha frente a tu propia fila | `python -I scripts/weighted_matrix.py scores.csv --weights "ux=20,features=25,pricing=15" --self "Our product"` | 0, 2 entrada incorrecta |
| `scripts/extract_citations.py` | Lista identificadores, direcciones web, menciones de autor-año y entradas numeradas, combinados y tipificados; deja vacíos los campos desconocidos | `python -I scripts/extract_citations.py paper.txt --json` | 0, 2 ilegible |
| `scripts/segment_users.py` | Arquetipos aproximados (avanzado, de negocio, casual, móvil primero) a partir de una lista JSON de usuarios, con tamaños, principales dolores y confianza | `python -I scripts/segment_users.py users.json` | 0, 2 entrada incorrecta |

## Formas de entrada

- **CSV de calificaciones:** la primera columna es el nombre; las demás columnas numéricas son dimensiones (de 1 al máximo, por defecto 10); columna opcional `scorer` para varias personas que califican la misma fila. Las ponderaciones son porcentajes y se reescalan.
- **JSON de usuarios:** una lista; los campos que se usan son `usage_frequency`, `features_used`, `primary_device`, `usage_context`, `tech_proficiency`, `pain_points`. Quita nombres y datos de contacto antes de guardar el archivo (`/pm:legal-privacy`).
- **Texto para citas:** texto plano del documento.

## Límites

- La matriz solo multiplica los números que le das; las ponderaciones y los rangos son convenciones que se acuerdan primero, y las reglas de calificación están en `references/competitive-teardown.md`.
- Los patrones de citas no detectan estilos poco comunes y pueden coincidir por accidente con palabras en mayúscula; revisa la lista y luego sigue `references/research-summaries.md`.
- Las reglas de arquetipos son rudimentarias. Una persona necesita al menos dos fuentes de datos y una verificación de validez (`references/research-plan.md`).

## Cómo saber que funcionó

- Cada script se ejecuta con `--help` y `--sample` sin errores.
- Los resultados usados en un entregable nombran el archivo de entrada y su fecha.
- Las calificaciones, citas y grupos se contrastaron con la evidencia de fondo antes de usarse.
