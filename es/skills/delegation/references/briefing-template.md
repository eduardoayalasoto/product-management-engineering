# Plantilla de brief y traspaso

Propósito: un esqueleto para hacerle el brief a alguien (o a un agente de IA) de modo que el resultado regrese con criterio, más el traspaso que esa persona escribe de vuelta.
Úsalo cuando: escribes cualquier brief de más de un párrafo, o lees un traspaso y quieres saber qué debería contener.

Copia, llena y borra lo que no aplique. El objetivo va primero porque es la parte que el delegado no puede reconstruir a partir del material.

## El brief

```markdown
## Objetivo: qué queremos lograr y por qué
<Resultado en términos del dueño: para quién es, qué cambia para esa persona.
 La decisión que alimenta, si la hay: "estamos eligiendo entre A y B".>

## Dónde estamos
<Qué se sabe, con la evidencia comprimida: tres líneas del log, el nombre de
 la verificación que falla, el documento y la sección que sospechas. Pega el
 artefacto, no una descripción de él. Nombra lo que ya descartaste y por qué.
 Antecedentes: lo que aprendió otro equipo, los archivos por leer (solo
 lectura), lo que no aplica.>

## Restricciones que obligan
<Reglas que el material por sí solo no muestra: dueños que deben aprobar,
 audiencias que no deben ver esto, cifras que no pueden aparecer en un
 mensaje, voz e idioma, lo que no se puede cambiar, números compartidos que no
 debe reutilizar.>

## Trampas
<Atajos plausibles que serían incorrectos, y por qué: "no lo corrijas en X,
 el mismo valor alimenta a Y". Aquí es donde un brief largo se gana su
 extensión.>

## Afirmaciones que sostienen la conclusión, por verificar
<Cualquier afirmación sobre la que se apoyará tu conclusión. Pide al delegado
 que la confirme o refute contra una fuente primaria, no que la dé por
 hecha. Trata "ninguno hizo X" como algo extraordinario.>

## Límites
<Lo que el delegado puede hacer solo y lo que no: escribir únicamente dentro
 de rutas nombradas, nunca enviar, publicar, borrar, aprobar ni gastar. Ver
 references/ai-agent-operating-rules.md.>

## Lo que se queda conmigo
<Enviar, publicar, aprobaciones, cambios de acceso, gasto. Haz de cada paso
 una acción clara y nómbrala, para que puedas hacerlo rápido después de la
 revisión.>

## Cómo se prueba, para este traspaso
<Lo que el delegado puede terminar y la evidencia que aceptarás. Donde no
 pueda verificar algo, nombra el bloqueo concreto y quién verifica: "escrito,
 no verificado". Los criterios de terminado propios del hito se quedan
 contigo.>

## Alcance
<Los documentos, registros o área que puede cambiar.>

## Agregado mientras trabajas
<Entradas con fecha que se agregan al final cuando un dato cambia a media
 tarea; nunca un mensaje aparte.>
```

## Lo que un brief no lleva

Un procedimiento paso a paso; nombres de archivo, herramientas o formatos prescritos que no son requisitos duros; tu argumento de por qué la respuesta es correcta (para un revisor eso es dirigirlo); lo que encontró un revisor anterior (una revisión nueva empieza limpia).

## El traspaso que escribe el delegado

Pídelo por su nombre en el brief, como un archivo junto al brief. Cada parte existe porque un traspaso sin ella costó una ronda.

```markdown
<Línea de estatus, agregada por ti cuando lo recibes: con fecha; aceptado o
 no, revisado por quién, dónde vive, qué sigue pendiente.>

Alcance cubierto y qué se tocó. "Este es un traspaso en borrador, no el
hito terminado."

## Construido
## Decisiones donde el brief no decía nada      <cada una con su razón>
## Dónde hay que corregir el brief              <con la fuente que lo dice>
## Decisiones que este brief obligó             <decisiones de producto para el
                                                 dueño, separadas de las
                                                 correcciones, por ejemplo
                                                 dos reglas que no pueden
                                                 cumplirse a la vez>
## Bloqueos                                     <declarados como bloqueos,
                                                 nunca como una corrección
                                                 afirmada; un problema no
                                                 reproducido sigue abierto>
## Verificaciones realmente ejecutadas          <qué, cómo, el resultado leído
                                                 de la fuente; lo que se
                                                 escribió pero no se ejecutó>
## Acciones para ti                             <cada paso de cara al exterior
                                                 como una sola acción>
## Seguimiento                                  <lo que debe actualizarse tras
                                                 la aprobación: documentos
                                                 derivados, índices, registros>
## Candidatos diferidos
## Inconsistencias notadas, no causadas         <se dejan al dueño, no se
                                                 concilian>

## Tus cambios                                  <agregados por ti, con fecha;
                                                 el texto del delegado de
                                                 arriba se queda como se
                                                 escribió>
```

## Cómo saber que funcionó

- Un lector sin otro contexto puede enunciar el objetivo, la decisión que alimenta y los criterios de terminado solo con el brief.
- El traspaso separa las correcciones de las decisiones de producto y dice qué verificaciones se ejecutaron y cuáles solo se escribieron.
- Los cambios a media tarea aparecen como adiciones con fecha en el archivo del brief, no solo en mensajes.
