"""Línea de tiempo de papers: genera assets/papers.svg, su versión de celular y las tablas de guia/papers.md. Uso: python3 scripts/papers.py

Cada paper se comprobó en Crossref o arXiv. Ficha: (año, quién, dos líneas del gráfico, título, enlace, qué aportó, ¿preprint?).
La forma es la del repositorio de Bayesiana.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TXT, GRIS, FONDO, CAJA = '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
EPOCAS = [('Hasta 1960', 1960), ('1961 a 2010', 2010), ('2011 a 2020', 2020), ('2021 a 2024', 2024), ('2025 y 2026', 2026)]
D, X = 'https://doi.org/', 'https://arxiv.org/abs/'
W = 'https://giankuway-ai.github.io/estadistica-no-parametrica/'
C1, C2, C3, C4 = (W + f + '.html#' for f in ('clase-01_datos-categoricos', 'clase-02_bondad-de-ajuste-y-aleatoriedad', 'clase-03_pareadas-y-dos-independientes', 'clase-04_varias-muestras-independientes'))
M = W + 'mas-alla.html#'
GRUPOS = [
    ('Las pruebas del curso', 'de dónde salen y qué se discute hoy', [
        ('Comparar dos grupos', '#4ade80', 'signos, Wilcoxon y Mann-Whitney', f'[Mann-Whitney]({C3}mw), [Wilcoxon]({C2}wil) y [Lepage]({W}material-extra-clase-3.html#lepage)', [
            (1945, 'Wilcoxon', 'Cambiar los datos', 'por sus rangos', 'Individual Comparisons by Ranking Methods', D + '10.2307/3001968', 'propone comparar con rangos: de aquí salen las dos pruebas de Wilcoxon'),
            (1947, 'Mann y Whitney', '¿Un grupo tiende a', 'ser mayor que otro?', 'On a Test of Whether one of Two Random Variables is Stochastically Larger than the Other', D + '10.1214/aoms/1177730491', 'el estadístico $U$'),
            (1971, 'Lepage', 'Posición y dispersión', 'en una sola prueba', "A combination of Wilcoxon's and Ansari-Bradley's statistics", D + '10.1093/biomet/58.1.213', 'suma las dos pruebas al cuadrado'),
            (2000, 'Brunner y Munzel', 'Comparar con varianzas', 'distintas', 'The Nonparametric Behrens-Fisher Problem', D + '10.1002/(SICI)1521-4036(200001)42:1%3C17::AID-BIMJ17%3E3.0.CO;2-U', 'una alternativa a Mann-Whitney cuando los grupos no tienen la misma forma'),
            (2010, 'Fay y Proschan', '¿Mann-Whitney o t?', 'Qué supone cada una', 'Wilcoxon-Mann-Whitney or t-test?', D + '10.1214/09-SS051', '**el mejor para empezar:** qué hipótesis responde cada prueba y con qué supuestos'),
            (2025, 'Grendar', 'Su H₀ real es AUC = 0.5,', 'no «todo igual»', 'Wilcoxon-Mann-Whitney Test of No Group Discrimination', X + '2511.20308', 'sostiene que la hipótesis de los libros es demasiado amplia', 1),
            (2026, 'Urbano', 'No uses Wilcoxon solo', 'por falta de normalidad', 'Stop Using the Wilcoxon Test', X + '2604.25349', '**crítica:** su supuesto de simetría es más fuerte que el de la $t$ y casi nadie lo revisa; habla de comparar buscadores. En SIGIR 2026'),
            (2026, 'Lou', 'Ganar precisión con', 'datos previos', 'Covariate Adjustment for Wilcoxon Two Sample Statistic and Test', X + '2602.16040', 'ajusta Mann-Whitney por otras variables, la idea de CUPED con rangos', 1)]),
        ('Comparar tres o más', '#c084fc', 'Friedman, Kruskal-Wallis y qué grupos difieren', f'[Kruskal-Wallis]({C4}kw), [Friedman]({C4}fri) y [comparar modelos]({M}m-fri)', [
            (1937, 'Friedman', 'Rangos dentro de', 'cada bloque', 'The Use of Ranks to Avoid the Assumption of Normality Implicit in the Analysis of Variance', D + '10.1080/01621459.1937.10503522', 'la prueba de Friedman'),
            (1952, 'Kruskal y Wallis', 'Rangos con tres o', 'más grupos', 'Use of Ranks in One-Criterion Variance Analysis', D + '10.1080/01621459.1952.10483441', 'extiende la comparación con rangos a $k$ grupos'),
            (1995, 'Benjamini', 'Controlar los falsos', 'descubrimientos', 'Controlling the False Discovery Rate', 'http://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_hochberg1995.pdf', 'qué hacer con muchas pruebas a la vez'),
            (2006, 'Demšar', 'Comparar algoritmos', 'con Friedman', 'Statistical Comparisons of Classifiers over Multiple Data Sets', 'https://www.jmlr.org/papers/volume7/demsar06a/demsar06a.pdf', 'recomienda Wilcoxon y Friedman para comparar modelos'),
            (2015, 'Benavoli', 'Cuidado: A contra B', 'depende de los demás', 'Should we really use post-hoc tests based on mean-ranks?', X + '1505.02288', '**advertencia:** con Nemenyi, el resultado entre dos métodos cambia según qué otros compares')]),
        ('Medir una relación', '#22d3ee', 'de Spearman a los coeficientes nuevos', f'[Spearman y Kendall]({C1}corr) y [correlación parcial]({W}material-extra-clase-1.html#parcial)', [
            (1904, 'Spearman', 'Correlación entre', 'rangos', 'The Proof and Measurement of Association between Two Things', D + '10.2307/1412159', 'el origen de la correlación por rangos'),
            (1938, 'Kendall', 'Contar pares que van', 'en el mismo sentido', 'A New Measure of Rank Correlation', D + '10.1093/biomet/30.1-2.81', 'el coeficiente $\\tau$'),
            (2007, 'Székely', 'Detecta relaciones', 'que no son rectas', 'Measuring and testing dependence by correlation of distances', D + '10.1214/009053607000000505', 'la correlación de distancias vale 0 solo si hay independencia'),
            (2020, 'Chatterjee', '¿Y es función de X?', 'Un coeficiente simple', 'A New Coefficient of Correlation', D + '10.1080/01621459.2020.1758115', 'usa rangos y va de 0 (independencia) a 1 ($Y$ es función de $X$)'),
            (2021, 'Shi', 'Crítica: detecta poco', 'si la relación es débil', "On the power of Chatterjee's rank correlation", D + '10.1093/biomet/asab028', '**crítica:** como prueba de independencia tiene poca potencia'),
            (2025, 'Azadkia', 'Corregir el sesgo con', 'varias variables', "Bias correction for Chatterjee's graph-based correlation coefficient", X + '2508.09040', 'corrige la versión para varias variables', 1)])]),
    ('Sin fórmula, con la computadora', 'remuestrear y predecir', [
        ('Permutar y remuestrear', '#facc15', 'repartir al azar en vez de usar una tabla', f'[permutación]({M}a-perm) y [bootstrap]({M}a-boot)', [
            (1937, 'Pitman', 'Pruebas válidas para', 'cualquier población', 'Significance Tests Which May be Applied to Samples from Any Populations', D + '10.2307/2984124', 'la idea de la prueba de permutación'),
            (1979, 'Efron', 'Bootstrap: tomar', 'muestras de la muestra', 'Bootstrap Methods: Another Look at the Jackknife', D + '10.1214/aos/1176344552', 'un intervalo para casi cualquier estadístico'),
            (2010, 'Phipson y Smyth', 'El p-valor por azar', 'nunca es cero', 'Permutation P-values Should Never Be Zero', D + '10.2202/1544-6115.1585', 'por qué se suma 1 arriba y 1 abajo, como en el problema E11'),
            (2013, 'Chung y Romano', 'Que funcione también', 'con varianzas distintas', 'Exact and asymptotically robust permutation tests', D + '10.1214/13-AOS1090', 'permutar la diferencia sin estandarizar puede fallar; dicen cómo arreglarlo'),
            (2025, 'Domingo-Enrich', 'Permutar por grupos:', 'casi igual, más rápido', 'Cheap Permutation Testing', X + '2502.07672', 'agrupa los datos y permuta los grupos, sin perder el control del error', 1)]),
        ('Predecir con margen', '#fb923c', 'intervalos conformales, sin suponer normalidad', f'[intervalos conformales]({M}m-conf)', [
            (2018, 'Lei', 'Bandas válidas para', 'cualquier regresión', 'Distribution-Free Predictive Inference for Regression', X + '1604.04173', 'conformal para regresión, con garantía en muestras finitas'),
            (2019, 'Romano', 'Margen que cambia', 'según el caso', 'Conformalized Quantile Regression', X + '1905.03222', 'une conformal con regresión de cuantiles'),
            (2021, 'Angelopoulos', 'La introducción', 'paso a paso', 'A Gentle Introduction to Conformal Prediction', X + '2107.07511', '**el mejor para empezar:** con código'),
            (2023, 'Barber', '¿Y si los datos', 'cambian con el tiempo?', 'Conformal prediction beyond exchangeability', X + '2202.13415', 'da más peso a los datos recientes'),
            (2025, 'Rubin-Toles', 'Filtrar errores de un', 'modelo de lenguaje', 'Conformal Language Model Reasoning with Coherent Factuality', X + '2505.17126', 'usa conformal para quitar pasos falsos de un razonamiento', 1)])]),
    ('Datos de hoy', 'muchas variables, datos que siguen llegando e IA', [
        ('Muchas variables a la vez', '#f472b6', '¿dos conjuntos vienen de la misma población?', f'[vigilar los datos]({M}m-drift)', [
            (1979, 'Friedman y Rafsky', 'Rachas y KS con', 'varias variables', 'Multivariate Generalizations of the Wald-Wolfowitz and Smirnov Two-Sample Tests', D + '10.1214/aos/1176344722', 'extiende dos pruebas de la clase 3'),
            (2012, 'Gretton', 'MMD: comparar todo', 'el conjunto', 'A Kernel Two-Sample Test', 'https://www.jmlr.org/papers/volume13/gretton12a/gretton12a.pdf', 'la prueba MMD'),
            (2016, 'Lopez-Paz', 'Si un modelo los', 'distingue, son distintos', 'Revisiting Classifier Two-Sample Tests', X + '1610.06545', 'usa el acierto de un clasificador como prueba'),
            (2021, 'Deb y Sen', 'Rangos con varias', 'variables', 'Multivariate Rank-Based Distribution-Free Nonparametric Testing Using Measure Transportation', D + '10.1080/01621459.2021.1923508', 'define rangos cuando no hay un orden natural'),
            (2023, 'Schrab', 'MMD sin tener que', 'elegir el ajuste', 'MMD Aggregated Two-Sample Test', X + '2110.15073', 'combina varias versiones de MMD y controla el error')]),
        ('Mirar antes de terminar', '#f87171', 'pruebas A/B que se revisan cada día', f'[errores típicos en A/B]({M}a-peek)', [
            (1967, 'Darling y Robbins', 'Intervalos válidos en', 'todo momento', 'Confidence sequences for mean, variance, and median', D + '10.1073/pnas.58.1.66', 'el origen de las secuencias de confianza'),
            (2022, 'Johari', 'p-valores que se pueden', 'mirar cada día', 'Always Valid Inference: Continuous Monitoring of A/B Tests', X + '1512.04922', 'resuelve el error del ejemplo A5'),
            (2022, 'Howard y Ramdas', 'Lo mismo para medianas', 'y cuantiles', 'Sequential estimation of quantiles with applications to A/B testing', X + '1906.09712', 'seguir la mediana de cada versión sin inflar el error'),
            (2024, 'Shekhar y Ramdas', 'Probar es apostar', 'contra H₀', 'Nonparametric Two-Sample Testing by Betting', X + '2112.09162', 'si la apuesta gana mucho, se rechaza; permite parar cuando quieras'),
            (2025, 'Hsu', 'Elegir de qué fuente', 'pedir más datos', 'Active Nonparametric Two-Sample Testing by Betting', X + '2512.22403', 'para decidir con menos datos cuando hay varias fuentes', 1)]),
        ('No paramétrica e IA', '#818cf8', 'poner a prueba lo que responde un modelo de lenguaje', f'[Mann-Whitney]({C3}mw), [Wilcoxon]({C2}wil) y [permutación]({M}a-perm)', [
            (2023, 'Angelopoulos', 'Usar predicciones de', 'IA sin sesgarse', 'Prediction-Powered Inference', X + '2301.09633', 'en *Science*: intervalos válidos para medias y cuantiles con pocos datos reales y muchas predicciones, sin suponer que el modelo acierta'),
            (2024, 'Zhang', '¿Este texto lo', 'escribió una IA?', 'Detecting Machine-Generated Texts by Multi-Population Aware Optimization for Maximum Mean Discrepancy', X + '2402.16041', 'compara textos con MMD, la prueba de Gretton. En ICLR 2024'),
            (2024, 'Wang', '¿La IA discrimina', 'al calificar CV?', 'JobFair: A Framework for Benchmarking Gender Hiring Bias in Large Language Models', X + '2406.15484', 'usa rangos y una prueba de permutación para medir sesgo de género. En EMNLP 2024 (Findings)'),
            (2025, 'Gao', '¿La API sirve el', 'modelo que dice?', 'Model Equality Testing: Which Model Is This API Serving?', X + '2410.20247', 'prueba de dos muestras con MMD: 11 de 31 servicios de Llama respondían distinto al modelo original. En ICLR 2025'),
            (2025, 'Zhu', 'Lo mismo, con rangos', 'y pocas consultas', 'Auditing Black-Box LLM APIs with a Rank-Based Uniformity Test', X + '2506.06975', 'una prueba de uniformidad con rangos', 1),
            (2026, 'Noh', 'Quitar afirmaciones', 'dudosas, con garantía', 'Multi-LLM Adaptive Conformal Inference for Reliable LLM Responses', X + '2602.01285', 'filtro conformal que combina varios modelos y conserva más afirmaciones ciertas. En ICLR 2026'),
            (2026, 'Arawjo', 'Wilcoxon cuando la', 'IA pone las notas', 'How to Run Statistics over LLM Judges and Trust the Results', X + '2609.35815', '**el mejor para empezar:** usar directo las notas de una IA da falsos positivos; corrige Wilcoxon y Mann-Whitney con unas pocas notas humanas', 1),
            (2026, 'Zhang', 'Auditar una API con', 'una letra por respuesta', 'One Character at a Time', X + '2612.11470', 'permutación sobre datos categóricos', 1)])])]
TODOS = [p for _, _, ls in GRUPOS for *_, ps in ls for p in ps]
TITULO, NOTA = 'No paramétrica en papers, de 1904 a 2026', 'En punteado, preprints: todavía sin revisión por pares conocida.'
ALT = f'Línea de tiempo de {len(TODOS)} papers de 1904 a 2026 en tres grupos: las pruebas del curso, sin fórmula con la computadora, y datos de hoy'
pre = lambda p: len(p) > 7


def t(x, y, s, c=TXT, f=13.5, b=False, a='start'):
    return f'<text x="{x:g}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=" + chr(34) + "700" + chr(34) if b else ""}>{s}</text>'


def borde(col, p): return f'fill="{FONDO}" stroke="{col}" stroke-width="1.5"' + (' stroke-dasharray="6 5"' if pre(p) else '')


def guarda(archivo, w, h, s):
    (RAIZ / 'assets' / archivo).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n<title>{ALT}</title>\n'
                                           f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(s) + '\n</svg>\n', encoding='utf-8')


def escritorio():
    w, x0, cw, g, y = 1120, 28, 206, 8.5, 104
    s = [t(x0, 42, TITULO, TXT, 26, True), t(x0, 70, f'Tres grupos. {NOTA}', GRIS, 15)]
    for nom, que, lineas in GRUPOS:
        s += [t(x0 - 12, y + 14, nom, TXT, 20, True), t(w - x0 + 12, y + 14, que, GRIS, 15, a='end')]
        s += [t(x0 + k * (cw + g) + cw / 2, y + 42, e, GRIS, 14.5, True, 'middle') for k, (e, _) in enumerate(EPOCAS)]
        y += 54
        for n, col, sub, _, ps in lineas:
            ep = [[p for p in ps if ([0] + [f for _, f in EPOCAS])[k] < p[0] <= f] for k, (_, f) in enumerate(EPOCAS)]
            h = 40 + 79 * max(map(len, ep))
            s += [f'<rect x="{x0-12}" y="{y}" width="{w-2*x0+24}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-opacity=".45"/>', t(x0, y + 24, n, col, 17, True), t(w - x0, y + 24, sub, GRIS, 14.5, a='end')]
            for k, e in enumerate(ep):
                for j, p in enumerate(e):
                    x, yy = x0 + k * (cw + g), y + 38 + 79 * j
                    s += [f'<rect x="{x}" y="{yy}" width="{cw}" height="72" rx="10" {borde(col, p)}/>', t(x + 12, yy + 22, f'{p[1]}, {p[0]}', col, 14, True), t(x + 12, yy + 43, p[2]), t(x + 12, yy + 60, p[3])]
            y += h + 12
        y += 22
    guarda('papers.svg', w, y - 16, s)


def celular():
    w, x0, y = 440, 20, 108
    s = [t(x0, 40, 'No paramétrica en papers', TXT, 23, True), t(x0, 66, 'De 1904 a 2026. En punteado, preprints:', GRIS, 15), t(x0, 87, 'sin revisión por pares conocida.', GRIS, 15)]
    for nom, que, lineas in GRUPOS:
        s += [t(12, y + 20, nom, TXT, 19, True), t(12, y + 42, que, GRIS, 14.5)]
        y += 56
        for n, col, _, _, ps in lineas:
            h = 40 + 55 * len(ps)
            s += [f'<rect x="8" y="{y}" width="{w-16}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-opacity=".45"/>', t(x0, y + 25, n, col, 16.5, True)]
            for j, p in enumerate(ps):
                yy = y + 36 + 55 * j
                s += [f'<rect x="{x0-4}" y="{yy}" width="{w-2*x0+8}" height="49" rx="10" {borde(col, p)}/>', t(x0 + 6, yy + 21, p[1], col, 14, True), t(x0 + 6, yy + 39, p[0], GRIS, 14), t(x0 + 172, yy + 21, p[2], TXT, 14.5), t(x0 + 172, yy + 39, p[3], TXT, 14.5)]
            y += h + 12
        y += 18
    guarda('papers-celular.svg', w, y - 12, s)


def tablas():
    s = ''
    for nom, que, lineas in GRUPOS:
        s += f'## {nom}\n\n{que[0].upper() + que[1:]}.\n\n'
        for n, _, sub, sigue, ps in lineas:
            s += f'### {n}\n\nParte de {sigue}.\n\n| Año | Paper | Qué aportó |\n|---|---|---|\n'
            s += ''.join(f'| {p[0]} | {p[1]}, [*{p[4]}*]({p[5]}){" (preprint)" if pre(p) else ""} | {p[6]} |\n' for p in ps) + '\n'
    f = RAIZ / 'guia/papers.md'
    doc, k = re.subn(r'(<!-- papers -->\n).*?(<!-- /papers -->)', lambda m: m[1] + '\n' + s + m[2], f.read_text(encoding='utf-8'), flags=re.S)
    assert k == 1
    f.write_text(doc, encoding='utf-8')


escritorio(); celular(); tablas()
print(ALT)
