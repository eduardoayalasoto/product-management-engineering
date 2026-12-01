# Flujo: write-prd (documento de requerimientos y luego atacarlo)

Propósito: producir un documento de requerimientos de producto esbelto a partir de una idea o un problema y, de forma opcional, someter a un red team los supuestos que sostienen el plan antes de comprometerse.
Úsalo cuando: hay que acordar el alcance con los interesados y con ingeniería, o un plan existente necesita una segunda mirada exigente antes de comprometerte.

## Parte 1: escribir el PRD

1. **Recibe el insumo en cualquier forma**: nombre de una funcionalidad, planteamiento del problema, solicitud de un usuario, idea vaga o material cargado (brief, investigación, hilo, correo). (`/pm:definition`)
2. **Llena solo los vacíos que importan.** Extrae lo que da el insumo; responde lo que la investigación pueda responder en lugar de preguntarlo. Si falta cualquiera de tres cosas, pregunta en un solo mensaje, con tres preguntas como máximo: el problema del usuario (quién, qué tanto duele), los usuarios objetivo (segmento, solución alternativa actual), las métricas de éxito (qué se mueve si funciona). Pregunta por restricciones, antecedentes y alcance solo si el usuario quiere la versión detallada. Si el usuario dice "solo escríbelo", marca los vacíos como supuestos.
3. **Genera el documento**, esbelto por defecto (una o dos páginas), detallado si se pide. Encabezado: título, autor, fecha, estado Borrador. Ocho secciones: resumen, contactos (si se conocen), antecedentes, objetivo, segmentos de mercado, propuestas de valor, solución, lanzamiento. Los segmentos y las propuestas de valor siempre están presentes; cada propuesta usa seis partes (quién, por qué, qué había antes, cómo, qué hay después, alternativas). Pon en lanzamiento lo que la primera versión no hará, y en solución lo que se desconoce como supuestos y preguntas abiertas.
4. **Revisa.** Indica en una línea lo que dejaste fuera a propósito. Ofrece: la versión detallada o una sección ampliada; acotar todavía más el alcance; un pre-mortem (`references/workflow-pre-mortem.md`); dividirlo en historias (`references/workflow-write-stories.md`); una actualización para interesados (`/pm:stakeholders`). Guarda como Markdown en la ubicación que nombra el perfil y registra las decisiones (`/pm:records`).

Reglas: ten opinión sobre el alcance (un documento acotado vale más que uno amplio y vago); si la idea es demasiado grande, propón fases y especifica solo la fase 1; lo que no es meta importa tanto como las metas; las métricas deben ser específicas ("subir el NPS de 32 a 45 en los 90 días posteriores al lanzamiento", no "mejorar el NPS"); las preguntas abiertas deben estar realmente sin resolver; integra la investigación en los antecedentes con su atribución.

## Parte 2: red team del plan

Insumo: un PRD, roadmap, memo de estrategia, una apuesta de una línea o "el documento actual". (`/pm:discovery`, revisión adversarial)

1. Extrae cada afirmación y quédate solo con las que sostienen el plan (si son falsas, el plan muere).
2. Para cada una, enuncia la versión más sólida de la afirmación y luego ataca esa versión; sin hombres de paja.
3. Escribe cada falla como "Falla si ___", concreta y falsable.
4. Ordena por (impacto si estamos equivocados) x (probabilidad de estar equivocados) x (lo barato que es probarlo). Trata el riesgo como real a menos que el plan cite evidencia en contra, pero di con claridad lo que está bien razonado y nunca inventes una debilidad.

Salida: **principales supuestos letales** (de tres a cinco): afirmación, falla si, evidencia por conseguir esta semana, criterio para descartar, prueba más barata; **lo que está bien razonado**; **lo que no se pudo evaluar**. Abre con el orden de prioridad. Si el plan es sólido, dilo y nombra lo único que todavía vale la pena revisar. Se distingue de un pre-mortem: el pre-mortem narra el fracaso a posteriori; el red team ataca los supuestos vigentes y te entrega la prueba. Pregunta al usuario antes de agregar una pasada con un segundo modelo. Ofrece convertir el supuesto principal en un experimento, correr un pre-mortem o reescribir la sección más riesgosa.

## Cómo saber que funcionó

- El documento nombra sus tres insumos (problema, usuarios, métricas) o marca como supuesto cada uno que falte, y la sección de lanzamiento lista las exclusiones.
- Las métricas de éxito llevan línea base, meta y fecha.
- El resultado de un red team tiene como máximo cinco supuestos, cada uno con un criterio para descartar y una prueba que se puede correr esta semana.
