---
name: client-governance
description: "Úsala cuando el producto se construye sobre la infraestructura, las reglas o la aprobación de otra organización (un cliente o una organización anfitriona) y debes gestionar esa capa de gobierno como una dependencia permanente: estándares técnicos, revisión de código y seguridad, presupuesto u horas del cliente, infraestructura y accesos, identidad y permisos, canal oficial de solicitudes, límites del proyecto, aprobaciones y plazos contractuales. Define qué debe declarar el perfil del proyecto, la rutina semanal (preguntas fijas, aviso de actividades, solicitudes abiertas, auditoría de estándares, cambios de reglas), los relojes contractuales y las reglas de seguridad y datos."
---

# Gobierno del cliente

Cuando el producto se construye sobre la infraestructura, las reglas o la aprobación de otra organización, existe una capa de gobierno que se gestiona como una dependencia permanente. Esta skill la hace explícita. **Las reglas concretas viven en el perfil del proyecto** (`.pm/profile.json` y sus notas); esta skill aporta la estructura que todo perfil con un cliente u organización anfitriona debe completar.

## Qué declara el perfil

| Tema | Pregunta que responde el perfil |
|---|---|
| **Estándares técnicos** | ¿Qué documento rige los nombres, esquemas, ramas y despliegue? ¿Quién lo mantiene? Regla: toda definición técnica se acota primero contra ese documento |
| **Revisión de código y seguridad** | ¿Quién revisa, con cuánta anticipación, en qué casos? ¿Qué pasa si no hay respuesta? |
| **Horas o presupuesto del cliente** | ¿Qué actividades consumen la bolsa y cuáles quedan fuera? ¿Quién aprueba cada corte? ¿Con qué aviso? |
| **Infraestructura y accesos** | ¿Qué servicios aprovisiona el cliente, mediante qué solicitud, con qué anticipación? ¿Qué se pregunta en cada ceremonia? |
| **Identidad y permisos** | ¿Quién administra usuarios y roles? ¿Cómo se solicita un alta, una baja o un cambio? ¿Quién conserva el acceso de administrador al cierre? |
| **Canal oficial de solicitudes** | ¿Ticket, correo, chat? ¿Con qué formato? ¿Un ticket por área? |
| **Límites del proyecto** | Qué carpetas, ramas, herramientas o servicios no se tocan nunca sin permiso |
| **Aprobaciones** | Quién valida cada entregable, cómo se registra y qué plazo contractual aplica |

Si falta un tema en el perfil, pregunta al usuario una sola vez y guarda la respuesta ahí.

## Cómo se gestiona cada semana

1. **Preguntas fijas al cliente** en la planeación (el perfil las lista). Hazlas siempre, aunque la respuesta sea "no".
2. **Plan de actividades para el cliente:** un documento breve, en la voz de comunicación (`/pm:stakeholders`), que anuncia lo que se hará esa semana sobre su infraestructura. Es un aviso, no una solicitud; las solicitudes van por el canal oficial.
3. **Solicitudes abiertas:** cada una es una dependencia (`/pm:dependencies`) con su ticket o correo como evidencia.
4. **Cumplimiento de estándares:** cuando cierra cada entregable técnico, audítalo contra el estándar del cliente; lista las desviaciones con su plan de corrección.
5. **Cambios en las reglas del cliente** (nueva guía, nueva política) se registran como una decisión con fecha (`/pm:records`) y se propagan al plan.

## Plazos contractuales y aprobaciones

Registra los plazos del contrato que activan un reloj (por ejemplo, días hábiles para aprobar un entregable) y la fecha en que se solicitó cada aprobación. Una aprobación tácita por vencimiento del plazo es una decisión que documentas, no algo que das por hecho.

## Seguridad y datos

- Los datos del cliente viven donde el cliente determine. Si una herramienta, servicio o equipo queda fuera de ese límite, regístralo como riesgo en la categoría "Seguridad y cumplimiento" (`/pm:risks`).
- Nada se publica fuera del entorno que el perfil autoriza.
- Las credenciales de acceso y los secretos no se guardan en documentos de gestión.

## Cómo saber que funcionó

- Las preguntas fijas se hicieron todas las semanas.
- Toda solicitud al cliente tiene evidencia y la fecha de la solicitud original.
- Ninguna desviación de los estándares del cliente queda sin plan de corrección.
- Toda aprobación pendiente tiene fecha de solicitud y, cuando aplica, el plazo contractual.
