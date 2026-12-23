# Estadística No Paramétrica

![Animación del curso](assets/banner.svg)

Un HTML por clase. **Descargar** guarda el archivo y funciona sin internet; **Abrir** lo muestra en el navegador.

| Clase | Contenido | Descargar | Abrir |
|---|---|---|---|
| — | Mapa general: cómo se conectan las pruebas | [⬇️ HTML](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/mapa-general.html) | [Abrir](https://giankuway-ai.github.io/estadistica-no-parametrica/mapa-general.html) |
| 1 | Datos categóricos + PC1 | [⬇️ HTML](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/clase-01_datos-categoricos.html) | [Abrir](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html) |
| 2 | Una muestra + PC2 | [⬇️ HTML](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/clase-02_bondad-de-ajuste-y-aleatoriedad.html) | [Abrir](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html) |
| 3 | Pareadas y dos independientes + PC3 | [⬇️ HTML](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/clase-03_pareadas-y-dos-independientes.html) | [Abrir](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html) |
| 4 | Varias muestras + PC4 | [⬇️ HTML](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/clase-04_varias-muestras-independientes.html) | [Abrir](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html) |

## Código y datos

Cada carpeta tiene el script junto a sus datos. Antes de correrlo, pon esa carpeta como
directorio de trabajo (RStudio: Session > Set Working Directory > To Source File Location).

## clases/
| Carpeta | Pruebas |
|---|---|
| 01_datos-categoricos | Binomial, McNemar, chi-cuadrado y multinomial, Stuart-Maxwell, homogeneidad, Fisher, Mantel-Haenszel-Cochran |
| 02_bondad-de-ajuste-y-aleatoriedad | Kolmogorov-Smirnov, chi-cuadrado, Cramér-von Mises, Anderson-Darling, Shapiro, D'Agostino, Jarque-Bera, Lilliefors, rachas, Bartels |
| 03_pareadas-y-dos-independientes | Signos, Wilcoxon, Grambsch, McCulloch, KS, Wald-Wolfowitz, Mann-Whitney, Fligner-Policello |
| 04_varias-muestras-independientes | Anderson-Darling, mediana, Kruskal-Wallis, Van der Waerden, Jonckheere-Terpstra, Levene, Fligner-Killeen, Klotz, Conover |

## practicas-dirigidas/
| Carpeta | Pruebas |
|---|---|
| PD1 (incluye solucionario de PC1) | Binomial, Stuart-Maxwell, multinomial, chi-cuadrado, Mantel-Haenszel, Fisher, Spearman |
| PD2 | Anderson-Darling, D'Agostino, chi-cuadrado, rachas, simetría |
| PD3 | Wilcoxon, McCulloch, KS, Mann-Whitney, Conover, Siegel-Tukey |
| PD4 | Mediana, Kruskal-Wallis, Jonckheere-Terpstra, Klotz, Page, Quade, Cochran |

## practicas-calificadas/
| Carpeta | Pruebas (según el script) |
|---|---|
| PC1 | Spearman y Kendall, Stuart-Maxwell, multinomial, binomial, Mantel-Haenszel, Fisher |
| PC2 | Rachas, simetría, chi-cuadrado, Cramér-von Mises, Jarque-Bera |
| PC3 | Wilcoxon, Grambsch, Mann-Whitney, Ansari-Bradley, Conover |
| PC4 | Kruskal-Wallis, Conover, Jonckheere-Terpstra, Page, Cochran |

## html/
`claseN.R` y `claseN.tpl.html` se unen con `python3 html/construir.py N` (necesita R y node).
