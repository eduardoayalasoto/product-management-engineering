---
name: dependencies
description: "Úsala cuando necesites dar seguimiento, revisar o escalar lo que otro equipo debe entregar para que tu trabajo avance: accesos, permisos, datos, decisiones, aprobaciones, ambientes. Mantiene un registro vivo de dependencias con columnas fijas (fecha comprometida, fecha original, contador de movimientos, estado, fecha de escalamiento, plan alterno, evidencia), aplica la regla de que una dependencia sin compromiso no es una fecha, nunca sobrescribe la fecha original, señala los atrasos recurrentes, aplica reglas de escalamiento y mide la entrega por equipo proveedor. Lee y cambia el registro mediante el servidor MCP pm-registry cuando está disponible; si no, edita el archivo Markdown."
---

# Dependencias: seguimiento y escalamiento

Una dependencia es algo que **otro equipo debe entregar** para que el tuyo pueda avanzar (acceso, permiso, datos, decisión, aprobación, ambiente). Lo que depende de ti pero está fuera de tu alcance es un bloqueo propio; trátalo en el plan.

## Dónde vive el registro

Documento vivo: el archivo en `.pm/profile.json` → `paths.dependencies`. Plantilla y columnas exactas: `assets/dependency-register.md`.

Cuando el servidor MCP `pm-registry` del plugin está disponible, prefiere `registry_list`, `registry_add`, `registry_update` y `pm_diagnose` para leer y cambiar el registro. Si no, edita directamente el archivo Markdown. Nunca renombres ni reordenes las columnas; el servidor y los scripts las leen.

## Campos obligatorios de cada fila abierta

| Campo | Para qué sirve |
|---|---|
| ID | Referencia estable |
| Qué se necesita | Una descripción concreta y verificable de lo que se entregará |
| De quién (equipo) | Equipo o rol responsable, nunca una persona suelta |
| Qué destraba | El entregable, hito o cadena que depende de ello |
| Ruta crítica | `Sí` o `No`; si es `Sí`, un retraso mueve la fecha final |
| Pedida el | Fecha de la solicitud original (y por qué canal) |
| Comprometida para | Fecha que el equipo proveedor aceptó. Sin aceptación queda en `—` ("sin compromiso") |
| Fecha original | La primera fecha a la que se comprometió el otro equipo; nunca se sobrescribe y nunca es la fecha de entrega |
| Movimientos | Cuántas veces se movió la fecha comprometida |
| Estado | No solicitada · Pedida · Confirmada · En riesgo · Recibida · Vencida · Cancelada |
| Escalar el | Fecha a partir de la cual escalas |
| Plan si no llega | Qué haces sin el insumo |
| Evidencia | Enlace o nota que muestra la solicitud, el compromiso o la entrega |

## Reglas

1. **Una dependencia sin compromiso no es una fecha.** Una solicitud sin respuesta se registra como "Pedida" y recibe una fecha de escalamiento.
2. **La fecha original nunca se pierde.** Cada cambio de la fecha comprometida suma uno a "Movimientos". Con 2 o más movimientos la dependencia se marca como recurrente y se revisa su causa.
3. **Cada riesgo de dependencia tiene una fila aquí** y se enlaza desde el registro de riesgos (categoría "External dependency", `/pm:risks`).
4. **Confirma por escrito** (correo, ticket, minuta). Lo dicho en una llamada se registra con la fecha de la llamada y se pide la confirmación.
5. **Las dependencias de la ruta crítica** se revisan en cada daily; las demás, cada semana.
6. **Cierre:** "Recibida" solo con evidencia de la entrega; registra la fecha real para medir la confiabilidad del proveedor.

`No solicitada` es para algo identificado como necesario pero que aún no se ha pedido al otro equipo: «Pedida el» queda en `—` y el escalamiento cuenta desde el momento en que se pide.

## Escalamiento

| Situación | Acción |
|---|---|
| Comprometida en 3 días y sin señales de avance | Recordatorio breve al equipo proveedor |
| Vencida y en la ruta crítica | Escala el mismo día (borrador del mensaje con causa, efecto, decisión que se pide y fecha límite) |
| Vencida y fuera de la ruta crítica | El área reordena sus entregables; menciónala en el siguiente daily |
| Dos movimientos o más | Verifica con el proveedor si la fecha era realista; considera el plan alterno |
| La fecha comprometida está a 7 días del hito y sigue sin confirmarse | Pasa la decisión a la dirección o al comité directivo |

Envía los escalamientos solo con la aprobación del usuario.

## Mapa de dependencias

Cada dos semanas, o cuando cambie el plan, dibuja la cadena de la ruta crítica (quién bloquea a quién). Muestra dónde conviene invertir el esfuerzo de coordinación; mantenlo junto al plan.

## Mide al proveedor

Por equipo proveedor: dependencias pedidas, entregadas a tiempo, movidas y vencidas. Úsalo para anticipar (si un equipo siempre mueve su fecha, la ruta crítica incluye ese margen) y para el reporte, sin señalar personas. Revisa las dependencias abiertas en cada planning y daily (`/pm:cadence`).

## Cómo saber que funcionó

- Toda dependencia abierta tiene un compromiso o una fecha de escalamiento.
- Ninguna dependencia de la ruta crítica está vencida sin haberse escalado.
- Ninguna fecha original se ha sobrescrito; "Movimientos" coincide con el historial.
- El reporte muestra qué falta, de quién y para cuándo.
