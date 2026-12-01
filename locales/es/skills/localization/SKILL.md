---
name: localization
description: "Úsala cuando las skills, las plantillas o los mensajes deban existir en otro idioma o configuración regional: agregar un idioma, revisar una traducción, encontrar qué quedó obsoleto cuando cambió el inglés, instalar una carpeta de skills localizada o declarar qué idioma usa cada audiencia. Cubre la estructura de la carpeta de la configuración regional, el glosario, el flujo por lotes con el script i18n (init, status, tasks, check, stamp, install), lo que nunca debe traducirse y cómo el servidor MCP elige los mensajes y los encabezados de los registros por idioma."
---

# Localization: skills en cualquier idioma

El inglés bajo `skills/` es la fuente. Un idioma es una carpeta `locales/<code>/` (por ejemplo `es`, `pt-BR`), y agregar uno no requiere cambios de código. Esta skill es el método; `scripts/i18n.py` hace el trabajo mecánico (biblioteca estándar, sin red).

## Qué contiene una configuración regional

| Archivo | Contiene |
|---|---|
| `skills/` | Los archivos traducidos, en las mismas rutas relativas que `skills/` |
| `runtime.json` | Lo que el servidor MCP y los scripts muestran o interpretan: textos de mensajes, nombres de encabezado de registro por campo, nombres de niveles, estados de cierre, palabras de sí y de terminado |
| `glossary.json` | Término a traducción, entregado a cada traductor para que los términos se mantengan consistentes |
| `meta.json` | Código de la configuración regional, nombre para mostrar, el texto del encabezado de cierre, estado |
| `manifest.json` | El hash de cada archivo fuente en inglés en el momento en que se tradujo, que es como se detectan los archivos obsoletos |

## El flujo de trabajo

1. **Crea el esqueleto:** `python scripts/i18n.py init <code> --name "<name>" --closing "<closing heading>"`. Escribe `runtime.json` con valores en inglés para traducir.
2. **Declara el glosario** (`glossary.json`) con los términos que deben ser uniformes: riesgo, dependencia, interesado, sprint, backlog, hito, definición de terminado. Decide con el usuario qué términos en inglés se quedan (por ejemplo `backlog`).
3. **Traduce primero `runtime.json`:** mensajes, nombres de encabezado de cada campo de registro (conserva los nombres en inglés y agrega los tuyos), nombres de niveles, palabras de estado. Estas cadenas se interpretan, así que los encabezados deben coincidir exactamente con los que usan las plantillas traducidas.
4. **Planea los lotes:** `python scripts/i18n.py tasks <code> --batch-kb 60` imprime paquetes de trabajo como JSON (archivos faltantes y obsoletos, con reglas y glosario). Entrega cada lote a un traductor o al agente `translator`. Los lotes son independientes.
5. **Traduce** siguiendo `references/translation-rules.md`.
6. **Verifica:** `python scripts/i18n.py check <code>` comprueba cada archivo traducido contra su fuente: encabezado de cierre, nombre en el frontmatter, conjuntos de comandos y rutas, marcadores de posición, validez del JSON y que los encabezados de los registros aún se interpreten. Corrige cada problema que enumere.
7. **Sella:** `python scripts/i18n.py stamp <code>` registra que la traducción coincide con el inglés de hoy. Cuando el inglés cambie después, `status` muestra esos archivos como obsoletos.
8. **Úsala:** `python scripts/i18n.py install <code> --dest <skills folder>` construye una carpeta de skills localizada: el inglés con los archivos traducidos encima, de modo que una traducción faltante recurre al inglés en lugar de desaparecer. Define `language` en el perfil con el código para que el servidor MCP responda en ese idioma.

## Qué idioma para qué audiencia

El perfil puede declarar una configuración regional por audiencia (`languages.internal`, `languages.product`, `languages.stakeholders`). La entrevista de voz y tono (`/pm:writing`) las registra en `.pm/voice.md`. El idioma de las propias skills y los idiomas de las audiencias son independientes: un equipo hispanohablante puede usar las skills en inglés y aun así redactar sus informes en español.

## Nunca se traduce

Nombres de skills y comandos `/pm:`, nombres de archivos y rutas, claves JSON y claves del perfil, nombres de herramientas MCP, nombres de scripts y líneas de comando, claves del frontmatter, el valor de `name:`, identificadores como `R-001` o `Q-001`, niveles de evidencia E0 a E3 y `{{placeholders}}`.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/translation-rules.md` | Traduces archivos o das instrucciones a un traductor: reglas, encabezados de registro, ejemplos, errores típicos |
| `references/maintaining-a-locale.md` | El inglés cambió, una configuración regional parece obsoleta o quieres publicar una configuración regional |

## Cómo saber que funcionó

- `i18n.py check <code>` no reporta problemas y `status <code>` no muestra archivos faltantes ni obsoletos después de `stamp`.
- Un perfil con `language` definido en el nuevo código produce diagnósticos e interpretación de registros en ese idioma, con respaldo en inglés para cualquier mensaje sin traducir.
- `install` produce una carpeta de skills donde cada skill carga, traducida cuando hay traducción y en inglés en lo demás.
