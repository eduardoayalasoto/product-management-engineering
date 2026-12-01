# Preparación del revisor, alternativas y diagnóstico de una ronda que se queda corta

Propósito: qué verificar sobre la herramienta o persona que hace una revisión, cómo elegir una alternativa cuando el revisor preferido no puede ejecutarse y cómo leer una ronda que volvió corta.

Úsalo cuando: preparas una ronda de revisión manual, una herramienta de revisión falla o se queda sin uso, o una ronda devolvió una frase de preámbulo y nada más. El método está en `references/independent-review.md`; el sujeto se calcula como en `references/review-subject-scope.md`.

## Qué puede seguir viendo cada revisor

Todo revisor automático empieza con algo de contexto que tú no elegiste. Antes de aceptar una ronda, lista lo que aún puede ver y nómbralo en el reporte:

- **Instrucciones y memoria:** archivos de instrucciones del proyecto o personales, sesiones guardadas, memoria automática, skills incluidas, adiciones del administrador. Apaga todo lo que la herramienta permita; nombra lo que queda.
- **Herramientas conectadas:** superficies de plugins, apps conectadas, servidores externos, búsqueda web, generación de imágenes. Un sandbox o una opción de solo lectura puede limitar solo los comandos de shell mientras una configuración de usuario agrega herramientas que actúan fuera de él, e ignorar la configuración del usuario puede no quitar las apps conectadas ni la búsqueda. Deja fuera esa configuración y apaga esas funciones por nombre.
- **Acceso de escritura:** el revisor solo lee. En un checkout de revisión el directorio git queda fuera del árbol de trabajo; da acceso de lectura ahí, nunca de escritura.
- **Archivos solo locales:** un archivo de instrucciones ignorado por git en una carpeta de confianza puede cargarse para el revisor; un checkout nuevo de la instantánea no lo contiene.

Una opción de sandbox por sí sola es insuficiente; verifica por lo que el registro de eventos del revisor muestra que realmente hizo.

## Verificaciones de eventos para una ronda automática

Falla una ronda que muestre cualquiera de estos: ningún comando de lectura exitoso, una llamada completada a una herramienta externa, una búsqueda web, cambios en archivos, un reporte o flujo de eventos ausente, o un turno fallido. Una ronda que se quedó sin turnos no reportó nada y se falla, no es limpia. Pasa el modelo de revisión que el usuario confirmó explícitamente, ya que ignorar la configuración del usuario también omite tu modelo configurado. En algunos sistemas operativos el modo de sandbox necesita una anulación explícita; una ronda que agotó el tiempo con cero comandos en un modo puede completarse en el otro.

## Elegir una alternativa

- **Cuando ninguno de los revisores nombrados puede ejecutarse, usa otro instalado sin preguntar.** Si ninguna otra familia puede ejecutarse, usa una sesión nueva de la familia del constructor. Nunca uses la sesión que construye, y nunca omitas la revisión. "Un modelo nunca revisa el trabajo de su propia familia" significa preferir otra familia, no insistir en una.
- **Cuando un revisor nombrado no puede cumplir el umbral de aislamiento,** usa la alternativa registrada del producto si califica, de lo contrario el siguiente instalado, sin preguntar. Nombra el revisor que realmente se ejecutó y por qué reemplazó al nombrado.
- **Un revisor instalado aún puede estar sin uso disponible.** Una salida que señala agotamiento de uso significa: ejecuta la misma ronda con el siguiente revisor instalado, o con la ruta de solo sujeto si no hay ninguno instalado. Registra el revisor y la razón.
- **Sin ninguna herramienta de revisión, da el prompt preparado a un proceso nuevo y separado:** una sesión nueva de solo lectura de tu asistente, iniciada como proceso separado en el checkout bajo revisión. Nunca un subagente, un fork ni una sesión reanudada de esta. Exige herramientas de solo lectura, sin conectores, esfuerzo de razonamiento alto o superior, memoria apagada donde sea posible, instrucciones del proyecto y personales apagadas donde sea posible.
- **Donde no se pueda iniciar una sesión nueva, detente** y entrega al dueño la ruta del prompt. La ronda no se ha ejecutado hasta que una sesión nueva responda. Aplica las mismas verificaciones de reporte y evidencia. Borra el sujeto y los archivos de prompt cuando termine la ronda.

## Ejecuciones manuales

- **El prompt viene de un archivo, el directorio de trabajo es el repositorio bajo revisión y la entrada estándar nunca espera una terminal.** Cierra la entrada estándar cuando la herramienta toma el prompt mediante una opción de archivo; cuando lee la entrada estándar, pasa el propio archivo del prompt. Una herramienta que queda esperando una terminal se cuelga sin salida. Los prompts largos en línea activan los clasificadores de permisos.
- El prompt es el encargo de cinco partes más instrucciones de paginación: algunas herramientas de archivos devuelven como máximo unas mil líneas por lectura y pueden no decir que hay más, así que dile al revisor la longitud del sujeto y que pagine.

## Diagnosticar una ronda que se queda corta

- **Un revisor que no puede usar sus herramientas** (por ejemplo, esperando una opción de aprobación que nadie dio) puede salir con éxito tras una frase de preámbulo. Eso se lee como "no encontró nada" y no lo es.
- **Una ronda puede fallar por quedarse sin espacio,** dejando la misma salida corta. Lee su registro: los vaciados de memoria distinguen el agotamiento del contexto de un revisor que no leyó nada. Divide un sujeto de fase grande por commits de etapa o por área; nunca acortes el rango. Conserva y verifica los hallazgos emitidos antes de la falla.
- Acepta una ronda limpia solo con un reporte que nombre qué se leyó y por qué se sostiene; una respuesta limpia y corta sin evidencia de lectura falla.

## Trabajo relacionado

El método vale para cualquier revisor. Para diseñar o argumentar una decisión hasta el final, incorpora a un par pronto (`/pm:delegation`); esta skill revisa lo que se construyó. Para dar el encargo y verificar a cualquier delegado, usa `/pm:delegation`.

## Cómo saber que funcionó

- El reporte de cada ronda nombra el revisor realmente usado, lo que aún podía ver y por qué una alternativa reemplazó al nombrado.
- Ninguna ronda fue ejecutada por la sesión que construye ni por un subagente de ella.
- Una ronda corta o vacía se diagnosticó desde su registro, no se aceptó como limpia.
