---
name: folders
description: "Úsala cuando haya que crear la carpeta de un producto o proyecto, cuando esté desordenada o cuando alguien no encuentre un documento: fija un estándar único de estructura de carpetas y nombres de archivo que cualquiera entienda de un vistazo. Ciclo de vida PARA arriba (inbox, proyectos, áreas, recursos, archivo), IDs decimales debajo (11.04), carpetas con nombres que dicen qué trabajo contienen (estructura que grita su propósito), una sola convención de nombres, un INDEX.md con responsable y fecha de revisión por carpeta, y reglas para archivar. Incluye un script que muestra el árbol, audita una carpeta existente y propone qué archivar; nunca mueve, renombra ni borra por sí solo."
---

# Carpetas: una estructura y un estándar de nombres

Cualquiera debería abrir la carpeta de un producto y saber qué se está haciendo, qué está activo y dónde poner cada cosa. Esta skill da la respuesta pensada para trabajar en equipo: **PARA** para el ciclo de vida, **IDs decimales** para poder citar cualquier carpeta ("mira el 12.04") y **nombres que gritan el propósito** (`riesgos-y-dependencias`, no `docs2`).

## El estándar en una pantalla

```
<producto>/
  00-inbox/                      sin clasificar; se vacía cada semana
  10-proyectos/                  trabajo con fecha de cierre
    11-<iniciativa>/
      11.01-descubrimiento   11.02-definicion   11.03-planeacion   11.04-riesgos-y-dependencias
      11.05-reuniones        11.06-decisiones   11.07-calidad-y-lanzamiento   11.08-reportes
  20-areas/                      responsabilidades continuas, sin fecha de cierre
    21-gobierno   22-presupuesto   23-operacion-y-soporte   24-interesados
  30-recursos/                   referencia: plantillas, investigación, glosario
  90-archivo/                    trabajo cerrado, solo lectura, los IDs no se reutilizan
  INDEX.md                       cada categoría e ID: responsable, estado, última revisión
  .pm/                           perfil (profile.json, profile.md)
```

En inglés los nombres son `inbox`, `projects`, `areas`, `resources`, `archive` y `discovery`, `definition`, `planning`, etcétera; los IDs son idénticos.

## Flujo

1. **Vista previa**: `python -I scripts/folder_standard.py plan --product "<nombre>" --initiative "<nombre>" --lang <en|es>` imprime el árbol. Muéstralo al usuario.
2. **Crear** solo tras la aprobación: el mismo comando con `--dest <carpeta> --apply --confirm`. Se niega a escribir en una carpeta que no esté vacía.
3. **Adoptar una carpeta existente**: corre `audit`, muestra los hallazgos, propone una lista de movimientos (ruta actual, ruta nueva, motivo) y espera aprobación antes de tocar nada. No muevas archivos tú mismo salvo que el usuario apruebe esa lista.
4. **Mantenerla sana**: cada semana se vacía el inbox; en cada hito se corre `audit`; lo que cerró se archiva (`references/index-and-lifecycle.md`).

## Reglas

- Las carpetas son por **propósito y ciclo de vida**, nunca por tipo de archivo (`pdfs/`, `varios/`).
- La profundidad máxima es de 4 niveles bajo el producto; el contenido vive en las carpetas con ID, que contienen archivos, no carpetas. Usa etiquetas en el INDEX en vez de anidar.
- Un proyecto está en `10-` solo mientras tenga fecha de cierre. Sin fecha de cierre es un área.
- Los IDs son permanentes: nunca se renumeran ni se reutiliza un ID archivado.
- Toda categoría e ID está en `INDEX.md` con un responsable. Una carpeta sin responsable pasa al líder del proyecto.
- Mover, renombrar y borrar son propuestas primero. Nada se envía ni se publica.
- Los nombres siguen `references/naming.md`; si el perfil (`.pm/profile.md`) declara otra regla, manda el perfil.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/structure.md` | Decides qué va dónde; decisiones PARA; agregas una iniciativa o un área; cómo encaja con los registros y ceremonias de este plugin |
| `references/naming.md` | Nombras una carpeta o un archivo, fechas, versiones, tipos de documento |
| `references/index-and-lifecycle.md` | Mantienes `INDEX.md`, el inbox semanal, el archivo y la auditoría |
| `references/scripts.md` | Corres `plan`, `audit` y `next-id` |
| `assets/index.md` | La plantilla de `INDEX.md` |

## Skills relacionadas

`/pm:work-system-setup` (espacio de documentación dentro de una herramienta), `/pm:records` (SSOT y registros), `/pm:profile-setup` (rutas del perfil), `/pm:orchestration` (encola la auditoría).

## Cómo saber que funcionó

- Una persona nueva encuentra el plan vigente, la última decisión y el último reporte en menos de dos minutos sin preguntar.
- `audit` reporta cero errores; las advertencias están corregidas o listadas con un responsable.
- Cada categoría e ID tiene responsable y fecha de revisión en `INDEX.md`.
- El inbox está vacío al terminar la semana.
