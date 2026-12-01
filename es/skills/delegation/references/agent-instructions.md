# Escribir el archivo de entrada del proyecto para que las reglas se cumplan

Propósito: el método completo del archivo que lee primero cada sesión de una persona o de un agente de IA: su forma, sus dos secciones, cómo asegurar que se cargue, qué va dónde, los presupuestos y cómo escribir una regla. Complementa el patrón corto de `references/project-instructions.md`.
Úsalo cuando: creas o reestructuras el archivo de entrada, agregas una regla ("recuerda esto"), o un agente ignoró una regla que tenía.

## Principio

**Encuentra cada regla en el momento en que aplica.** Una regla escrita todavía no es una regla que un agente sigue. Tres hábitos: el archivo de entrada enruta y la profundidad vive donde te manda el momento; una regla que depende de la memoria en un momento decisivo se convierte en una verificación, no en una oración (`references/guardrails.md`); el archivo se mantiene en cada release y cada error se corrige en él con su recibo.

## La forma: una cadena, no un manual

```
entry file (read every session)    routes; holds only what every session needs
 └ routing rows: "when you are…"   the rule easy to miss, and what to open
    └ working documents            procedure, depth, gotchas
       └ evidence                  receipts, tables, postmortems
```

- **Enruta, no resumas.** Un resumen de un documento en el archivo de entrada es una segunda copia que se desfasa. Lleva la única oración que debe cumplirse en el momento y su referencia.
- **Ningún procedimiento aparece en dos capas;** la copia de arriba está equivocada en un mes.
- **Todo archivo es alcanzable desde el archivo de entrada el día que se crea** (`references/agent-instructions-router.md`, revisión de huérfanos).

## El archivo de entrada: dos secciones

Un preámbulo corto explica las secciones y le dice al lector que encuentre el momento en la tabla de ruteo antes de empezar.

- **Sección 1, cómo construimos (reutilizable):** propiedad y acceso, modelo de amenazas, stack y sus decisiones, pruebas y entrega, reglas de trabajo, la tabla de ruteo, mantenimiento del archivo. El siguiente producto la reutiliza; solo cambian las decisiones del dueño y el inventario de paquetes instalados.
- **Sección 2, este producto (se reemplaza por producto):** qué es, usuarios, forma, quién puede hacer qué, alcance, restricciones de datos y como máximo tres líneas de estatus.
- **La Sección 1 manda en la mecánica, la Sección 2 en el producto.** Lo que ninguna dice sigue los valores por defecto de las skills; donde estos también callan, decide y dilo en el resumen. Cuando el valor por defecto de una biblioteca choca con el archivo, gana el archivo.

**Registra una sola vez las desviaciones del dueño respecto a los valores por defecto, con fecha y con sus palabras.** Las decisiones de producto van en una sección corta junto a pruebas y reglas de trabajo; las decisiones para todos los productos van en las instrucciones personales del dueño. Registra: modelo o constructor, revisor y alternativa, listón de revisión, qué requiere un visto bueno, gusto de diseño, voz.

**Precedencia:** la instrucción vigente del dueño, luego el archivo de entrada del producto, luego las instrucciones personales, luego los valores por defecto de las skills.

**Todo revisor tiene una alternativa, nunca "ninguno".** "Un modelo nunca revisa el trabajo de su propia familia" se convierte en "prefiere otra familia; usa una sesión nueva de la familia del constructor cuando ninguna otra pueda correr".

**Gradúa las decisiones permanentes al archivo de inmediato.** La memoria de un agente no llega al constructor o revisor de otro proveedor ni a la siguiente máquina.

**Tras instalar paquetes de capacidades, registra una sola vez las decisiones, un índice de documentos y sus filas de ruteo.** Para el código existente, lee cada skill instalada que lo toque contra el código y agrega las pruebas faltantes que las skills nombran.

## Asegura que se cargue

**Mantén un archivo maestro y verifica que todo agente lo lea.** Un archivo que no se cargó falla en silencio.

