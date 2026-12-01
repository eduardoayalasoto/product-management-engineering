# Patrones de historias de usuario y criterios de aceptación

Propósito: plantillas de historias por tipo, formatos de criterios de aceptación, la revisión INVEST con sus patrones de falla y los antipatrones que se corrigen en el refinamiento.
Úsalo cuando: escribes o revisas una historia, das retroalimentación sobre los criterios o decides si una historia está lista. Orden y división: `references/product-owner-craft.md`. Definición más completa y guía de descubrimiento: `/pm:definition`.

## Formato estándar

```
Como [persona],
quiero [acción o capacidad],
para [beneficio o valor].
```

Ejemplo: como gerente de marketing, quiero exportar los reportes de campaña a un documento, para poder compartir los resultados con personas que no tienen acceso al sistema.

## Plantillas por tipo

| Tipo | Plantilla | Ejemplo |
|---|---|---|
| Funcionalidad | Como [persona], quiero [acción] para [beneficio] | Como usuario, quiero filtrar los resultados para encontrar los elementos más rápido |
| Mejora | Como [persona], necesito [capacidad] para [meta] | Como representante de ventas, necesito una búsqueda más rápida para encontrar registros sin interrumpir una llamada |
| Corrección de error | Como [persona], espero [comportamiento] cuando [condición] | Como usuario, espero que mi sesión siga activa cuando cambio entre pestañas |
| Integración | Como [persona], quiero [conectarme con un sistema] para [ganancia en el flujo] | Como administrador, quiero sincronizar los usuarios con el directorio para que el personal se dé de alta automáticamente |
| Habilitador | Como desarrollador, necesito [tarea técnica] para habilitar [capacidad] | Como desarrollador, necesito una capa de caché para habilitar cargas en menos de un segundo |

Personas para reutilizar: usuario final (eficiencia, simplicidad, confiabilidad), administrador (control, visibilidad, seguridad), usuario avanzado (automatización, atajos), usuario nuevo (orientación, seguridad), gerente (reportes, supervisión), usuario externo (acceso, seguridad, documentación). Reemplázalas con personas reales de `/pm:discovery` cuando las tengas.

## Criterios de aceptación

Preferido: Dado una precondición, Cuando una acción, Entonces un resultado.
- Dado que el usuario inició sesión, cuando elige exportar, entonces una descarga comienza en menos de dos segundos.
- Dado un formato de correo electrónico inválido, cuando envía el formulario, entonces un mensaje en línea le pide una dirección válida.
- Dado que la sincronización nocturna no se ejecutó en 24 horas, cuando el programador se activa a medianoche, entonces todos los registros pendientes se sincronizan y quedan registrados.

Otros patrones: debería (comportamiento esperado: «Debería mostrar un indicador de carga cuando la llamada tarda más de medio segundo»), debe (requisito estricto: «Debe cifrar los datos en reposo para cumplir la política»), puede (capacidad sin daño: «Puede deshacer la última acción sin perder otros cambios»).

Lista de cobertura por historia:

| Categoría | Ejemplo |
|---|---|
| Camino feliz | Una entrada válida da un mensaje de éxito |
| Validación | Un campo obligatorio vacío se rechaza |
| Manejo de errores | Un mensaje amigable para el usuario cuando un servicio falla |
| Desempeño | Se completa dentro de un tiempo establecido |
| Accesibilidad | Se puede usar solo con el teclado |
| Seguridad | Sin datos sensibles en las direcciones |

Cantidad mínima según el tamaño: 1 o 2 puntos necesitan de 3 a 4 criterios; 3 a 5 puntos necesitan de 4 a 6; 8 puntos necesitan de 5 a 8; 13 o más, divide la historia. Más de cerca de 15 criterios significa que la historia es demasiado grande.

Plantilla para una historia lista: título, épica, puntos, prioridad (must, should, nice), la frase de la historia, escenarios (feliz, alterno, límite o de error), notas (técnicas, dependencias, fuera de alcance, enlaces a diseños), definición de terminado. Plantillas de registro: `/pm:work-system-setup`.

## Revisión INVEST

| Letra | Pregunta | Pasa cuando | Señal de alerta y solución |
|---|---|---|---|
| Independiente (Independent) | ¿Se puede construir sin otras historias no comprometidas? | Sin dependencia bloqueante | «Después de la historia X...» entonces combina o reordena |
| Negociable (Negotiable) | ¿La solución está abierta? | Varias formas de entregar el valor | Implementación dentro de la historia: enuncia el resultado en su lugar |
| Valiosa (Valuable) | ¿Un usuario o el negocio ganan algo? | El «para» es claro | Sin cláusula de beneficio: agrégala |
| Estimable (Estimable) | ¿El equipo puede dimensionarla? | Se entiende lo suficiente | «Ni idea»: haz un spike y luego estima |
| Pequeña (Small) | ¿Cabe en un sprint? | 8 puntos o menos | Más de 8: divide |
| Comprobable (Testable) | ¿Podemos verificarla? | Los criterios son medibles | «Debería ser mejor»: agrega números |

## Antipatrones de historias

| Antipatrón | Ejemplo | Solución |
|---|---|---|
| Historia de solución | «Implementar un componente» | «Mostrar la información del perfil» |
| Historia compuesta | «Crear, editar y eliminar usuarios» | Tres historias |
| Persona ausente | «El sistema va a...» | «Como administrador, quiero...» |
| Sin beneficio | «Quiero ver un botón» | Agrega el «para» |
| Demasiado vaga | «Mejorar el desempeño» | «Las páginas cargan en menos de dos segundos» |
| Jerga | «Agregar una capa de caché» | «Mostrar los resultados al instante» |

## Antipatrones de criterios

| Antipatrón | Ejemplo | Solución |
|---|---|---|
| Demasiado vago | «Funciona correctamente» | Un dado-cuando-entonces específico |
| Detalle de implementación | «Usar esta consulta» | Enuncia el resultado |
| Solo el camino feliz | Solo el caso de éxito | Agrega casos de error y límite |
| No comprobable | «El usuario está contento» | Comportamiento medible |
| Demasiados | 15 o más | Divide la historia |

## Spikes y errores en el backlog

Un spike es aprendizaje con tiempo acotado; su salida es una respuesta o una decisión (registrada en el registro de decisiones, `/pm:records`) y no cuenta como valor entregado. Un error es una historia con el comportamiento esperado y la condición; dimensiónalo o reserva capacidad para la tasa esperada.

## Cómo saber que funcionó

- Cada historia nombra una persona, un resultado y un beneficio, y quien la revisa puede indicar su resultado INVEST.
- Los criterios cubren el camino feliz, la validación y al menos un caso de error, y ninguno usa «funciona», «mejor» o «amigable para el usuario» sin medirlo.
- Nada de más de 8 puntos está en la zona de listos.
- Los elementos técnicos se escriben como habilitadores que nombran la capacidad del usuario que desbloquean.
