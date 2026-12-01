# El archivo de entrada del proyecto para personas y agentes

Propósito: un patrón para el único archivo que todo colaborador, humano o agente de IA, lee primero: lo que eligió el dueño, dónde están los documentos y qué abrir para cada tipo de tarea.
Úsalo cuando: inicias un producto, se lo entregas a una persona o agente nuevo, reestructuras instrucciones dispersas, o un agente ignoró una regla que tenía.

## Principio

Una regla solo se cumple si el lector la encuentra en el momento en que aplica. El archivo de entrada **enruta**: lleva lo que toda sesión necesita y apunta a la profundidad en otro lado. Un resumen de un documento dentro del archivo de entrada es una segunda copia que se queda vieja; lleva una oración y un apuntador en su lugar.

```
archivo de entrada (se lee siempre)  enruta; solo lleva lo que toda sesión necesita
 └ filas de ruteo: "cuando estés…"   la regla fácil de pasar por alto, y qué abrir
    └ documentos de trabajo          procedimiento, profundidad, plantillas
       └ evidencia                   logs, decisiones, comprobantes
```

## Qué contiene el archivo de entrada

1. **Decisiones del dueño, una vez, con fecha, en sus palabras:** idioma y voz, quién aprueba qué, qué necesita visto bueno, nivel de revisión, quién revisa, qué queda fuera de alcance. Precedencia cuando las fuentes difieren: la instrucción vigente del dueño, luego este archivo, luego los valores personales por defecto y luego los de las skills.
2. **Un índice de documentos:** cada documento vivo (fuente única de verdad, registros, plan, registro de decisiones), su rol dueño y su ruta. Un documento vivo por tema.
3. **Filas de ruteo** (abajo).
4. **Rutas permitidas y límites:** dónde se permite editar, qué es de solo lectura, qué herramientas o canales están prohibidos.
5. **Estatus en tres líneas como máximo:** etapa actual, qué se entregó, qué espera a quién. La narrativa va al log.

## Filas de ruteo

| Cuando estás... | La regla que aplica | Abre |
|---|---|---|
| escribiendo un mensaje al patrocinador o cliente | Solo borrador; sin cifras en mensajes ejecutivos; causa antes que impacto | plan de comunicación, reglas de voz |
| registrando un riesgo | Causa, evento, efecto; dueño y fecha de revisión | registro de riesgos |
| cambiando el plan | Actualiza cada pieza derivada | skill de registros, lista de propagación |
| leyendo un documento que discrepa de otro | Reporta ambos; el dueño elige | registro de decisiones |
| diciendo que un hito está terminado | Evidencia que viste, no un estatus | criterios de aceptación, registro de aprobaciones |

- Clasifica las filas por el momento, con las palabras que usaría una persona, no por etiqueta de tema.
- En la columna de la regla pon solo la parte fácil de pasar por alto, una o dos líneas.
- Varias filas pueden aplicar a la vez: abre cada una que coincida y reábrelas al inicio de cada tarea.
- Todo archivo debe ser alcanzable desde el archivo de entrada el día en que se crea; busca huérfanos en cada liberación del conjunto de documentos.

## Mantenimiento

- **Cita la falla antes de agregar una regla:** fecha y qué pasó. Una regla sin comprobante es una opinión.
- **Una entra, una sale:** ajusta o reemplaza antes de agregar. Solo el dueño elimina el texto de una regla; propónlo en su lugar.
- **Léelo de arriba abajo en cada hito:** ¿hay algo obsoleto, duplicado o que solo se necesita en un área (muévelo a esa fila)?
- **Prosa o verificación:** si el cumplimiento depende de la memoria en el momento decisivo, conviértelo en una verificación (`references/guardrails.md`).
- **Verifica que cargue:** después de cambiarlo, pide a una sesión nueva que cite una regla que solo este archivo contiene.
- Mantén un solo archivo maestro. Si una herramienta también lee un segundo archivo de instrucciones, haz que el segundo apunte al primero en lugar de divergir.

## Cómo saber que funcionó

- Un colaborador nuevo con solo este archivo encuentra el documento correcto para cada tarea mediante una fila de ruteo.
- Cada regla lleva una fecha y una razón, y cada documento es alcanzable desde el índice.
- El estatus ocupa tres líneas como máximo y ninguna narrativa.
