# User story mapping

Propósito: desplegar el recorrido del usuario como un mapa de dos dimensiones para que el equipo vea el producto completo, encuentre brechas y corte versiones que entreguen cada una una experiencia de punta a punta.
Úsalo cuando: un backlog plano esconda el panorama general, deba cortarse una primera versión o un equipo necesite una vista compartida del alcance entre roles y pasos.

## Estructura

| Capa | Qué contiene |
|---|---|
| Columna vertebral (fila superior) | Las grandes actividades del usuario, de izquierda a derecha en el orden en que ocurren (por ejemplo buscar, elegir, pagar, recibir) |
| Pasos | Bajo cada actividad, los pasos que la componen, aún en orden temporal |
| Historias (columnas) | Bajo cada paso, historias apiladas por prioridad: arriba lo imprescindible, abajo lo deseable |
| Cortes de versión (líneas horizontales) | Una línea que cruza todo el mapa; todo lo que queda arriba se libera junto |

Lee el mapa de izquierda a derecha para la narrativa y de arriba abajo para la prioridad.

## Procedimiento

1. **Plantea:** un segmento, una meta o un trabajo (`/pm:discovery`, jobs to be done). Un mapa por meta.
2. **Cuenta la historia:** cada participante escribe en tarjetas los pasos que da el usuario; acomódalos en orden temporal; une los duplicados; agrúpalos en actividades. Incluye otros roles (administración, soporte) como carriles si importan.
3. **Explora cada paso:** agrega variaciones, excepciones, alternativas y rutas de error como historias debajo. Pregunta qué podría salir mal y quién más participa.
4. **Busca brechas:** un paso sin historias, una actividad sin responsable, un traspaso sin historia.
5. **Prioriza en vertical** dentro de cada paso: la versión más simple que permita al usuario superar el paso va arriba.
6. **Corta versiones en horizontal.** Traza la primera línea de modo que cruce todas las actividades con el camino funcional más delgado (un esqueleto caminante, walking skeleton). Nombra cada corte por el resultado que permite lograr a un usuario y el aprendizaje que habilita. Los cortes posteriores agregan alternativas, comodidad y escala.
7. **Verifica cada corte:** ¿puede un usuario real completar la meta? ¿Qué métrica se mueve? ¿Qué supuesto pone a prueba (`/pm:discovery`)?
8. **Convierte el mapa en un backlog:** las historias conservan su posición como orden y llevan la etiqueta del corte; escribe los criterios de aceptación cuando una historia esté por entrar a un sprint (`references/user-stories.md`, `references/backlog-refinement.md`).

## Diseño de la salida

```
Meta: <segmento y meta>
Columna vertebral: actividad 1 | actividad 2 | ...
Pasos e historias:   (prioridad de arriba abajo)
Corte 1: <resultado> -> historias ...
Corte 2: <resultado> -> historias ...
Brechas y preguntas
```

Preséntalo como una tabla o un diagrama; una línea por tarjeta.

## Errores comunes

- Mapear funcionalidades en lugar de pasos del usuario.
- Un primer corte que es solo una capa (toda la base de datos, ninguna pantalla); corta caminos verticales delgados.
- Tratar el mapa como definitivo; actualízalo después de cada versión y cada entrevista.

## Cómo saber que funcionó

- El corte 1 permite a un usuario completar la meta de punta a punta, aunque sea de forma rudimentaria.
- Cada corte tiene un resultado nombrado y una métrica que debería mover.
- El mapa produjo al menos una historia o una pregunta que nadie había enumerado antes.
