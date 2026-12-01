# Scripts

Propósito: documentar el ayudante de medición de color. Es Python 3.9+ con biblioteca estándar, no usa red, no escribe nada y corre con `python -I scripts/color.py --help`. Adaptado de un proyecto con licencia MIT; ver NOTICE.md.

Úsalo cuando: revisas el contraste de un par de texto, borde o gráfica, verificas que un tinte o una variante de modo oscuro conservó su tono base, o comparas paletas candidatas antes de llevar una al kit.

## color.py

```
python -I scripts/color.py "#1f2de6" "#eceefe" "#ffffff"
python -I scripts/color.py --pairs "#1f2de6/#eaf0ff" "#ffffff/#3d5cff" --min 4.5
python -I scripts/color.py --base "#1f2de6" "#eaf0ff" "#c7d0ff" --max-drift 8
```

- **Cada color** imprime su luminosidad, croma y tono en OKLCH (el tono aparece como guion cuando el croma es tan bajo que el tono no se ve); **cada par** de colores listados imprime su razón de contraste WCAG. `--pairs` mide por separado pares de primer plano y fondo.
- **`--min RATIO`** hace que el estado de salida sea 1 cuando algún par medido queda por debajo de esa razón, de modo que una prueba del kit pueda llamarlo: 4.5 para texto de cuerpo, 3 para texto grande, íconos, bordes de controles y anillos de foco.
- **`--base COLOR`** compara el tono de cada color listado con la base y marca la desviación mayor que `--max-drift` grados (8 por defecto). El método pide el tono de cada lavado, tinte y variante de modo oscuro del acento, no solo del acento, porque uno que se desvíe más de unos 8 grados de su base se lee como otro color.
- **Personas daltónicas:** antes de saturar un color de estado, compara los valores de luminosidad (L) del par; un par separado solo por el tono pierde su diferencia con el daltonismo rojo-verde, mientras que la luminosidad la conserva.
- **Neutros oscuros, paletas de catálogos y colores de marca** son candidatos hasta que se miden; registra en el README del kit los valores elegidos y sus mediciones.

## Cómo saber que funcionó

- `python -I scripts/color.py --help` imprime el uso y sale con 0.
- `python -I scripts/color.py --pairs "#777777/#ffffff" --min 4.5` sale con 1 e imprime 4.48:1; un par de negro sobre blanco sale con 0 y 21.00:1.
- Un tinte con el tono equivocado lo nombra `--base` con su desviación en grados.