- No mantengas un segundo archivo de instrucciones, o haz que su primera línea importe el maestro. Algunas herramientas dejan de leer el maestro cuando existe un segundo archivo sin esa importación.
- Las herramientas y los frameworks pueden agregar o generar estos archivos; desactiva eso, o acepta solo un archivo generado que simplemente importe el maestro. Cualquier otra cosa es un segundo archivo de instrucciones sin dueño.
- **Respeta el presupuesto de contexto de cada herramienta:** algunas leen solo la primera parte del archivo (por ejemplo 32 KiB). Pon primero las reglas de cumplimiento obligatorio, o sube el límite en la configuración de la herramienta; nombra en los briefs del constructor las secciones que quedan fuera del presupuesto. Un presupuesto de palabras por sí solo no sostiene un límite de bytes.
- **Después de cambiar el archivo, pide a una sesión nueva que cite una regla que solo este archivo contiene.**

## Dónde va cada cosa

| Qué | Dónde vive |
|---|---|
| Se necesita en cada sesión, sin un disparador que mande al lector a buscarlo | El archivo de entrada, Sección 1 o 2 |
| Se necesita solo al tocar un área | El documento de esa área, abierto por su fila de ruteo y releído al inicio de toda tarea que la toque |
| Método reutilizable | La skill instalada; los documentos del producto, las verificaciones y la automatización quedan en el repositorio del producto |
| Procedimientos y trampas del producto | El documento que abre la fila; un procedimiento ejecutado a mano una segunda vez se convierte en un script, con su comando en la fila correspondiente |
| Recibos, tablas de datos, postmortems detrás de una regla | Un archivo de evidencia, abierto solo al revisar la regla |
| Estatus actual | El plan; como máximo tres líneas en el archivo de entrada |
| Lo que entregó un release y lo que encontraron sus rondas | El historial de releases (una sección con fecha por release, nunca reescrita) |
| Una decisión que tuvo opciones | El registro de decisiones (opciones, elección, quién, por qué, fecha) |
| Paquetes instalados | El archivo de entrada: cada agente y sus paquetes; nunca supongas que otro agente carga la instalación del coordinador |
| Trabajo diferido | El backlog, cada elemento con su razón y su disparador de reapertura |
| Una corrección de comportamiento de una conversación | La memoria, hasta que se gradúe (`references/agent-instructions-rules.md`) |
| Lo que es verdad de un solo producto | El repositorio de ese producto, nunca una skill compartida |
| Una regla cuyo cumplimiento depende de la memoria en el momento decisivo | Una prueba, un script o un argumento obligatorio |

## Reglas siempre activas: una prueba de admisión y un tope

La mayoría de las reglas esperan su fila de ruteo. Una lista corta siempre activa guarda las excepciones ("antes de lanzar cualquier subagente, fija su modelo de forma explícita"). Una entrada debe pasar todas las pruebas:

- se dispara después de que la tarea está clasificada, así que ninguna fila de ruteo la atraparía;
- pasarla por alto causa un daño material;
- hay evidencia de que se pasó por alto repetidamente;
- cabe en dos líneas;
- nada mecánico puede hacerla cumplir (si algo puede, se convierte en código).

**Pon tope a la lista (diez funcionó); una entrada nueva reemplaza a otra.** Las entradas enrutan; no resumen.

## Presupuestos, prosa frente a código, cómo escribir una regla

Cada archivo de instrucciones tiene un presupuesto de palabras sostenido por una verificación; una regla que depende de la memoria se convierte en una verificación; toda regla tiene un recibo. La disciplina completa y las reglas de trabajo están en `references/agent-instructions-rules.md`.

## Cómo saber que funcionó

- Una sesión nueva que recibe solo el archivo de entrada cumple cada regla en el momento en que aplica, porque una fila de ruteo la mandó ahí.
- Toda regla lleva fecha y motivo, y toda regla que depende de la memoria está sostenida por una verificación.
- El archivo está dentro de su presupuesto y su estatus es de tres líneas como máximo.
