# Valor ganado, versión ligera

Propósito: responder «¿el dinero gastado está en línea con el trabajo terminado?». Gastar el 50% dice poco si solo el 30% del alcance está hecho.

Úsalo cuando: el proyecto tenga un plan con hitos o puntos de historia y la actualización necesite una sola vista de costo y cronograma juntos.

## Definiciones

| Término | Significado | Cómo obtenerlo |
|---|---|---|
| Presupuesto al término (BAC) | Presupuesto total aprobado | Registro |
| Valor planeado (PV) | Presupuesto del trabajo que debería estar hecho a hoy | BAC x % completado planeado a hoy |
| Valor ganado (EV) | Presupuesto del trabajo realmente hecho | BAC x % completado real |
| Costo real (AC) | Dinero realmente gastado | Registro, columna Gastado |

El porcentaje completado debe salir de algo verificable: hitos aceptados, historias terminadas, o puntos completados sobre el total de puntos. Nunca del esfuerzo percibido.

## Índices

| Índice | Fórmula | Lectura |
|---|---|---|
| Desempeño del cronograma (SPI) | EV / PV | Por encima de 1: adelantado; por debajo de 1: atrasado |
| Desempeño del costo (CPI) | EV / AC | Por encima de 1: por debajo del costo; por debajo de 1: por encima del costo |
| Variación del cronograma | EV - PV | Negativa: atrasado |
| Variación del costo | EV - AC | Negativa: por encima del costo |
| Estimado al término (EAC) | BAC / CPI | Costo final proyectado si continúa la tendencia |
| Variación al término | BAC - EAC | Negativa: sobrecosto esperado |

## Ejemplo resuelto

Presupuesto de 50,000 en 8 semanas. En la semana 4, el plan dice 50% hecho, en realidad hay 45% hecho y se han gastado 25,000.
PV = 25,000. EV = 22,500. AC = 25,000. SPI = 0.90. CPI = 0.90. EAC = 55,556, un sobrecosto esperado de cerca de 5,556.

## Leer el par

| SPI | CPI | Significado | Acción típica |
|---|---|---|---|
| >= 1 | >= 1 | En curso | Continuar |
| < 1 | >= 1 | Lento pero barato | Revisa la capacidad y los bloqueos |
| >= 1 | < 1 | Rápido pero costoso | Revisa el retrabajo y las tarifas |
| < 1 | < 1 | Tarde y costoso | Escala con opciones |

Valores por defecto: 0.95-1.05 verde, 0.85-0.95 ámbar, por debajo de 0.85 rojo.

## Precauciones

- Al inicio del proyecto los índices oscilan mucho; léelos a partir de cerca de 20% completado.
- Cuenta el trabajo como hecho solo cuando cumple el criterio de «Terminado cuando» (`/pm:definition`).
- Si el presupuesto incluye costos fijos pagados por adelantado, compara el AC con un plan que también los muestre por adelantado.

## Cómo saber que funcionó

- PV, EV y AC provienen de fuentes declaradas y la fecha está escrita.
- SPI y CPI se muestran junto con el EAC.
- El porcentaje completado se basa en trabajo aceptado, no en opinión.
- Un índice fuera del rango verde tiene una reacción registrada.
