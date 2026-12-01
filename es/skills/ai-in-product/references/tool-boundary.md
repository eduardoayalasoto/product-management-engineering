# La frontera de herramientas, los límites y las verificaciones de liberación

Propósito: cómo se acotan en la práctica los poderes de un agente, cómo se consultan los agentes entre sí y qué verificar antes de que un agente llegue a usuarios reales.
Úsalo cuando: conectas un agente, explicas su frontera a un interesado o lo preparas para salir de la máquina de un desarrollador.

## La ruta de la solicitud

Pantalla, luego una ruta que valida el cuerpo y exige que el nombre del agente esté en la lista de agentes con los que las personas pueden hablar (se excluyen los especialistas con los que solo hablan otros agentes), luego el wrapper que lee solo el directorio propio de ese agente, luego el ciclo de herramientas (el runtime envía la solicitud, ejecuta las herramientas que pide el modelo y repite), luego los eventos devueltos en flujo. Un agente es un directorio cuyo archivo de instrucciones es todo el prompt de sistema, con opcionalmente archivos de conocimiento, skills locales del agente y configuración de servidores externos.

## Fija cada capa con una prueba

1. **La lista de herramientas es la frontera.** El modelo solo puede llamar lo que el wrapper puso en la lista: las herramientas propias de quien llama, las herramientas de archivos y de skills cuando el directorio las tiene, y las herramientas de servidores externos que permite su configuración. Nada viene integrado: ni shell, ni web, ni sistema de archivos más allá de estas.
2. **Resuelve cada ruta de archivo, enlaces incluidos, antes de permitir el acceso.** Las herramientas de archivos rechazan todo lo que esté fuera del directorio de conocimiento o del directorio propio de la skill, y cualquier archivo que contenga secretos de entorno.
3. **Mantén fuera las herramientas de servidores externos no listadas y los secretos de la app.** Las herramientas no listadas de un servidor nunca llegan al modelo; un proceso de servidor local arranca con una lista segura de variables de entorno más las suyas, nunca con los secretos de la app.
4. **Rechaza la entrada mala y oculta al modelo los mensajes de excepción.** Un esquema rechaza la entrada mala antes de que corra la herramienta; cualquier otra excepción llega al modelo como una oración fija, porque un mensaje crudo puede llevar un nombre de host, una consulta o una credencial que el modelo podría repetir.
5. **Verifica los límites de turnos y de presupuesto entre respuestas antes de ejecutar herramientas.** Las herramientas de la respuesta que cruza un límite nunca se ejecutan.

## Consultas entre agentes

- Un agente líder recibe una herramienta `ask_<specialist>` construida para cada solicitud. Una consulta es una ejecución nueva dentro de la llamada a herramienta del líder: las instrucciones del especialista, una línea opcional de contexto escrita por la app y un mensaje de usuario con la pregunta del líder; corre con su propio modelo, límites y herramientas para la misma persona que llama.
- Un contador compartido por todas las herramientas de consulta del mensaje reserva una ejecución antes de iniciarla, y cada ejecución terminada registra su costo.
- Solo una respuesta terminada y no vacía llega al líder como éxito; un rechazo por tope, un error o una respuesta vacía le llega como un resultado de error.
- La ficha de un especialista no puede listar una herramienta de consulta.
- Donde un servicio de agentes alojado cobra por conversación o por hora, un solo presupuesto cubre toda la conversación; dilo en los límites de la ficha.

## Conocimiento y skills

- El conocimiento recibe tres herramientas de solo lectura: listar archivos (solo archivos regulares, sin archivos ocultos ni enlaces), buscar (líneas que contienen cualquier palabra de la consulta, las mejores primero, con tope) y leer un archivo (con tope de tamaño). Registra en qué archivos se apoyó cada respuesta.
- Un conjunto de conocimiento pequeño y estable puede pegarse en el prompt (un viaje de ida y vuelta menos); las herramientas son la opción por defecto porque escalan y muestran qué usó una respuesta.
- Las skills son divulgación progresiva: descripciones listadas en el prompt, una herramienta de carga que devuelve las instrucciones, una herramienta de lectura confinada al directorio de la skill. Aquí una skill es texto; nada en ella se ejecuta.

## Herramientas de servidores externos

Solo las herramientas que nombra la lista de permitidos de un servidor llegan al modelo. Una herramienta de código alojada y una herramienta de búsqueda alojada nunca están activas al mismo tiempo para un agente: el código que puede alcanzar la red es una vía de salida para los datos.

## El historial es una afirmación

Si el cliente envía la conversación, puede falsificar turnos anteriores, incluidos los del propio agente. Eso es aceptable para un agente de solo lectura, al que solo se le puede convencer de decirle algo a quien falsifica. Antes de que cualquier herramienta actúe en nombre de quien llama, guarda la transcripción en el servidor y deja de leerla de la solicitud, y conserva tu propia copia de cada conversación tal como la vio la persona.

## Antes de que salga de la máquina de un desarrollador

- **Host:** elige uno cuyo límite de tiempo cubra la ejecución más lenta; un proceso de servidor externo local descarta los runtimes solo de borde.
- **Resuelve quién llama y limita el costo antes de que alguien que no sea un desarrollador pueda alcanzar la ruta:** quién es, qué workspace, qué permiso (`/pm:access-control`), un límite por actor y un presupuesto por ejecución.
- **Ejecuta la suite en vivo antes de liberar cualquier cambio de agente, prompt o modelo;** registra la ejecución en el mapa de cobertura; verifica cada ficha contra su código. Una funcionalidad que llama al modelo una vez y actúa sobre una respuesta estructurada no es un agente pero conserva la misma ejecución en vivo y el mismo tope de costo.
- **Trata la salida del modelo como texto no confiable:** texto plano o markdown sanitizado en pantalla.
- **Los límites de la app no pueden detener una herramienta en ejecución:** una herramienta local iniciada termina después de un timeout, y una llamada alojada puede empezar antes de que la app la vea; dilo en la ficha.
- **Lee el archivo de instrucciones propio del producto antes de cambiar un agente** (`/pm:delegation`, instrucciones del proyecto): aplican sus reglas sobre secretos, pruebas y liberación.

## Cómo saber que funcionó

- Cada una de las cinco capas tiene una prueba que falla cuando se quita su código.
- Un historial falsificado o un id de recurso ajeno en una solicitud no cambia nada que quien llama no pudiera hacer ya.
- La suite en vivo se ejecutó contra el modelo real antes del último cambio de agente, prompt o modelo y su fecha está en el mapa de cobertura.
