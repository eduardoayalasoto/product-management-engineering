# Guía de voz y tono: cómo se usa

Propósito: definir el papel de `.pm/voice.md` después de la entrevista, para que todo texto que produzca el plugin siga la voz declarada.

Úsala cuando: cualquier skill esté por producir texto, dos voces parezcan chocar, o la guía pueda estar desactualizada.

## Reglas de uso

1. Antes de escribir un texto para una persona, lee `.pm/voice.md` (ruta en la clave de perfil `paths.voice`). Si no existe, ejecuta `references/voice-and-tone-interview.md` o di que la voz no está declarada y usa un lenguaje neutro y claro.
2. Elige la sección según el público, no según el tipo de archivo: equipo interno, producto o interesados. Un reporte para la dirección usa la sección de interesados aunque se escriba en un documento.
3. Usa la configuración regional declarada para ese público (clave de perfil `languages`).
4. Toda skill que produce texto la aplica: `/pm:stakeholders` (reportes, pedidos, escalamientos), `/pm:cadence` (notas de ceremonias), `/pm:ui-design` (textos del producto), `/pm:go-to-market` (textos de lanzamiento), `/pm:risks` y `/pm:records` (entradas de registro), `/pm:writing` (ediciones).
5. Los hechos, la certeza y los compromisos nunca cambian para ajustarse a una voz; solo cambia la redacción.

## Cómo resolver conflictos

| Conflicto | Resolución |
|---|---|
| Sección de la guía contra el valor por defecto de una skill | Gana la guía |
| Dos públicos en un mismo texto | Escribe para quien decide; agrega un anexo para el otro |
| Guía contra las reglas del propio cliente | Las reglas del cliente ganan en los textos que se le envían; anótalo en la guía |
| La guía no dice nada sobre un caso | Usa la regla declarada más cercana y agrega el caso en la siguiente actualización |

## Cómo actualizar la guía

- Agrega una regla o un ejemplo cada vez que un texto se corrija dos veces por el tono.
- Registra cada cambio con fecha y aprobador en el registro de cambios al final de la guía.
- Vuelve a hacer la entrevista cuando cambien el público, la etapa del producto, el idioma o el aprobador, o después de un evento sensible (un escalamiento, un cliente nuevo). Basta una pasada parcial de un bloque para un solo público.
- Mantenla corta: si pasa de tres páginas, mueve los ejemplos a un apéndice.

## Cómo saber que funcionó

- Los textos de distintas skills y autores se leen como una sola voz por público.
- Cada corrección de tono se convierte en una actualización de la guía, no en una edición repetida.
- La guía tiene una fecha reciente y un aprobador.
