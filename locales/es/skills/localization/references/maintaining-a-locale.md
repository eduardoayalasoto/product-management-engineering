# Mantener una configuración regional

Propósito: mantener honesta una traducción con el tiempo, dado que la fuente en inglés sigue cambiando.
Úsalo cuando: los archivos en inglés cambiaron, `status` muestra archivos obsoletos o faltantes, o estás por publicar o entregar una configuración regional.

## Rutina

1. **Encuentra la desviación:** `python scripts/i18n.py status <code> -v` enumera los archivos obsoletos (el inglés cambió después del último `stamp`), los faltantes (nuevos en inglés) y los sobrantes (traducción sin fuente).
2. **Planea solo la diferencia:** `python scripts/i18n.py tasks <code>` arma lotes solo con los archivos faltantes y obsoletos. Un `SKILL.md` obsoleto suele ser una tabla de Referencias que cambió: una edición pequeña, no una retraducción completa, cuando solo se agregaron filas.
3. **Traduce y verifica:** aplica `references/translation-rules.md` y luego `python scripts/i18n.py check <code>`.
4. **Sella** los archivos que ahora coinciden con el inglés: `python scripts/i18n.py stamp <code>`. Nunca selles un archivo que no revisaste: el sello es una afirmación de que la traducción está al día.
5. **Elimina los sobrantes:** una traducción cuya fuente desapareció se borra.

## Compuerta de un lanzamiento

| Compuerta | Comando | Se aprueba cuando |
|---|---|---|
| Estructura | `i18n.py check <code>` | Sin problemas |
| Actualidad | `i18n.py status <code> --strict` | Código de salida 0: nada faltante ni obsoleto |
| Ejecución | `registry_list` sobre cada plantilla de registro traducida | Se leen las filas de ejemplo |

Una configuración regional puede publicarse incompleta: `install` recurre al inglés archivo por archivo. Indica la cobertura en el README de la configuración regional y en `meta.json` (`status`).

## Quién traduce

Personas, o el agente `translator` con las instrucciones de un lote de `tasks`. Quien traduzca, un segundo lector (persona o asistente que no tradujo) muestrea un lote por lanzamiento contra el inglés: significado, enlaces, encabezados y tono contra la guía de voz.

## Cómo saber que funcionó

- Después de un cambio en inglés, la diferencia se traduce dentro del lanzamiento, `status --strict` sale con 0 y el sello está actualizado.
- Ningún archivo traducido está sellado sin haber sido verificado.
- La cobertura y el estado de la configuración regional se indican donde los usuarios puedan verlos.
