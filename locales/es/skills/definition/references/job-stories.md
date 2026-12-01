# Job stories

Propósito: expresar los elementos del backlog mediante la situación, la motivación y el resultado de la persona, en lugar de un rol, con criterios de aceptación que prueben que se alcanza el resultado.
Úsalo cuando: el contexto y el disparador importen más que quién es el usuario, el equipo trabaje con jobs to be done (`/pm:discovery`) o las historias basadas en roles suenen genéricas.

## Formato

`Cuando <situación>, quiero <motivación>, para poder <resultado>.`

- Situación: el disparador o la circunstancia, observable y específica.
- Motivación: lo que quieren hacer en ese momento, sin detalle de solución.
- Resultado: lo que les importa lograr, en palabras medibles cuando sea posible.

## Procedimiento

1. Identifica las situaciones que disparan la necesidad (a partir de entrevistas u observación).
2. Define la motivación detrás del comportamiento.
3. Aclara el resultado que la persona quiere.
4. Enfócate en el trabajo, no en el rol; la misma persona en dos situaciones da dos historias.
5. Escribe de 6 a 8 criterios de aceptación que validen que se alcanza el resultado, en lenguaje observable y medible.
6. Vincula los mockups de diseño o los prototipos.
7. Verifica el tamaño y la independencia como en cualquier historia (`references/user-stories.md`).

## Plantilla

```
Título: <resultado o logro del trabajo>
Cuando <situación>, quiero <motivación>, para poder <resultado>.
Diseño: <enlace>
Criterios de aceptación:
1. Se reconoce la situación (se detecta el disparador o el punto de entrada está disponible)
2. El sistema habilita la motivación
3. El avance o la retroalimentación es visible
4. El resultado se alcanza de forma eficiente (indica la medida)
5. Los casos límite se manejan con elegancia
6. Las integraciones y las notificaciones funcionan
```

## Ejemplo (solo la forma)

Cuando estoy preparando mi mesada semanal para botanas, quiero ver rápidamente cuánto he gastado hasta ahora, para poder asegurarme de no quedarme sin dinero antes del fin de semana. Criterios: una sección de resumen de gasto semanal; los totales se actualizan al registrar un gasto; una barra de progreso de 0 a 100% del presupuesto semanal; el monto restante se resalta; un registro con desglose por categoría; una notificación al 80% del presupuesto; un recordatorio al 90% el jueves por la tarde; navegación sencilla al desglose detallado.

## Verificaciones de calidad

- Sustituye el rol por la situación: si la historia se lee igual con cualquier rol, es una historia de usuario disfrazada.
- El resultado es comprobable: alguien puede decir sí o no.
- La situación salió de la evidencia, no de la imaginación; marca las inventadas como supuestos (`/pm:discovery`).

## Cómo saber que funcionó

- Cada historia nombra una situación concreta y un resultado que un probador puede confirmar.
- Los criterios cubren el reconocimiento de la situación, la acción, la retroalimentación, el resultado y los casos límite.
- Dos situaciones de la misma persona produjeron dos historias en lugar de una mezclada.
