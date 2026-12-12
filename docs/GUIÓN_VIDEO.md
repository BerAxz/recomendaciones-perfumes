# RandomParfums · Guion para dos voces

Duración prevista de 2 min 55 s. Abrir las vistas antes de grabar y ampliar las filas citadas. Las indicaciones de pantalla no se leen.

## 00:00–00:20 · Luis
**Pantalla** — Título del README y tabla de ejemplos.

Somos Luis Jaramillo y Bastian Almonacid. Cuando alguien pide un perfume parecido a uno que ya conoce, ¿cómo podemos explicar qué otra fragancia probar? En RandomParfums usamos las combinaciones de notas del catálogo para orientar a consumidores y vendedores.

## 00:20–00:45 · Bastian
**Pantalla** — Procedencia en el README y primera tabla del notebook 01 con Top, Middle y Base.

Trabajamos con 24.063 fichas y 18 columnas. Comprobamos que nuestro archivo es idéntico al de FragRec mediante su huella digital. Las fichas enlazan a Fragrantica. Cambiamos la propuesta inicial de Google Shopping porque aquí encontramos directamente las notas de salida, corazón y fondo de cada fragancia.

## 00:45–01:15 · Luis
**Pantalla** — [Perfil](../results/perfil.png) y tabla de pares al final de 01.

Todas las fichas tenían información en las tres etapas. Unificamos la escritura y contamos cada nota una sola vez por perfume. Encontramos 1.668 notas distintas y una mediana de nueve por ficha. La bergamota aparece junto al almizcle en 4.455 perfumes. Pero el almizcle por sí solo aparece en casi once mil. ¿Cómo saber si una combinación destaca por encima de esa popularidad?

## 01:15–02:00 · Bastian
**Pantalla** — [Comparación](../results/comparacion.png), tabla de métricas del README y primera regla de B en 02.

Usamos FP-Growth para encontrar pares y tríos de notas. Cada perfume es una transacción. El soporte mide qué fracción del catálogo contiene la combinación. La confianza indica con qué frecuencia aparece la nota sugerida cuando ya están las notas de partida. El lift compara esa frecuencia con la habitual.

Con mínimos de uno y treinta por ciento obtuvimos 2.619 reglas. Con dos y cincuenta por ciento quedaron 266. Con cinco y setenta por ciento no quedó ninguna. Elegimos la opción intermedia porque mantiene una cobertura del 95,59 por ciento y todas sus reglas tienen lift superior a uno.

## 02:00–02:40 · Luis
**Pantalla** — En 03, mostrar “Tu consulta” con ID 12 y filtro mujer. Desplazar la tabla hasta la regla y sus métricas.

Probemos Cherry Lady. Entre sus notas están el durazno y el sándalo. De 951 perfumes con ambas notas, 518 incluyen también rosa. Eso da un soporte del 2,15 por ciento y una confianza del 54,47 por ciento. El lift de 2,14 indica que la rosa aparece más del doble de lo habitual. El primer resultado es Layali Rouge, que conserva las dos notas e incorpora rosa. Ordenamos por confianza multiplicada por lift y usamos la proporción de notas compartidas para desempatar.

## 02:40–02:55 · Bastian
**Pantalla** — Conclusiones del README y nombres del equipo.

Podemos explicar cada propuesta con datos del catálogo. La concentración en ocho notas sugeridas limita la variedad. Para saber si los consumidores disfrutan las recomendaciones necesitamos evaluar sus preferencias directamente.
