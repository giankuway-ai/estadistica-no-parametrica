# 4. Varias muestras

Anderson-Darling, mediana, Kruskal-Wallis, Van der Waerden, Jonckheere-Terpstra, Levene, Fligner-Killeen, Klotz, Conover.

<p align="center"><a href="https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html"><img src="../../assets/clase-4.svg" width="640" alt="Tres grupos se ordenan juntos y se compara su rango medio con el esperado"></a></p>

<p align="center"><sub>Ejemplo a mano de Kruskal-Wallis: si los grupos fueran iguales, cada rango medio estaría cerca de 5.</sub></p>

## Para estudiar

**[⬇️ Descargar la clase](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/clase-04_varias-muestras-independientes.html)** (HTML, funciona sin internet) · **[Abrir en el navegador](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html)**

Trae la teoría, ejemplos a mano, problemas resueltos y la PC4 paso a paso.

## Del profesor

| Material | Archivo |
|---|---|
| Script de la clase | [04_varias-muestras-independientes.R](04_varias-muestras-independientes.R) |
| Datos de la clase | [Caso 4.xlsx](Caso%204.xlsx) |
| Práctica dirigida 4 | [script](../../practicas-dirigidas/PD4/PD4.R) · [datos](../../practicas-dirigidas/PD4/PD4.xlsx) |
| Práctica calificada 4 | [enunciado](../../practicas-calificadas/PC4/PC4-enunciado.pdf) · [script](../../practicas-calificadas/PC4/PC4.R) · [datos](../../practicas-calificadas/PC4/PC4.xlsx) |

## Material extra

[abrir](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-4.html) · [descargar](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/material-extra-clase-4.html): los libros junto a esta clase, con páginas y problemas resueltos.

## Para ahondar

Pruebas ligadas a esta clase que aquí todavía no se explican. Cada una lleva a una fuente gratuita, casi todas en inglés.

<!-- ahondar -->

| Prueba | Qué responde | Dónde estudiarla |
|---|---|---|
| **Dwass-Steel-Critchlow-Fligner** | ¿Qué grupos difieren, si ordeno de nuevo en cada par? | [ayuda de PMCMRplus](https://search.r-project.org/CRAN/refmans/PMCMRplus/html/dscfAllPairsTest.html) |
| **Mack-Wolfe** | ¿El efecto sube hasta un punto y luego baja? | [ayuda de PMCMRplus](https://search.r-project.org/CRAN/refmans/PMCMRplus/html/mackWolfeTest.html) |
| **W de Kendall** | ¿Cuánto se parecen los rangos que dan varios jueces? | [Mangiafico, Friedman](https://rcompanion.org/handbook/F_10.html) · [ayuda de DescTools](https://search.r-project.org/CRAN/refmans/DescTools/html/KendallW.html) |
| **Dos factores con rangos alineados (ART)** | ¿El efecto de un factor depende del otro? | [Mangiafico, rangos alineados](https://rcompanion.org/handbook/F_16.html) · [guía de ARTool](https://cran.r-project.org/web/packages/ARTool/readme/README.html) |
| **PERMANOVA** | ¿Difieren los grupos en varias medidas a la vez? | [ayuda de vegan](https://search.r-project.org/CRAN/refmans/vegan/html/adonis.html) |

<!-- /ahondar -->

Qué temas del curso y cuáles extra tiene esta clase: [todos los temas](../../guia/temas.md#la-lista).

[← 3. Pareadas y dos independientes](../03_pareadas-y-dos-independientes/README.md) · [Inicio](../../README.md)
