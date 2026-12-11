# Historial — Trabajo Practico 2

## Tarea 01 — Incorporar la planilla censal al repositorio
**Fecha:** 2026-12-10
**Pedido:** llevar `datos_censo_2022.xlsx` desde Descargas a esta carpeta y subir los cambios al repositorio `analisiscenso`.
**Qué se hizo:** se agregó la planilla al repositorio en un commit local (`Add 2022 census data workbook`) y se aplanó la estructura para que el repositorio quede directamente en `C:\IAGenerativa\Trabajo Practico 2`. La copia tiene 14 hojas y coincide con la fuente por SHA-256. El archivo original de Descargas se conservó porque esta sesión no puede eliminar archivos fuera del espacio de trabajo. El push del commit quedó pendiente por falta de conexión con `github.com:443`.
**Qué falta:** publicar el commit local en `origin/main` cuando haya conexión con GitHub. Si se necesita completar el traslado en vez de mantener una copia, eliminar manualmente el original de Descargas.

## Tarea 02 — Crear tableros interactivos del Censo 2022
**Fecha:** 2026-12-10
**Pedido:** crear una página web profesional, con diferentes gráficos y tableros basados en `datos_censo_2022.xlsx`, para presentar ante la Dirección de Estadística y Censos.
**Qué se hizo:** se creó `index.html` con cinco vistas de análisis y `censo_data.js` con las tablas extraídas de las 13 hojas de datos de la planilla. Incluye indicadores clave, comparación Catamarca/Argentina, rankings de provincias y departamentos, mapa de calor de servicios, combustible para cocinar, serie histórica, estructura por edades y sexo, cobertura de salud, educación, filtros y exportación del panel activo a impresión/PDF. Se agregó `generar_datos_censo.py` para regenerar el archivo de datos web desde el Excel. Se indicó la fuente INDEC y se mantuvo separada la referencia de la serie histórica. Se verificó que la suma de población provincial (45.892.285) y departamental de Catamarca (429.562) coincide con los totales de la planilla, y que los hogares sumados en la tabla de combustible (15.932.302) coinciden con el total nacional.
**Qué falta:** publicar la página y los archivos del tablero en `origin/main` cuando haya conexión con GitHub.

## Tarea 03 - Actualizar estilo y agregar contexto censal
**Fecha:** 2026-12-11
**Pedido:** cambiar la gama de colores por una apropiada para un tablero estadístico, hacer más dinámicas las tarjetas del resumen y otras partes de los gráficos, e incorporar un apartado con fuentes, significado e historia breve del Censo.
**Qué se hizo:** en `index.html` se adoptó una paleta sobria de azul pizarra, turquesa y ámbar; se añadieron efectos suaves de foco/hover a las tarjetas KPI y filas de barras, y un bloque adaptable con definición del censo, antecedentes desde 1869, cambios del operativo 2022 y enlaces a fuentes del INDEC y DGEC de Entre Ríos. Se respetan preferencias de movimiento reducido.
**Qué falta:** nada.

## Tarea 04 - Cambiar la paleta visual
**Fecha:** 2026-12-11
**Pedido:** probar otra gama de colores porque la propuesta anterior no gustó y se parecía a la paleta previa.
**Qué se hizo:** se reemplazó la combinación azul-verde por una paleta claramente distinta de ciruela e índigo, con fondo cálido y acentos coral y ámbar. Se actualizaron también los colores de barras, series, mapas de calor, comparaciones y categorías de gráficos para mantener consistencia.
**Qué falta:** recibir la impresión del usuario sobre esta nueva propuesta.

## Tarea 05 - Dar mayor dinamismo a las tarjetas
**Fecha:** 2026-12-11
**Pedido:** hacer que las tarjetas se muestren más dinámicas y resalten un poco más.
**Qué se hizo:** se reforzó la elevación, sombra y borde al interactuar con las tarjetas KPI y las tarjetas de gráficos; se agregó una banda de acento animada y un realce leve de los valores y títulos. El estado se activa con mouse, teclado o toque, y respeta la preferencia de movimiento reducido.
**Qué falta:** nada.

## Tarea 06 - Intentar publicar los cambios del tablero
**Fecha:** 2026-12-11
**Pedido:** subir los cambios de estilo, interactividad y contexto del tablero a GitHub.
**Qué se hizo:** se guardaron los cambios en el commit local `2e18742` (`Refresh dashboard palette and card interactions`). El intento de `git push origin main` falló porque no hubo conexión con `github.com:443`; los cambios permanecen en la rama local `main`.
**Qué falta:** cuando haya conexión, ejecutar `git push origin main` desde esta carpeta para publicar los commits locales pendientes.

## Tarea 07 - Resaltar más los bordes de las tarjetas
**Fecha:** 2026-12-11
**Pedido:** hacer que los bordes de las tarjetas resalten un poco más.
**Qué se hizo:** se aumentó levemente el grosor y contraste del borde de las tarjetas KPI y de gráficos, y se oscureció el borde durante hover, foco de teclado o toque para que el realce previo se note mejor.
**Qué falta:** nada.

## Tarea 08 - Dar dinamismo al menú de navegación
**Fecha:** 2026-12-11
**Pedido:** hacer más dinámicas y resaltantes las opciones del menú (Resumen ejecutivo, Territorio y las demás vistas).
**Qué se hizo:** se agregó una respuesta visual breve al hover, una marca lateral animada para la vista activa, realce del icono y un indicador de flecha; se conserva el contraste del menú oscuro y la paleta ciruela/índigo con acento coral.
**Qué falta:** nada.

## Tarea 09 - Intentar publicar los cambios de tarjetas y navegación
**Fecha:** 2026-12-11
**Pedido:** subir a GitHub los cambios recientes de estilo e interacción.
**Qué se hizo:** se guardaron los cambios en el commit local `b5632a4` (`Polish card borders and navigation interactions`). El `git push origin main` no pudo conectar con `github.com:443`, por lo que el commit permanece en `main` local.
**Qué falta:** publicar cuando haya conexión con `git push origin main`, ejecutado desde `C:\IAGenerativa\Trabajo Practico 2`.
