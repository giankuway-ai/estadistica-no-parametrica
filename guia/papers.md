# No paramétrica en papers

De dónde salen las pruebas del curso y qué se investiga hoy. No es material del profesor.

<picture>
<source media="(max-width: 600px)" srcset="../assets/papers-celular.svg">
<img src="../assets/papers.svg" width="100%" alt="Línea de tiempo de papers de no paramétrica, de 1904 a 2026, en tres grupos: las pruebas del curso, sin fórmula con la computadora, y datos de hoy">
</picture>

**Cómo leerlo:** cada fila es un tema y avanza de izquierda a derecha; en el celular, de arriba abajo. **Preprint** (en punteado): no encontramos una versión revisada por pares. Cada paper se comprobó en Crossref o arXiv en diciembre de 2026. Varios de los clásicos están en revistas de pago: el enlace lleva a su ficha.

**Si solo lees tres:** [Fay y Proschan](https://doi.org/10.1214/09-SS051) (qué responde cada prueba), [Phipson y Smyth](https://doi.org/10.2202/1544-6115.1585) (permutar bien) y [Angelopoulos y Bates](https://arxiv.org/abs/2107.07511) (predecir con margen).

<!-- papers -->

## Las pruebas del curso

De dónde salen y qué se discute hoy.

### Comparar dos grupos

Parte de [Mann-Whitney](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#mw), [Wilcoxon](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#wil) y [Lepage](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#lepage).

| Año | Paper | Qué aportó |
|---|---|---|
| 1945 | Wilcoxon, [*Individual Comparisons by Ranking Methods*](https://doi.org/10.2307/3001968) | propone comparar con rangos: de aquí salen las dos pruebas de Wilcoxon |
| 1947 | Mann y Whitney, [*On a Test of Whether one of Two Random Variables is Stochastically Larger than the Other*](https://doi.org/10.1214/aoms/1177730491) | el estadístico $U$ |
| 1971 | Lepage, [*A combination of Wilcoxon's and Ansari-Bradley's statistics*](https://doi.org/10.1093/biomet/58.1.213) | suma las dos pruebas al cuadrado |
| 2000 | Brunner y Munzel, [*The Nonparametric Behrens-Fisher Problem*](https://doi.org/10.1002/(SICI)1521-4036(200001)42:1%3C17::AID-BIMJ17%3E3.0.CO;2-U) | una alternativa a Mann-Whitney cuando los grupos no tienen la misma forma |
| 2010 | Fay y Proschan, [*Wilcoxon-Mann-Whitney or t-test?*](https://doi.org/10.1214/09-SS051) | **el mejor para empezar:** qué hipótesis responde cada prueba y con qué supuestos |
| 2025 | Grendar, [*Wilcoxon-Mann-Whitney Test of No Group Discrimination*](https://arxiv.org/abs/2511.20308) (preprint) | sostiene que la hipótesis de los libros es demasiado amplia |
| 2026 | Urbano, [*Stop Using the Wilcoxon Test*](https://arxiv.org/abs/2604.25349) | **crítica:** su supuesto de simetría es más fuerte que el de la $t$ y casi nadie lo revisa; habla de comparar buscadores. En SIGIR 2026 |
| 2026 | Lou, [*Covariate Adjustment for Wilcoxon Two Sample Statistic and Test*](https://arxiv.org/abs/2602.16040) (preprint) | ajusta Mann-Whitney por otras variables, la idea de CUPED con rangos |

### Comparar tres o más

Parte de [Kruskal-Wallis](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#kw), [Friedman](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#fri) y [comparar modelos](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-fri).

| Año | Paper | Qué aportó |
|---|---|---|
| 1937 | Friedman, [*The Use of Ranks to Avoid the Assumption of Normality Implicit in the Analysis of Variance*](https://doi.org/10.1080/01621459.1937.10503522) | la prueba de Friedman |
| 1952 | Kruskal y Wallis, [*Use of Ranks in One-Criterion Variance Analysis*](https://doi.org/10.1080/01621459.1952.10483441) | extiende la comparación con rangos a $k$ grupos |
| 1995 | Benjamini, [*Controlling the False Discovery Rate*](http://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_hochberg1995.pdf) | qué hacer con muchas pruebas a la vez |
| 2006 | Demšar, [*Statistical Comparisons of Classifiers over Multiple Data Sets*](https://www.jmlr.org/papers/volume7/demsar06a/demsar06a.pdf) | recomienda Wilcoxon y Friedman para comparar modelos |
| 2015 | Benavoli, [*Should we really use post-hoc tests based on mean-ranks?*](https://arxiv.org/abs/1505.02288) | **advertencia:** con Nemenyi, el resultado entre dos métodos cambia según qué otros compares |

### Medir una relación

Parte de [Spearman y Kendall](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#corr) y [correlación parcial](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#parcial).

| Año | Paper | Qué aportó |
|---|---|---|
| 1904 | Spearman, [*The Proof and Measurement of Association between Two Things*](https://doi.org/10.2307/1412159) | el origen de la correlación por rangos |
| 1938 | Kendall, [*A New Measure of Rank Correlation*](https://doi.org/10.1093/biomet/30.1-2.81) | el coeficiente $\tau$ |
| 2007 | Székely, [*Measuring and testing dependence by correlation of distances*](https://doi.org/10.1214/009053607000000505) | la correlación de distancias vale 0 solo si hay independencia |
| 2020 | Chatterjee, [*A New Coefficient of Correlation*](https://doi.org/10.1080/01621459.2020.1758115) | usa rangos y va de 0 (independencia) a 1 ($Y$ es función de $X$) |
| 2021 | Shi, [*On the power of Chatterjee's rank correlation*](https://doi.org/10.1093/biomet/asab028) | **crítica:** como prueba de independencia tiene poca potencia |
| 2025 | Azadkia, [*Bias correction for Chatterjee's graph-based correlation coefficient*](https://arxiv.org/abs/2508.09040) (preprint) | corrige la versión para varias variables |

## Sin fórmula, con la computadora

Remuestrear y predecir.

### Permutar y remuestrear

Parte de [permutación](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-perm) y [bootstrap](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-boot).

| Año | Paper | Qué aportó |
|---|---|---|
| 1937 | Pitman, [*Significance Tests Which May be Applied to Samples from Any Populations*](https://doi.org/10.2307/2984124) | la idea de la prueba de permutación |
| 1979 | Efron, [*Bootstrap Methods: Another Look at the Jackknife*](https://doi.org/10.1214/aos/1176344552) | un intervalo para casi cualquier estadístico |
| 2010 | Phipson y Smyth, [*Permutation P-values Should Never Be Zero*](https://doi.org/10.2202/1544-6115.1585) | por qué se suma 1 arriba y 1 abajo, como en el problema E11 |
| 2013 | Chung y Romano, [*Exact and asymptotically robust permutation tests*](https://doi.org/10.1214/13-AOS1090) | permutar la diferencia sin estandarizar puede fallar; dicen cómo arreglarlo |
| 2025 | Domingo-Enrich, [*Cheap Permutation Testing*](https://arxiv.org/abs/2502.07672) (preprint) | agrupa los datos y permuta los grupos, sin perder el control del error |

### Predecir con margen

Parte de [intervalos conformales](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-conf).

| Año | Paper | Qué aportó |
|---|---|---|
| 2018 | Lei, [*Distribution-Free Predictive Inference for Regression*](https://arxiv.org/abs/1604.04173) | conformal para regresión, con garantía en muestras finitas |
| 2019 | Romano, [*Conformalized Quantile Regression*](https://arxiv.org/abs/1905.03222) | une conformal con regresión de cuantiles |
| 2021 | Angelopoulos, [*A Gentle Introduction to Conformal Prediction*](https://arxiv.org/abs/2107.07511) | **el mejor para empezar:** con código |
| 2023 | Barber, [*Conformal prediction beyond exchangeability*](https://arxiv.org/abs/2202.13415) | da más peso a los datos recientes |
| 2025 | Rubin-Toles, [*Conformal Language Model Reasoning with Coherent Factuality*](https://arxiv.org/abs/2505.17126) (preprint) | usa conformal para quitar pasos falsos de un razonamiento |

## Datos de hoy

Muchas variables, datos que siguen llegando e IA.

### Muchas variables a la vez

Parte de [vigilar los datos](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-drift).

| Año | Paper | Qué aportó |
|---|---|---|
| 1979 | Friedman y Rafsky, [*Multivariate Generalizations of the Wald-Wolfowitz and Smirnov Two-Sample Tests*](https://doi.org/10.1214/aos/1176344722) | extiende dos pruebas de la clase 3 |
| 2012 | Gretton, [*A Kernel Two-Sample Test*](https://www.jmlr.org/papers/volume13/gretton12a/gretton12a.pdf) | la prueba MMD |
| 2016 | Lopez-Paz, [*Revisiting Classifier Two-Sample Tests*](https://arxiv.org/abs/1610.06545) | usa el acierto de un clasificador como prueba |
| 2021 | Deb y Sen, [*Multivariate Rank-Based Distribution-Free Nonparametric Testing Using Measure Transportation*](https://doi.org/10.1080/01621459.2021.1923508) | define rangos cuando no hay un orden natural |
| 2023 | Schrab, [*MMD Aggregated Two-Sample Test*](https://arxiv.org/abs/2110.15073) | combina varias versiones de MMD y controla el error |

### Mirar antes de terminar

Parte de [errores típicos en A/B](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-peek).

| Año | Paper | Qué aportó |
|---|---|---|
| 1967 | Darling y Robbins, [*Confidence sequences for mean, variance, and median*](https://doi.org/10.1073/pnas.58.1.66) | el origen de las secuencias de confianza |
| 2022 | Johari, [*Always Valid Inference: Continuous Monitoring of A/B Tests*](https://arxiv.org/abs/1512.04922) | resuelve el error del ejemplo A5 |
| 2022 | Howard y Ramdas, [*Sequential estimation of quantiles with applications to A/B testing*](https://arxiv.org/abs/1906.09712) | seguir la mediana de cada versión sin inflar el error |
| 2024 | Shekhar y Ramdas, [*Nonparametric Two-Sample Testing by Betting*](https://arxiv.org/abs/2112.09162) | si la apuesta gana mucho, se rechaza; permite parar cuando quieras |
| 2025 | Hsu, [*Active Nonparametric Two-Sample Testing by Betting*](https://arxiv.org/abs/2512.22403) (preprint) | para decidir con menos datos cuando hay varias fuentes |

### No paramétrica e IA

Parte de [Mann-Whitney](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#mw), [Wilcoxon](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#wil) y [permutación](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-perm).

| Año | Paper | Qué aportó |
|---|---|---|
| 2023 | Angelopoulos, [*Prediction-Powered Inference*](https://arxiv.org/abs/2301.09633) | en *Science*: intervalos válidos para medias y cuantiles con pocos datos reales y muchas predicciones, sin suponer que el modelo acierta |
| 2024 | Zhang, [*Detecting Machine-Generated Texts by Multi-Population Aware Optimization for Maximum Mean Discrepancy*](https://arxiv.org/abs/2402.16041) | compara textos con MMD, la prueba de Gretton. En ICLR 2024 |
| 2024 | Wang, [*JobFair: A Framework for Benchmarking Gender Hiring Bias in Large Language Models*](https://arxiv.org/abs/2406.15484) | usa rangos y una prueba de permutación para medir sesgo de género. En EMNLP 2024 (Findings) |
| 2025 | Gao, [*Model Equality Testing: Which Model Is This API Serving?*](https://arxiv.org/abs/2410.20247) | prueba de dos muestras con MMD: 11 de 31 servicios de Llama respondían distinto al modelo original. En ICLR 2025 |
| 2025 | Zhu, [*Auditing Black-Box LLM APIs with a Rank-Based Uniformity Test*](https://arxiv.org/abs/2506.06975) (preprint) | una prueba de uniformidad con rangos |
| 2026 | Noh, [*Multi-LLM Adaptive Conformal Inference for Reliable LLM Responses*](https://arxiv.org/abs/2602.01285) | filtro conformal que combina varios modelos y conserva más afirmaciones ciertas. En ICLR 2026 |
| 2026 | Arawjo, [*How to Run Statistics over LLM Judges and Trust the Results*](https://arxiv.org/abs/2609.35815) (preprint) | **el mejor para empezar:** usar directo las notas de una IA da falsos positivos; corrige Wilcoxon y Mann-Whitney con unas pocas notas humanas |
| 2026 | Zhang, [*One Character at a Time*](https://arxiv.org/abs/2612.11470) (preprint) | permutación sobre datos categóricos |

<!-- /papers -->

[Inicio](../README.md) · [Todos los temas](temas.md) · [Más allá del curso](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html) · [Cómo leer](como-leer.md)
