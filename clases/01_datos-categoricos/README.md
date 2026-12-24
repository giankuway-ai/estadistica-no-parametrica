# 1. Datos categóricos

Binomial, McNemar, chi-cuadrado y multinomial, Stuart-Maxwell, homogeneidad, Fisher, Mantel-Haenszel-Cochran.

<p align="center"><a href="https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html"><img src="../../assets/clase-1.svg" width="640" alt="Un dado: cada cara se compara con lo esperado y las distancias suman el χ²"></a></p>

<p align="center"><sub>Ejemplo a mano de bondad de ajuste: un dado lanzado 60 veces. La cara 6 aporta 10 de los 13.4 puntos del χ².</sub></p>

## Para estudiar

**[⬇️ Descargar la clase](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/clase-01_datos-categoricos.html)** (HTML, funciona sin internet) · **[Abrir en el navegador](https://giankuway-ai.github.io/estadistica-no-parametrica/clase-01_datos-categoricos.html)**

Trae la teoría, ejemplos a mano, problemas resueltos y la PC1 paso a paso.

## Del profesor

| Material | Archivo |
|---|---|
| Script de la clase | [01_datos-categoricos.R](01_datos-categoricos.R) |
| Datos de la clase | [Caso 1.xlsx](Caso%201.xlsx) |
| Práctica dirigida 1 | [script](../../practicas-dirigidas/PD1/PD1.R) · [datos](../../practicas-dirigidas/PD1/PD1.xlsx) · [datos de la PC1](../../practicas-dirigidas/PD1/PC1.xlsx) |
| Práctica calificada 1 | [enunciado](../../practicas-calificadas/PC1/PC1-enunciado.pdf) · [script](../../practicas-calificadas/PC1/PC1.R) · [datos](../../practicas-calificadas/PC1/PC1.xlsx) |

## Material extra

[abrir](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra-clase-1.html) · [descargar](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/download/material/material-extra-clase-1.html): los libros junto a esta clase, con páginas y problemas resueltos.

## Para ahondar

Pruebas ligadas a esta clase que aquí todavía no se explican. Cada una lleva a una fuente gratuita, casi todas en inglés.

<!-- ahondar -->

| Prueba | Qué responde | Dónde estudiarla |
|---|---|---|
| **Kappa de Cohen** | ¿Cuánto coinciden dos personas al clasificar, más allá del azar? | [ayuda de DescTools](https://search.r-project.org/CRAN/refmans/DescTools/html/CohenKappa.html) |
| **Tendencia de Cochran-Armitage** | ¿La proporción sube o baja con categorías ordenadas? | [ayuda de DescTools](https://search.r-project.org/CRAN/refmans/DescTools/html/CochranArmitageTest.html) · [tablas ordinales, Mangiafico](https://rcompanion.org/handbook/H_09.html) |
| **Barnard y Boschloo** | Tabla 2×2 con pocos datos: ¿hay otra opción además de Fisher? | [ayuda de DescTools](https://search.r-project.org/CRAN/refmans/DescTools/html/BarnardTest.html) · [ayuda de Exact](https://search.r-project.org/CRAN/refmans/Exact/html/exact.test.html) |
| **Prueba G** | ¿Y si comparo lo observado y lo esperado con razones y no con restas? | [McDonald, bondad de ajuste](http://www.biostathandbook.com/gtestgof.html) · [McDonald, independencia](https://www.biostathandbook.com/gtestind.html) |

<!-- /ahondar -->

Qué temas del curso y cuáles extra tiene esta clase: [todos los temas](../../guia/temas.md#la-lista).

[Inicio](../../README.md) · [2. Una muestra →](../02_bondad-de-ajuste-y-aleatoriedad/README.md)
