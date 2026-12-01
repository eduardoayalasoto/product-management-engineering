# Objetivos en cascada entre niveles

Propósito: vincular los objetivos de la empresa, del producto y de los equipos para que cada nivel apoye al de arriba, medir qué tan bien se alinean y mantener el ritmo trimestral.
Úsalo cuando: varios equipos fijan metas en el mismo periodo, las metas de un equipo no sirven visiblemente a la empresa, o necesitas auditar un conjunto de metas en busca de huecos y sobrecarga. Escribir un solo conjunto de objetivos y puntuarlos se cubre en `/pm:definition`.

## 1. El modelo en cascada

| Nivel | Función | Responsable |
|---|---|---|
| Empresa | Objetivos estratégicos fijados por la dirección | Equipo ejecutivo |
| Producto | Cómo contribuye la organización de producto a las metas de la empresa | Líder de producto |
| Equipo | Iniciativas y entregables específicos | Product managers y líderes técnicos |

Tres tipos de alineación:

| Tipo | Significado | Meta |
|---|---|---|
| Vertical | Cada objetivo apoya a uno de arriba | Casi todos los objetivos ligados a un padre |
| Horizontal | Los equipos se coordinan; sin metas duplicadas ni en conflicto | Sin traslape sin un responsable acordado |
| Temporal | Las metas trimestrales construyen hacia la meta anual | Una progresión visible entre trimestres |

**Contribución.** Cada nivel es dueño de una parte del nivel de arriba. Puntos de partida típicos: producto es dueño del 20-50% (alrededor del 30%) de los resultados clave de la empresa; cada equipo, del 15-35% (alrededor del 25%) de los de producto. Calibra según el número de equipos, su tamaño y su importancia estratégica. Los equipos de plataforma o infraestructura suelen apoyar todos los objetivos; los equipos especialistas (datos, machine learning) solo los pertinentes.

## 2. Reglas de redacción por nivel

- De tres a cinco objetivos por nivel, de tres a cinco resultados clave por objetivo.
- Un objetivo es **claro** (sin ambigüedad), **atractivo** (vale la pena movilizarse en torno a él) y **retador** (una meta ambiciosa). Forma del resultado clave: «[verbo] [métrica] de [línea base] a [meta] para [fecha]».
- Tipos de resultado clave: basado en métrica (la mayoría), basado en hitos (entregables binarios), basado en salud (mantener estable). Prefiere las métricas; mezcla adelantadas y rezagadas.

| Antipatrón | Problema | Mejor |
|---|---|---|
| «Aumentar los ingresos» | Demasiado vago | «Hacer crecer los ingresos recurrentes empresariales a una cifra definida» |
| «Ser los mejores» | No es medible | «Alcanzar el puntaje de satisfacción más alto de la categoría» |
| «Corregir errores» | Demasiado táctico | «Mejorar la confiabilidad de la plataforma» |
| «Lanzar la funcionalidad X» | Es una salida, no un resultado | «Mejorar [métrica] mediante [capacidad]» |

Familias de métricas de las que sacar resultados clave: adquisición, activación, retención, ingresos, interacción, satisfacción, eficiencia.

## 3. Puntaje de alineación

| Dimensión | Peso | Mide |
|---|---|---|
| Vertical | 40% | Proporción de objetivos con un padre válido |
| Horizontal | 20% | Proporción de objetivos de equipo que no duplican los de otro equipo |
| Cobertura | 20% | Proporción de objetivos de la empresa con al menos un objetivo de apoyo debajo |
| Balance | 20% | Distribución pareja de objetivos entre equipos |

| Total | Lectura |
|---|---|
| 90-100 | Excelente, bien en cascada |
| 80-89 | Bueno, brechas menores |
| 70-79 | Adecuado, requiere atención |
| 60-69 | Deficiente, brechas importantes |
| Menos de 60 | Desalineado: reestructura |

Metas: vertical por encima de 90, horizontal por encima de 75, cobertura por encima de 80, balance por encima de 80. Señales de alerta: vertical por debajo de 70, horizontal por debajo de 50, cobertura o balance por debajo de 60. El ayudante `scripts/okr_alignment.py` (`references/scripts.md`) calcula esto a partir de una cascada en JSON y revisa conteos, responsables, líneas base, metas y resultados clave que parecen tareas.

**Señales de advertencia:** objetivos idénticos en todos los equipos (sin especialización); un objetivo de la empresa sin responsable; un solo equipo cargando con todo; objetivos que cambian cada semana; resultados clave que son actividades.

## 4. Ritmo trimestral

| Cuándo | Actividad |
|---|---|
| Dos semanas antes | La dirección redacta los objetivos de la empresa |
| Una semana antes | Redacción de producto y de los equipos |
| Semana 0 | Finalizar y revisar la alineación |
| Semana 2 | Primer seguimiento; ajustar si hace falta |
| Semana 6 | Revisión a mitad del trimestre |
| Semana 10 | Reflexión previa al cierre |
| Semana 12 | Puntuar, registrar aprendizajes, trasladar o cerrar |

**Formato del seguimiento:** confianza (rojo, amarillo, verde); avance desde la última vez; bloqueos; peticiones; pronóstico del puntaje al final del trimestre. Puntúa los resultados clave de 0 a 1: 0.0-0.3 rojo, 0.4-0.6 amarillo, 0.7-0.9 verde, 1.0 terminado; puntuar 1.0 de forma constante significa que las metas son demasiado suaves.

**Vínculo anual:** enuncia la meta anual y da a cada trimestre un paso medible hacia ella, para que los trimestres construyan en lugar de reiniciar.

## 5. Lista de verificación antes de finalizar

- 3-5 objetivos por nivel y 3-5 resultados clave cada uno; cada resultado clave tiene línea base y meta.
- Padres validados; sin objetivos en conflicto entre equipos; un responsable en cada objetivo.
- Cadencia y fechas de seguimiento fijadas.
- Los objetivos de la empresa sin ningún equipo debajo se asignan o se descartan a propósito.

## Cómo saber que funcionó

- Todo objetivo que no es de nivel superior nombra un padre existente, y todo objetivo de la empresa tiene apoyo debajo o una razón registrada.
- Ningún resultado clave es una tarea, y cada uno tiene línea base, meta y responsable.
- El puntaje de alineación está registrado con su fecha, y todo puntaje por debajo de 60 tiene un plan de reestructura.
