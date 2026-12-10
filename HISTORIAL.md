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
