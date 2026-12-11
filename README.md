# analisiscenso
Proyecto de visualización y análisis del Censo Nacional de Población y Viviendas 2022 de Argentina, mediante gráficos interactivos y tableros de información (dashboards) en una página web.

## Tablero interactivo

Abrir `index.html` en un navegador para recorrer cinco paneles: resumen ejecutivo, territorio, hogares y servicios, población, y educación y salud. Los gráficos se alimentan de `censo_data.js`, generado a partir de `datos_censo_2022.xlsx`; no requiere instalar librerías ni conectarse a un servidor. Los selectores permiten cambiar indicadores, y el botón de exportación imprime el panel activo o permite guardarlo como PDF desde el navegador.

El tablero incluye indicadores comparativos de Catamarca y Argentina, rankings provinciales y departamentales, servicios por provincia, combustibles para cocinar, series históricas, estructura por edad y sexo, cobertura de salud y nivel educativo. Los porcentajes y las brechas se presentan con sus universos y unidades indicados en cada panel.

Para regenerar los datos web a partir del Excel, ejecutar `python generar_datos_censo.py` desde esta carpeta. El tablero usa SVG y HTML nativos, por lo que funciona sin dependencias de gráficos externas.

Fuente principal: INDEC, [Censo Nacional 2022, resultados definitivos](https://censo.gob.ar/index.php/datos_definitivos/). La serie histórica 1869–2022 conserva la fuente indicada en la planilla: [DGEC de Entre Ríos](https://www.entrerios.gov.ar/dgec/censos-historicos/).

## Fuentes y contexto

La página incluye un apartado con el origen de los datos, una síntesis sobre qué releva un censo y notas históricas del operativo argentino. Las referencias enlazan a publicaciones del INDEC y a la fuente de la serie histórica consignada en la planilla.
