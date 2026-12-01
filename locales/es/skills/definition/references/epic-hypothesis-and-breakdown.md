# Épica como hipótesis comprobable y cómo descomponerla

Propósito: plantear una iniciativa grande como una hipótesis con una forma de refutarla y luego dividirla en historias pequeñas que conserven cada una su valor.
Úsalo cuando: definas una iniciativa mayor antes del roadmap o de la planeación de entrega, o cuando un elemento del backlog sea demasiado grande para estimarlo, secuenciarlo o terminarlo en un sprint.

## 1. Hipótesis de la épica

Una épica es una apuesta. Escríbela de modo que un resultado pueda demostrar que se equivoca:

| Campo | Contenido |
|---|---|
| Nombre de la épica | Nombre orientado al resultado |
| Para | Usuario o segmento objetivo (por trabajo o situación) |
| Problema | El problema o la oportunidad, con evidencia y fuente |
| Creemos que | La capacidad que entregaremos |
| Resultará en | El resultado esperado (cambio de comportamiento o de negocio) |
| Sabremos que estamos en lo cierto cuando | La señal medible, el umbral y la ventana de tiempo |
| Supuestos más riesgosos | Las dos o tres creencias que más la amenazan, con su área de riesgo |
| Validación | La forma más barata de aprender antes de construirla toda (`/pm:discovery`) |
| Fuera de alcance | Lo que esta épica no hará |
| Dependencias y restricciones | Equipos, datos, reglas |
| Decisión según el resultado | Continuar, cambiar o detener, y quién decide |

Verificaciones: el resultado no es una funcionalidad reformulada; la métrica existe o se puede instrumentar; la validación cuesta mucho menos que la épica; la épica tiene un responsable.

## 2. Descomponer

Reglas: cada historia entrega valor a alguien, se puede demostrar sola y cabe en un sprint. Divide en vertical (una rebanada delgada que atraviesa todas las capas) y no en horizontal (toda la base de datos, luego todas las pantallas).

| Patrón | Dividir por | Ejemplo |
|---|---|---|
| Pasos del flujo | Cada paso del recorrido, primero lo delgado de punta a punta | Solicitar, aprobar, notificar |
| Reglas de negocio | Cada regla o variación | Una regla de precios, luego la siguiente |
| Variantes de datos | Cada tipo o fuente de datos | Un formato de archivo, luego los demás |
| Tipos de usuario | Rol o segmento | Primero el administrador |
| Operaciones | Crear, leer, actualizar, eliminar | Primero leer |
| Camino feliz y luego excepciones | Flujo normal, luego cada falla | Entrada válida, luego cada error |
| De simple a complejo | El caso más simple que funcione, luego las mejoras | Lista fija, luego búsqueda |
| Variaciones de interfaz | Primero un canal o plataforma | Web, luego móvil |
| Diferir el rendimiento | Que funcione, luego que sea rápido | Correcto, luego optimizado |
| Spike | Cuando la incertidumbre bloquea la estimación | Investigación de tiempo acotado que produce una decisión |

## 3. Procedimiento

1. Enuncia la hipótesis de la épica y acuerda la validación.
2. Enumera el recorrido del usuario y mapéalo (`references/user-story-mapping.md`).
3. Elige el patrón de división que exponga más valor y riesgo en la primera rebanada. Prueba dos patrones y compara las rebanadas resultantes.
4. Escribe la primera rebanada como historias (`references/user-stories.md`); deja las rebanadas posteriores solo como títulos.
5. Verifica cada historia con INVEST; si una historia aún no cabe en un sprint, aplica otro patrón.
6. Ordena por valor y aprendizaje, no por capa. Pon temprano la historia que prueba el supuesto más riesgoso.
7. Da seguimiento al avance de la épica por la señal de la hipótesis, no por el porcentaje de historias terminadas.

## Antipatrones

- Dividir por capa o por equipo.
- Historias que solo tienen sentido juntas ("parte 2 de 5").
- Épicas sin condición de parada; corren para siempre.
- Spikes sin tiempo acotado o sin una decisión por producir.

## Cómo saber que funcionó

- La épica tiene una señal, un umbral, una ventana y una regla de decisión.
- La primera rebanada se puede demostrar por sí sola y prueba el supuesto más riesgoso.
- Ninguna historia depende de una hermana sin terminar para mostrar valor.
