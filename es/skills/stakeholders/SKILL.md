---
name: stakeholders
description: "Úsala cuando necesites mapear interesados (matriz de poder e interés), elegir una estrategia por cuadrante, preparar una entrevista con un interesado, armar un plan de comunicación, redactar el reporte ejecutivo weekly, pedirle algo a otro equipo o redactar un escalamiento. Cubre las dos voces de escritura (voz de documentación y voz de comunicación, cuyo tono concreto viene del perfil del proyecto), las reglas por defecto sobre cifras y nombres, y la estructura fija del reporte ejecutivo. Produce el mapa de interesados, el plan de comunicación y la preparación de entrevista a partir de plantillas."
---

# Interesados y comunicación

## Mapa de interesados

1. **Identifica** quién influye o resulta afectado: dirección, equipo, usuarios por área, proveedores internos, cliente, terceros.
2. **Clasifica** el poder (alto o bajo) y el interés (alto o bajo) con evidencia, no con el puesto.
3. **Estrategia por cuadrante:**

| | Interés alto | Interés bajo |
|---|---|---|
| **Poder alto** | Gestionar de cerca: sesiones frecuentes, involúcralos en las decisiones | Mantener satisfechos: actualizaciones periódicas, escala solo lo crítico |
| **Poder bajo** | Mantener informados: estatus regular, invítalos a las demos | Monitorear: contacto mínimo, disponible si preguntan |

4. **Conflictos:** señala a las personas con intereses opuestos y propón cómo alinearlas.
5. **Actualiza** el mapa cuando aparezca alguien nuevo o cambie una postura.

Plantilla: `assets/stakeholder-map.md`. El archivo Markdown es la fuente; cualquier vista renderizada es derivada y no se edita a mano.

## Preparar una entrevista con un interesado

Indica el objetivo de la conversación, qué decisión informará, qué ya se sabe (para no repetirlo), cinco preguntas abiertas sobre comportamiento pasado, qué no preguntar y cómo se registrarán las respuestas. Plantilla: `assets/interview-prep.md`.

## Plan de comunicación

Para cada interesado o grupo: qué se les dice, con qué propósito, por qué canal, con qué frecuencia y quién lo envía. Plantilla: `assets/communication-plan.md`. En cada revisión, verifica si se envió toda comunicación comprometida (`/pm:cadence`).

## Reporte ejecutivo (weekly)

Estructura fija: saludo · titular de la semana · estatus por área con semáforo · riesgos con la causa primero · foco de la próxima semana · cierre cordial. Se alimenta del review y de los registros (`/pm:risks`, `/pm:dependencies`, `/pm:records`) y siempre queda como borrador.

**Cifras y nombres:** mandan las reglas de voz del perfil. Por defecto: fechas sí, cifras solo si se piden, roles en lugar de nombres, siglas explicadas la primera vez que se usan.

## Dos voces

| Voz | Se usa para | Rasgos |
|---|---|---|
| **Documentación** | Planes, artefactos, especificaciones, tableros | Estilo de manual técnico: clara, precisa, útil. Segunda persona en guías, impersonal en artefactos. Títulos descriptivos. Primero lo que el lector necesita; tablas antes que párrafos. Sin frases de impacto, sin nombres de personas |
| **Comunicación** | Weeklies, correos, mensajes al equipo | La voz propia del usuario según la define el perfil: cálida, cordial, profesional. Primera persona del plural para el trabajo en equipo; saludo y cierre; sin tono burocrático |

La voz concreta (idioma, formalidad, saludo, despedida, cuántos emojis, si acaso) es una **configuración del perfil**. Si el perfil no la define, pregunta una vez y guarda la respuesta en el perfil.

## Pedirle algo a otro equipo

Cordial y claro: agradece, pide con una fecha y explica para qué se necesita. Si es una solicitud formal, mantenla en el canal oficial (por ejemplo, tu sistema de tickets) y conserva la fecha de la solicitud original. Dale seguimiento como dependencia (`/pm:dependencies`).

## Escalar

Mensaje corto: causa, efecto, la decisión que se pide, quién puede tomarla y la fecha límite. Envíalo solo con la aprobación del usuario.

Los derechos de decisión (quién decide qué) los cubre `/pm:strategy`; los rituales semanales, `/pm:cadence`.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/stakeholder-identification.md` | Armas la lista de quién importa, incluidas las funciones posteriores y de control |
| `references/stakeholder-map.md` | Clasificas poder, interés y postura, y redactas el plan de comunicación, los conflictos y la ruta de escalamiento |
| `references/stakeholder-engagement.md` | Decides cómo involucrar a cada grupo, manejas interesados resistentes o callados, das seguimiento a los cambios de postura |
| `references/executive-communication.md` | Redactas un brief ejecutivo, una nota de escalamiento o una actualización de comité directivo |

## Cómo saber que funcionó

- Todo interesado de poder alto tiene un canal y una frecuencia definidos.
- Toda comunicación comprometida tiene una fecha de envío y un estatus.
- El reporte weekly sigue la estructura fija y queda como borrador hasta que el usuario lo aprueba.
- Ningún nombre de persona ni cifra no solicitada aparece en los mensajes ejecutivos.
