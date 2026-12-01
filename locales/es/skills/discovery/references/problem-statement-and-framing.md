# Problem statement, replanteamiento del problema y formato de hipótesis

Propósito: plantear el problema antes que la solución, replantearlo desde varios ángulos y convertir la dirección elegida en una hipótesis comprobable.
Úsalo cuando: llegue una solicitud en forma de solución, un equipo discrepe sobre cuál es el problema o necesites un problema y una hipótesis breves por escrito antes de que empiece el trabajo de discovery.

## 1. Problem statement

Un problem statement dice quién tiene el problema, qué intenta hacer, qué se interpone, la evidencia y el costo de dejarlo así.

| Parte | Pregunta | Forma de ejemplo |
|---|---|---|
| Quién | ¿Qué segmento, definido por trabajo o situación y no por demografía? | "Planificadores que reconstruyen a mano el calendario semanal" |
| Objetivo | ¿Qué intentan lograr? | "Publicar un calendario antes del viernes" |
| Obstáculo | ¿Qué los bloquea o los frena? | "Los insumos llegan en tres formatos" |
| Evidencia | ¿Qué sabemos de primera mano? Fuente y fecha | "7 de 9 entrevistas; conteo de etiquetas de soporte" |
| Impacto | ¿Qué les cuesta a ellos o a nosotros, en una métrica? | "Unas dos horas por semana; calendarios tardíos en 30% de las semanas" |
| No es el problema | ¿Qué queda fuera de alcance? | "Precisión del pronóstico" |

Frase plantilla: "<Quién> necesita una forma de <objetivo>, pero <obstáculo>, lo que resulta en <impacto>." Pruebas: no nombra ninguna solución, se puede demostrar que está equivocado y alguien ajeno al equipo lo entiende.

## 2. Replanteamiento del problema (replantea antes de comprometerte)

Ejecuta estos movimientos y escribe los nuevos planteamientos junto al original:

1. **Cinco porqués.** Pregunta por qué hasta cinco veces hasta llegar a una causa sobre la que el equipo pueda actuar.
2. **Alejar la mirada.** ¿Qué meta mayor persigue el usuario? Puede existir otro camino hacia ella.
3. **Acercar la mirada.** ¿Qué paso del recorrido causa la mayor parte del dolor?
4. **Voltearlo.** Plantea el objetivo contrario; ¿qué empeoraría el problema? Esto expone causas ocultas.
5. **Otro actor.** ¿Quién más tiene este problema, o lo causa?
6. **Revisión de restricciones.** ¿La restricción declarada es real o es heredada?
7. **How might we.** Convierte cada planteamiento en "¿Cómo podríamos <resultado> para <quién>?" y conserva dos o tres.

Elige un planteamiento por la evidencia (cuál tiene más respaldo de primera mano) y por el impacto, y registra los demás como descartados con la razón (`/pm:records`).

## 3. Formato de hipótesis lean

Escribe una hipótesis que un experimento pueda refutar:

> Creemos que **<cambio o solución>** para **<segmento>** logrará **<resultado>**. Sabremos que estamos en lo cierto cuando veamos **<señal medible>** dentro de **<ventana de tiempo>**.

Agrega: el supuesto más riesgoso en el que se apoya, la prueba más pequeña, el umbral que cuenta como éxito y la decisión que desencadena (continuar, cambiar, detener). Para la demanda de un producto nuevo usa la forma "al menos X% de Y hará Z" de `references/ideas-and-experiments.md`.

## Traspasos

La evidencia para la fila "Evidencia" viene de `references/interviews.md`. El problema ya planteado se convierte en la oportunidad de `references/opportunity-solution-tree.md`. Las iniciativas grandes continúan como una hipótesis de épica en `/pm:definition`.

## Cómo saber que funcionó

- El planteamiento no contiene ninguna solución y cita evidencia de primera mano con fecha.
- Se escribieron al menos dos planteamientos alternativos y uno se descartó con una razón.
- La hipótesis tiene una métrica, una ventana y una decisión asociadas.
