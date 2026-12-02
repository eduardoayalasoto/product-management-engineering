# Modo diagnóstico

Esto es lo que `/pm:start` ejecuta sin argumento. Responde: dónde estamos, qué sigue y qué se acerca. Solo lee; propone y espera aprobación antes de escribir.

## Pasos

### 1. Cargar el contexto

1. Perfil (`.pm/profile.json`, `.pm/profile.md`). Su `current_stage`, `milestones` y `calendar` son el punto de partida, no la verdad; se verifican en el paso 3.
2. Ejecuta `pm_diagnose` (o, sin el servidor MCP, lee tú mismo los registros de riesgos y dependencias). Devuelve: riesgos y dependencias vencidos o por vencer, filas incompletas, ceremonias faltantes e índices desactualizados.
3. Lee, en este orden y solo lo vigente:
   - el plan (`paths.plan`) y su sección de hitos y ruta crítica;
   - la última planeación y la última review (`ceremonies.planning_dir`, `ceremonies.review_dir`);
   - el último reporte enviado (weekly o equivalente);
   - el registro de trabajo y el registro de decisiones (final del archivo);
   - las notas de reunión de los últimos días (`paths.meetings_dir`, con `meetings_scan` / `meetings_read`);
   - las tareas abiertas de tu gestor de tareas, si el perfil nombra uno.
4. Si el producto tiene un `INDEX.md` de carpetas, corre `folder_standard.py audit` (`/pm:folders`) y lleva sus errores y candidatas a archivar al diagnóstico como acciones de mantenimiento.
5. Si una fuente no se puede leer (permisos, herramienta caída), dilo en el diagnóstico y continúa. No completes de memoria.

### 2. Extraer lo nuevo

De las notas de reunión y los mensajes, saca con cita:

- **Decisiones** (qué, quién decidió, fecha) → candidatas al registro de decisiones.
- **Acciones** con dueño y fecha. Lo que no tenga dueño o fecha entra como pregunta abierta; no se completa.
- **Riesgos nuevos** y **dependencias nuevas** (algo que otro equipo debe entregar).
- **Supuestos** que alguien tomó como ciertos sin evidencia.
- **Cambios de alcance** (`/pm:capacity-changes`).

### 3. Conciliar

Compara cada afirmación del plan con la evidencia más reciente (niveles en `/pm:records`):

- Hito marcado como terminado sin evidencia → pídela.
- Algo confirmado en una reunión pero sin marcar → "terminado en la realidad pero sin marcar".
- Dos documentos que no coinciden → **contradicción**: lista ambos con fuente y fecha; no elijas uno a menos que el usuario decida.

### 4. Determinar etapa y compuerta

Con `product-lifecycle.md`: etapa principal, etapas en paralelo, criterios de salida de la siguiente compuerta que se cumplen y que no, y la ruta crítica hacia ella.

### 5. Anticipar

Con `/pm:risks` y `/pm:dependencies`: qué se dispara dentro del horizonte del perfil (`anticipation_horizon_days`, por defecto 14), qué lleva sin movimiento más de lo normal y qué hito depende de algo sin confirmar. Revisa también los `calendar.holidays` y `calendar.breaks` que caen dentro del horizonte.

## Salida (formato fijo)

```
# Diagnóstico · <producto> · <fecha>

## 1. Etapa y compuerta
Etapa principal · etapas en paralelo · siguiente compuerta · qué falta para cruzarla (con fuente)

## 2. Qué sigue (máx. 5, en orden)
| # | Acción | Dueño (rol) | Fecha | Por qué ahora |

## 3. Por levantar y registrar
Decisiones, riesgos, dependencias, supuestos y cambios detectados que aún no están en su registro

## 4. Reportes pendientes
| Reporte | Para quién | Fecha | Estado (sin empezar / borrador / listo) | Qué lo alimenta |

## 5. Lo que se acerca
Riesgos y dependencias dentro del horizonte, con la señal que los dispara y la mitigación o el plan B

## 6. Contradicciones y puntos sin verificar
Cada uno con ambas fuentes; lo que no se pudo leer

## 7. Preguntas abiertas (máx. 4)

## 8. Cambios propuestos a los archivos
Lista de archivo → qué cambiaría. Nada se aplica hasta la aprobación.
```

Reglas de la salida: cada fila cita su fuente; sin nombres de personas (usa roles); explica las siglas la primera vez; primero la causa, luego el impacto; si hay más de cinco acciones, muestra las cinco que más destraban y di cuántas quedan.

## Después de la aprobación

Aplica solo lo aprobado, en este orden: registros (riesgos, dependencias, decisiones) → plan y piezas derivadas → índices y registro de trabajo → borradores de reportes. Cierra con un resumen de lo que cambió y de lo que queda como borrador por enviar.

## Cómo saber que funcionó

- El usuario puede decidir qué hacer hoy sin abrir otro archivo.
- Cada línea del diagnóstico se rastrea hasta una fuente con nombre.
- Las fuentes ilegibles y las contradicciones se listan, no se ocultan.
