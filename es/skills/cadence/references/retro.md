# Retrospectiva

Propósito: conducir una retrospectiva estructurada que convierta lo que vivió el equipo en dos o tres mejoras que alguien posee y verifica.

Úsala cuando: cierra un sprint o iteración, se alcanza un hito, o el equipo pregunta "¿por qué sigue pasando esto?".

## Insumos

Lee primero, si existen: el plan del periodo, datos de velocidad o throughput, notas de bloqueos, notas de los dailies, respuestas de encuestas o extractos de chat, y las acciones de la retro anterior. Indica el periodo y las personas cubiertas.

## Paso 1: Elige un formato

| Formato | Preguntas | Elígelo cuando |
|---|---|---|
| Start / stop / continue | ¿Qué deberíamos empezar? ¿Qué deberíamos dejar? ¿Qué funciona y se queda? | Por defecto; sesiones cortas; equipos nuevos en retros |
| 4L | Lo que gustó, lo aprendido, lo que faltó, lo que se anheló | El equipo necesita espacio para emociones y aprendizaje, no solo proceso |
| Velero | Viento (lo que nos impulsa), ancla (lo que nos frena), rocas (riesgos adelante), isla (la meta) | Un hito o un tramo largo; el equipo necesita ver juntos los riesgos y la dirección |

Rota los formatos cuando las respuestas empiecen a repetirse. Mantén el mismo formato en dos retros seguidas solo cuando estés dando seguimiento a un cambio específico.

## Paso 2: Recoge antes de discutir

Si aún no hay retroalimentación, recógela primero de forma anónima para que la voz más senior o más fuerte no marque la agenda. Dos mecanismos ligeros: una calificación de ánimo del 1 al 5 y elementos escritos sobre "salió bien" y "no" que los demás puedan votar a favor. El método está en `references/anonymous-input-and-voting.md`.

## Paso 3: Agrupa la retroalimentación en bruto por temas

- Une los elementos que dicen lo mismo; conserva el conteo de cuántas personas plantearon cada uno.
- Ordena los temas por frecuencia y luego por el costo de dejarlos como están.
- Anota el sentimiento: frustración, energía, confusión. Un tema planteado por una persona con mucha carga emocional puede importar más que uno leve planteado por cinco.
- Separa causas de síntomas: "revisiones tardías" puede ser síntoma de una propiedad poco clara.

## Paso 4: Revisa el desempeño del periodo

- ¿Se logró la meta, se logró en parte o se falló?
- Trabajo comprometido frente a completado. ¿El equipo se sobrecomprometió o se subcomprometió, y por qué?
- Bloqueos: qué bloqueó, por cuánto tiempo, cómo se resolvió y qué lo habría desbloqueado antes.
- Colaboración: traspasos que funcionaron, traspasos que se atoraron, decisiones que tardaron demasiado.

## Paso 5: Convierte los temas en acciones

Como máximo tres acciones. Más no se van a hacer.

| Prioridad | Acción | Dueño | Fecha límite | Señal de que funcionó |
|---|---|---|---|---|
| 1 | Una mejora específica y asignable | Rol o persona | Fecha | Lo que observarás si funcionó |

Reglas: toda acción es específica, tiene un dueño, tiene una fecha y tiene una señal. Si un tema no tiene una acción factible, regístralo como restricción conocida y a quién se le informa. Las acciones van al plan o al gestor de tareas, no solo a la minuta.

## Paso 6: Revisa las acciones de la retro anterior

| Acción anterior | Estatus (hecha, en curso, sin iniciar, descartada) | Qué pasó |
|---|---|---|

Una acción que no se hizo se arrastra con nueva fecha y una razón, o se descarta de forma explícita. Nunca dejes que desaparezca.

## Plantilla de resumen

```
## Retrospectiva: [periodo] - [fecha]

### Desempeño
- Meta: lograda / en parte / fallida
- Comprometido: [x] | Completado: [y]

### Temas clave
1. [Tema] - [resumen en una línea] - planteado por [n]

### Acciones
1. [Acción] - [dueño] - [fecha] - [señal]

### Arrastre de la última retro
- [Acción] - [estatus]
```

## Tono

Constructivo: el objetivo es mejorar, no culpar. Habla del proceso y del sistema, no de individuos. Usa roles en la salida escrita salvo que el equipo pida nombres.

Si la misma fricción regresa retro tras retro, pasa a `references/retro-to-improvement.md` y cambia la configuración de trabajo misma.

## Cómo saber que funcionó

- El resumen lista como máximo tres acciones, cada una con dueño, fecha y señal.
- Cada acción de la retro anterior muestra un estatus.
- La retroalimentación se recogió antes de la discusión, no solo se dijo en la sala.
- Las acciones aparecen en el plan o gestor de tareas el mismo día.
