# Pruebas en vivo de un agente incorporado

Propósito: definir las verificaciones que corren contra el modelo real, por qué se quedan fuera de la compuerta y qué demuestra cada una. Una prueba con guion no puede mostrar que se siguen las instrucciones; una corrida en vivo sí, con un costo.

Úsalo cuando: liberas cualquier cambio de agente, prompt, herramienta o modelo, actualizas la biblioteca del runtime, o respondes "¿el agente realmente hace lo que dice su ficha?". Las pruebas del lado de la compuerta están en `references/agent-tests.md`.

## Reglas

- **Fuera de la compuerta, a propósito.** Llama al modelo real y cuesta dinero. Corre antes de cualquier release que agregue o cambie un agente, su prompt, sus herramientas o su modelo, y después de una actualización de la biblioteca del runtime. Una función que llama al modelo una vez y actúa sobre una respuesta estructurada no es un agente pero conserva la misma corrida en vivo y el mismo tope de costo.
- **Registra la corrida en el mapa de cobertura** sobre la versión exacta, con el tiempo y los tokens de cada llamada, y compara cada ficha con el código (`/pm:quality-launch` contiene el formato del mapa).
- **Nombra los modelos baratos desde el principio.** Una protección de costo que rechaza un modelo sin nombre convierte cada capacidad en "no ejercida", que es la protección funcionando.
- **El aprobado es el código de salida más la lectura de una persona.** Explica cada entrada no manejada y lee la salida; "el modelo no hizo la cosa" es una repetición de ese escenario, nunca un aprobado.
- **Cuando cambió la versión de una herramienta que maneja el agente, ejecuta la suite completa**, no una parcial.
- **Nunca uses datos de personas reales ni credenciales de producción.** Usa llamantes de prueba y recursos de desarrollo.

## Las verificaciones estándar para todo agente

1. **Cada servidor externo arranca** y sigue ofreciendo cada herramienta permitida (una herramienta renombrada en el origen falla aquí, no en producción).
2. **Al modelo solo se le muestran sus propias herramientas:** la solicitud registrada lista exactamente las herramientas de la ficha.
3. **Responde,** con un costo positivo registrado.
4. **Sus instrucciones están en vigor:** una instrucción que existe solo en el archivo de instrucciones (una línea de despedida, un rechazo) es visible en la respuesta; si una skill lleva la instrucción, la lectura del archivo muestra que la skill se cargó.
5. **Un tema cubierto se responde desde su archivo de conocimiento y lo cita;** un tema que los archivos no cubren se rechaza sin inventar una respuesta.
6. **Un agente de servicio alojado:** un segundo turno recuerda el primero, otro dueño no obtiene la conversación, una llamada a herramienta abandonada se recupera.

## Verificación de consulta

El principal debe obtener una palabra clave nueva que solo el especialista puede producir (generada en cada corrida para que una suposición afortunada no pueda pasar). Las solicitudes registradas muestran exactamente las herramientas propias de cada agente, y para un servicio alojado la sesión del especialista se borra después mientras la sesión del principal conserva su dueño y herramientas. Ejecútala varias veces (seis de seis es una barra razonable) y registra la mediana del tiempo y del costo de las ejecuciones del principal y del especialista.

## Leer una corrida

- Un flake se registra en el backlog en su primera aparición; no lo cures con un reintento hasta que quede en verde.
- Una falla en el modelo barato pero no en el fijado es un hallazgo sobre la robustez de las instrucciones, no ruido.
- Una respuesta escrita dos veces después de una llamada a herramienta es la señal de la herramienta de cierre (`references/runtime-direct-loop.md`).
- La fecha, el modelo y la versión de la biblioteca de cada corrida en vivo van en el mapa de cobertura; son evidencia solo sobre esas versiones.

## Cómo saber que funcionó

- La suite en vivo corrió sobre la versión exacta del último cambio de agente, prompt o modelo, y su fecha, modelo, tiempo y tokens están en el mapa de cobertura.
- Una solicitud registrada muestra exactamente las herramientas de la ficha para el principal y para cada especialista.
- Un tema fuera de los archivos de conocimiento se rechaza, y la palabra clave por corrida del especialista llegó al principal.
