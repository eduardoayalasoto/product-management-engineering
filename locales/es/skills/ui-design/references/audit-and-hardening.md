# Crítica, auditoría, endurecimiento y pulido

Las revisiones previas al lanzamiento para recorridos nuevos o con cambios importantes y para cambios al kit: crítica de capturas, auditoría con puntaje y severidades, endurecimiento ante entradas hostiles y fallas, y orden de pulido.
Úsalo cuando toquen las revisiones visuales completas (`references/review.md`).

## Crítica de capturas (por pantalla, tres rondas como máximo)

Captura a 1440, 768 y 390. Responde por escrito: ¿Lo más grande es la respuesta? ¿Los bordes se alinean? ¿El color está solo en datos, estado y la única acción principal? ¿Los números suman y se alinean? ¿Los ceros y los guiones se leen bien? ¿Las muestras de la leyenda coinciden con las marcas? ¿El layout de teléfono se pliega bien? Corrige lo peor tres veces y vuelve a mirar. Si un problema se ve en una captura, es real, diga lo que diga el código.

## Auditoría con puntaje y severidad

- Cinco dimensiones, cada una de 0 a 4: accesibilidad; rendimiento; temas (colores fijos en el código, modo oscuro roto); responsivo (anchos fijos, objetivos pequeños, scroll lateral, escalado de texto); integridad de la implementación. Sobre 20: 18+ excelente, 14+ bueno, 10+ aceptable, 6+ pobre, menos de 6 crítico.
- Cada hallazgo indica severidad, ubicación, impacto, el estándar incumplido y la corrección; nunca reportes un hallazgo sin verificar.
- **P0** bloquea la tarea: corrige ya. **P1** dificultad significativa o rompe WCAG AA: corrige antes de la revisión o el lanzamiento para el que se corrió la auditoría. **P2** una molestia con salida alterna: siguiente pasada. **P3** pulido. Desempate: ¿una persona contactaría a soporte por esto? Si sí, al menos P1.
- Crítica heurística: las diez heurísticas de Nielsen, de 0 a 4 cada una (la mayoría de las interfaces reales caen entre 20 y 32 de 40); a lo sumo cuatro opciones visibles en un punto de decisión; recorre la acción principal como usuario avanzado, usuario con necesidades de accesibilidad, usuario primerizo y usuario móvil distraído. Fallas de carga cognitiva: 0-1 baja, 2-3 moderada, 4+ crítica. Escribe la crítica antes de leer la salida de cualquier detector automático.

## Endurecer y pulir

- Entradas de prueba: nombres de más de 100 caracteres; texto vacío y de un carácter; emoji, de derecha a izquierda, CJK y texto con acentos; números enormes; más de 1,000 elementos y más de 50 opciones.
- Cada falla de API tiene su propio estado: 400 validación, 401 a inicio de sesión, 403 permiso, 404 no encontrado, 429 límite de tasa, 500 genérico con una vía para pedir ayuda. Deja de 30 a 40 % de holgura para texto traducido; usa manejo de números, fechas y plurales según la configuración regional. Pulsa enviar diez veces seguidas; conserva lo escrito ante un error; un componente fallido nunca bloquea la pantalla; haz zoom al 200 %; un arrastre interrumpido limpia su estado.
- Orden de pulido: tareas rotas y rutas inaccesibles; estados faltantes; flujo, responsivo y deriva del kit; inconsistencias visuales y de movimiento; limpieza de código. Clasifica primero cada deriva (token faltante, caso único, desajuste conceptual, defecto local). Cada control tiene comportamiento por defecto, hover, focus, active, disabled, loading, error y éxito. Promueve a tokens los valores reutilizables; no abstraigas una excepción local. Lee tu propio diff para detectar cambios innecesarios.
- Rechaza: tarjetas anidadas, etiquetas «eyebrow», texto con degradado, bordes laterales de color de más de 1 px, vidrio decorativo, sparklines que sustituyen el contenido, emoji como íconos, un modal para una tarea que no necesita interrupción ni foco protegido. Escala tipográfica fija, transiciones de 150 a 250 ms, superposiciones que escapan del recorte. «Si el botón de guardar se ve distinto en dos lugares, uno está mal».
- Revisiones a mano: líneas de más de unos 80 caracteres, interlineado menor a 1.3, niveles de encabezado omitidos, texto menor a 12 px, interletraje amplio en texto de cuerpo, el mismo texto literal tres veces en una tarjeta.

## Cómo saber que funcionó

- Existe una auditoría con puntaje, con severidades y ubicaciones, y no hay P0 ni P1 abiertos.
- Cada pantalla pasó la crítica en tres rondas o menos.
- Cada control tiene definidos los ocho comportamientos, y cada clase de falla de API tiene su propio estado.
