# Todos los temas

Qué enseña el curso, qué hay extra y por dónde empezar cada tema.

[Cuánto hay](#cuánto-hay-para-estudiar) · [El mapa](#el-mapa) · [La lista](#la-lista) · [En el sílabo, pero no en los scripts](#en-el-sílabo-pero-no-en-los-scripts) · [Símbolos](como-leer.md)

## Cuánto hay para estudiar

<!-- inventario -->
<a href="#la-lista">
<picture>
<source media="(max-width: 600px)" srcset="../assets/inventario-celular.svg">
<img src="../assets/inventario.svg" width="100%" alt="67 temas en 6 bloques: 38 del profesor, 21 extra para leer aquí y 8 extra con enlace a su fuente. Datos categóricos: 9, 3 y 0; Una muestra: 9, 5 y 0; Pareadas y dos independientes: 8, 3 y 0; Varias muestras: 12, 2 y 0; Evaluar modelos: 0, 5 y 3; Pruebas A/B: 0, 3 y 5">
</picture>
</a>

- **Del profesor (38):** lo que enseña el curso. Es lo primero.
- **Extra, para leer aquí (21):** con explicación o casos resueltos.
- **Extra, con enlace a su fuente (8):** aquí está la pregunta que responde y dónde estudiarla.

<details>
<summary><b>Qué material extra hay en cada bloque</b></summary>

| Bloque | Material extra para leer aquí |
|---|---|
| 1. Datos categóricos | [5 problemas de libros](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#c1) · [Spearman exacto](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#spear) · [gamma y tau](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#coef) · [correlación parcial](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#parcial) |
| 2. Una muestra | [8 problemas de libros](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#c2) · [rachas exactas](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#rachas) · [Wilcoxon exacta](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#texacta) · [potencia](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#potencia) · [Hodges-Lehmann](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#walsh) · [Pitman](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#pitman) |
| 3. Pareadas y dos independientes | [6 problemas de libros](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#c3) · [U exacta](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#uexacta) · [Hodges-Lehmann](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#hl2) · [Lepage](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#lepage) |
| 4. Varias muestras | [5 problemas de libros](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-4.html#c4) · [Dunn](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-4.html#dunn) · [Nemenyi](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-4.html#nemenyi) |
| 5. Evaluar modelos | [7 ejemplos en R (M1 a M7)](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#modelos) |
| 6. Pruebas A/B | [5 ejemplos en R (A1 a A5)](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#ab) |

</details>
<!-- /inventario -->

## El mapa

<p align="center">
<a href="#la-lista">
<picture>
<source media="(max-width: 600px)" srcset="../assets/mapa-temas-celular.svg">
<img src="../assets/mapa-temas.svg" width="100%" alt="Los temas del curso en cuatro clases, con los extra que salen de cada una, y dos bloques nuevos: evaluar modelos y pruebas A/B">
</picture>
</a>
</p>

## La lista

📗 ya se puede leer aquí. Sin símbolo: por ahora, solo su fuente.

<!-- temas -->

<details>
<summary><b>1. Datos categóricos</b>: 3 temas, 3 con 📗</summary>

**Lo enseña el profesor:** **1a** [Prueba binomial](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#binomial) · **1b** [χ² de bondad de ajuste y multinomial](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#gof) · **1c** [McNemar](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#mcnemar) · **1d** [Stuart-Maxwell](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#sm) · **1e** [χ² de homogeneidad e independencia](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#homog) · **1f** [Fisher](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#fisher) · **1g** [Mantel-Haenszel](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#mh) · **1h** [Medidas de asociación](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#asoc) · **1i** [Spearman y Kendall](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html#corr).

**Contar los casos posibles.** Sale de 1i (Spearman y Kendall). Al terminar puedes sacar el p-valor sin aproximar.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1.1 | 📗 **Spearman exacto** | ¿Es real la relación, si tengo pocos datos? | [Corzo, p. 80–81](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#spear)** |

**En el sílabo, sin script.** Sale de 1h (Medidas de asociación) y 1i (Spearman y Kendall).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1.2 | 📗 **Gamma, tau-b, tau-c y Tschuprow** | ¿Qué tan fuerte es la relación entre dos categorías? | [ayuda de DescTools](https://search.r-project.org/CRAN/refmans/DescTools/html/GoodmanKruskalGamma.html) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#coef)** |
| 1.3 | 📗 **Correlación parcial** | ¿Qué queda de la relación si descuento otra variable? | [Kim (2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681537/) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#parcial)** |

</details>

<details>
<summary><b>2. Una muestra</b>: 5 temas, 5 con 📗</summary>

**Lo enseña el profesor:** **2a** [Aleatoriedad: rachas y Bartels](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#azar) · **2b** [Kolmogorov-Smirnov y Lilliefors](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#ks) · **2c** [Anderson-Darling y Cramér-von Mises](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#colas) · **2d** [χ² para un modelo](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#chi) · **2e** [Pruebas de normalidad](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#norm) · **2f** [Simetría](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#sim) · **2g** [Signos](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#signos) · **2h** [Wilcoxon](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#wil) · **2i** [Datos atípicos](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-02_bondad-de-ajuste-y-aleatoriedad.html#atip).

**Distribuciones exactas.** Sale de 2a (Aleatoriedad: rachas y Bartels) y 2h (Wilcoxon). Al terminar puedes decidir cuándo no usar la normal.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 2.1 | 📗 **Distribución exacta de las rachas** | ¿Cuánto se equivoca la aproximación normal? | [Corzo, p. 28](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#rachas)** |
| 2.2 | 📗 **Distribución exacta de Wilcoxon** | ¿De dónde sale el p-valor exacto? | [Corzo, p. 37–38](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#texacta)** |

**Cuántos datos y cuánto.** Sale de 2g (Signos) y 2h (Wilcoxon). Al terminar puedes planear la muestra y dar un intervalo.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 2.3 | 📗 **Potencia de la prueba de signos** | ¿Cuántos datos necesito para detectar un cambio? | [Corzo, p. 34–35](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#potencia)** |
| 2.4 | 📗 **Hodges-Lehmann con una muestra** | ¿Cuál es el valor más creíble de la mediana? | [Corzo, p. 44–51](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#walsh)** |

**En el sílabo, sin script.** Sale de 2g (Signos) y 2h (Wilcoxon).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 2.5 | 📗 **Eficiencia de Pitman** | ¿Cuántos datos me cuesta usar rangos? | [DasGupta, cap. 24, p. 4–11](https://www.stat.purdue.edu/~dasgupta/np.pdf) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#pitman)** |

</details>

<details>
<summary><b>3. Pareadas y dos independientes</b>: 3 temas, 3 con 📗</summary>

**Lo enseña el profesor:** **3a** [Signos para pares](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#signos) · **3b** [Wilcoxon para pares](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#wil) · **3c** [Dispersión en pares](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#disp2) · **3d** [KS y rachas de dos muestras](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#forma) · **3e** [Mann-Whitney](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#mw) · **3f** [Fligner-Policello](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#fp) · **3g** [Dispersión con dos muestras](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#disp) · **3h** [Moses](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#moses).

**Exacta y tamaño del cambio.** Sale de 3e (Mann-Whitney). Al terminar puedes decir cuánto difieren, no solo si difieren.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 3.1 | 📗 **Distribución exacta de U** | ¿Es real la diferencia, con grupos muy chicos? | [Corzo, p. 60](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#uexacta)** |
| 3.2 | 📗 **Hodges-Lehmann con dos muestras** | ¿Cuánto se separan los dos grupos? | [Corzo, p. 62–63](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#hl2)** |

**En el sílabo, sin script.** Sale de 3e (Mann-Whitney) y 3g (Dispersión con dos muestras).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 3.3 | 📗 **Lepage** | ¿Cambió la posición, la dispersión o ambas? | [Hussain y Tsagris (2025), p. 9](https://arxiv.org/abs/2509.19126v3) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#lepage)** |

</details>

<details>
<summary><b>4. Varias muestras</b>: 2 temas, 2 con 📗</summary>

**Lo enseña el profesor:** **4a** [Anderson-Darling para k muestras](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#ad) · **4b** [Prueba de la mediana](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#med) · **4c** [Kruskal-Wallis](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#kw) · **4d** [Van der Waerden](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#vdw) · **4e** [Jonckheere-Terpstra](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#jt) · **4f** [Dispersión con k grupos](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#disp) · **4g** [Q de Cochran](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#coch) · **4h** [Friedman](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#fri) · **4i** [Quade](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#quade) · **4j** [Page](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#page) · **4k** [Durbin](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#durbin) · **4l** [Skillings-Mack](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-04_varias-muestras-independientes.html#sm).

**¿Cuáles difieren?.** Sale de 4c (Kruskal-Wallis) y 4h (Friedman). Al terminar puedes comparar por pares sin inflar el error.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 4.1 | 📗 **Dunn, con Bonferroni y Holm** | Kruskal-Wallis rechazó: ¿qué grupos difieren? | [Corzo, p. 72–73](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-4.html#dunn)** · [Rincón, cap. 8](https://bookdown.org/cjrinconr/no_parametrica/no_parametrica.html#kruskall-wallis) |
| 4.2 | 📗 **Nemenyi** | Friedman rechazó: ¿qué tratamientos difieren? | [Corzo, p. 76](https://repositorio.unal.edu.co/handle/unal/53385) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-4.html#nemenyi)** · [Rincón, cap. 9](https://bookdown.org/cjrinconr/no_parametrica/no_parametrica.html#prueba-de-friedman) |

</details>

<details>
<summary><b>5. Evaluar modelos</b>: 8 temas, 5 con 📗</summary>

**Evaluar y comparar.** Sale de 1c (McNemar), 1i (Spearman y Kendall), 3b (Wilcoxon para pares), 3e (Mann-Whitney) y 4h (Friedman). Al terminar puedes decir si un modelo es mejor que otro.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.1 | 📗 **AUC y KS de un modelo** | ¿El modelo ordena bien los casos? | [Mann-Whitney, clase 3](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#mw) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-auc)** |
| 5.2 | 📗 **Comparar modelos** | ¿Cuál acierta más: dos o varios? | [Demšar (2006), p. 7–14](https://www.jmlr.org/papers/volume7/demsar06a/demsar06a.pdf) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-mcn)** |
| 5.3 | 📗 **Qué variables pesan** | ¿Cuánto empeora si desordeno una variable? | [Spearman exacto, material extra 1](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#spear) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-perm)** |

**¿Cambiaron los datos?.** Sale de 3d (KS y rachas de dos muestras).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.4 | 📗 **Vigilar los datos** | ¿Los datos de hoy son como los de entrenamiento? | [KS de dos muestras, clase 3](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#forma) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-drift)** |
| 5.5 | **Muchas variables a la vez (MMD)** | ¿Cambió todo el conjunto, no cada columna? | [Gretton (2012), p. 723–725](https://www.jmlr.org/papers/volume13/gretton12a/gretton12a.pdf) | - |

**Predecir sin fórmula.** Sale de 1i (Spearman y Kendall) y 2h (Wilcoxon).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.6 | 📗 **Intervalos conformales** | ¿Qué margen le pongo a una predicción, sin suponer normalidad? | [Angelopoulos y Bates (2021), p. 4–5](https://arxiv.org/abs/2107.07511) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#m-conf)** |
| 5.7 | **Curvas sin fórmula (regresión no paramétrica)** | La relación no es recta: ¿qué forma tiene? | [guía del paquete np](https://cran.r-project.org/web/packages/np/vignettes/np_getting_started.html) | - |

**Tiempo hasta que pasa algo.** Sale de 1g (Mantel-Haenszel).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.8 | **Supervivencia (Kaplan-Meier, log-rank)** | ¿Cuánto tarda en ocurrir, si a algunos aún no les ocurre? | [Therneau, cap. 2, p. 10](https://cran.r-project.org/web/packages/survival/vignettes/survival.pdf) | - |

</details>

<details>
<summary><b>6. Pruebas A/B</b>: 8 temas, 3 con 📗</summary>

**Comparar dos versiones.** Sale de 1g (Mantel-Haenszel), 3e (Mann-Whitney) y 4b (Prueba de la mediana).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 6.1 | 📗 **Mann-Whitney en A/B** | No compara promedios: ¿cuándo usarla? | [Mann-Whitney, clase 3](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-03_pareadas-y-dos-independientes.html#mw) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-mw)** |
| 6.2 | 📗 **Permutar y remuestrear** | ¿Cómo comparo cualquier métrica y le doy un intervalo? | [U exacta, material extra 3](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#uexacta) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-perm)** |
| 6.3 | **Efecto en cuantiles** | ¿Mejoró el usuario típico o solo los de arriba? | [Deng (2018), p. 5–7](https://arxiv.org/abs/1803.06336) | - |
| 6.4 | **A/B por estratos (van Elteren)** | ¿Cómo comparo dentro de cada segmento y combino? | [guía de coin, p. 6–9](https://cran.r-project.org/web/packages/coin/vignettes/coin.pdf) | - |

**Que el experimento no falle.** Sale de 1e (χ² de homogeneidad e independencia) y 4c (Kruskal-Wallis).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 6.5 | 📗 **Errores típicos en A/B** | ¿Qué pasa si miro antes de tiempo o cuento sesiones? | [Deng (2018), p. 3–5](https://arxiv.org/abs/1803.06336) | **[leer aquí](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-razon)** · [Johari (2015), p. 1–4](https://arxiv.org/abs/1512.04922) |
| 6.6 | **Pruebas secuenciales** | ¿Cómo miro cuando quiera sin inflar el error? | [Johari (2015), p. 1](https://arxiv.org/abs/1512.04922) | - |
| 6.7 | **Muchas pruebas a la vez (Benjamini-Hochberg)** | ¿Cómo controlo los falsos descubrimientos? | [Benjamini y Hochberg (1995), p. 293](http://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_hochberg1995.pdf) | - |

**Más precisión, mismos datos.** Sale de 1i (Spearman y Kendall).

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 6.8 | **CUPED** | ¿Cómo uso los datos de antes del experimento? | [Deng (2013), p. 3–5](https://exp-platform.com/Documents/2013-02-CUPED-ImprovingSensitivityOfControlledExperiments.pdf) | - |

</details>

<!-- /temas -->

## En el sílabo, pero no en los scripts

Estos temas figuran en el sílabo y no aparecen en los scripts del profesor, así que arriba cuentan como extra. Pueden entrar en una evaluación.

| Tema | Clase | Aquí |
|---|---|---|
| Gamma de Goodman y Kruskal, tau-b y tau-c de Kendall, Tschuprow | 1 | [teoría y problema E9](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#coef) |
| Correlación parcial de Spearman y Kendall | 1 | [teoría y problema E10](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html#parcial) |
| Eficiencia de Pitman | conceptos iniciales | [teoría y simulación, en la clase 2](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-2.html#pitman) |
| Prueba de Lepage | 3 | [teoría y problema E11](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#lepage) |
| Prueba de permutación | 3 y 4 | [ejemplo A2](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#a-perm) y, con Lepage, [E11](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-3.html#e11) |

[Inicio](../README.md) · [Cómo leer](como-leer.md) · [Cómo se construyó](como-se-construyo.md)
