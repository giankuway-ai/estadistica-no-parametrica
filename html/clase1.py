## Clase 1 · Datos categóricos, en Python
## Mismas claves que clase1.R: construir.py pega cada bloque, con su salida real, debajo del de R.

#@ prep
import numpy as np
import pandas as pd
np.set_printoptions(legacy="1.25")                # que muestre 0.5 y no np.float64(0.5)
from itertools import chain, combinations
from scipy import stats
from scipy.stats import contingency
from statsmodels.stats.contingency_tables import SquareTable, StratifiedTable, mcnemar
from statsmodels.stats.proportion import proportion_confint

datos = pd.read_excel("Caso 1.xlsx")
print(datos["Ciudad"].value_counts().sort_index())
#@ fin

#@ p1
iqui = datos[datos["Ciudad"] == "Iquitos"]
print(iqui["Instagram"].value_counts())          # no = 124, si = 100
n = len(iqui); x = int((iqui["Instagram"] == "si").sum())
print("x =", x, " n =", n, " p_hat =", x / n)

# Exacta
r = stats.binomtest(100, 224, p=0.45, alternative="less")
print("exacta: p =", r.pvalue, " IC:", r.proportion_ci())
print(stats.binom.cdf(100, 224, 0.45))           # = P(X <= 100): el mismo p-valor

# Aproximada (normal), sin y con corrección por continuidad
ee = np.sqrt(0.45 * 0.55 / 224)
for nombre, corr, ic in [("sin corrección", 0, "wilson"), ("con corrección", 0.5 / 224, "wilsoncc")]:
    z = (100/224 - 0.45 + corr) / ee
    print(nombre, " X2 =", z**2, " p =", stats.norm.cdf(z), " IC hasta", r.proportion_ci(method=ic).high)
#@ fin

#@ p1_manual
z = (100/224 - 0.45) / np.sqrt(0.45 * 0.55 / 224)
print("Z =", z, " Z2 =", z**2, " p =", stats.norm.cdf(z))
#@ fin

#@ p1_ic
r = stats.binomtest(100, 224, p=0.45)
print("Clopper-Pearson", r.proportion_ci(0.95, method="exact"))
print("Wilson corregido", r.proportion_ci(0.95, method="wilsoncc"))
for metodo in ["normal", "agresti_coull"]:       # "normal" es el de Wald
    print(metodo, np.round(proportion_confint(100, 224, alpha=0.05, method=metodo), 7))
#@ fin

#@ p2
ayac = datos[datos["Ciudad"] == "Ayacucho"]
med1 = (ayac["Adición1"] == "baja").astype(int)
med2 = (ayac["Adición2"] == "baja").astype(int)
t = pd.crosstab(med1, med2); print(t)            # filas = antes, columnas = después

for nombre, op in [("con corrección", dict(exact=False, correction=True)),
                   ("sin corrección", dict(exact=False, correction=False)), ("exacta", dict(exact=True))]:
    r = mcnemar(t, **op); print(nombre, " estadístico =", r.statistic, " p =", r.pvalue)

b, c = int(t.loc[0, 1]), int(t.loc[1, 0])        # las discordantes
ic = stats.binomtest(b, b + c).proportion_ci()
print("odds ratio =", b / c, " IC 95 %:", ic.low / (1 - ic.low), "a", ic.high / (1 - ic.high))
#@ fin

#@ p3a
def multinomial_exacta(o, p):
    """Suma la probabilidad de todos los resultados tan raros como el observado, o más."""
    n, k = sum(o), len(o)
    cortes = np.fromiter(chain.from_iterable(combinations(range(n + k - 1), k - 1)), int).reshape(-1, k - 1)
    todos = np.diff(cortes, axis=1, prepend=-1, append=n + k - 1) - 1      # cada fila, un reparto de los n casos
    pr = stats.multinomial.pmf(todos, n, p)
    return pr[pr <= stats.multinomial.pmf(o, n, p) * (1 + 1e-9)].sum()

truji = datos[datos["Ciudad"] == "Trujillo"]
tabla1 = truji["Película"].value_counts().sort_index()
proba = np.array([0.2, 0.3, 0.4, 0.1])           # amor, humor, sexo, violencia
print(pd.DataFrame({"observado": tabla1, "esperado": tabla1.sum() * proba}).T)

r = stats.chisquare(tabla1, tabla1.sum() * proba)
print("X2 =", r.statistic, " gl =", len(proba) - 1, " p =", r.pvalue)
print("exacta: p =", multinomial_exacta(tabla1.to_numpy(), proba))
#@ fin

#@ p3b
puca = datos[datos["Ciudad"] == "Pucallpa"]
tabla2 = puca["Película"].value_counts().sort_index()
print(pd.DataFrame({"observado": tabla2, "esperado": tabla2.sum() * proba}).T)   # esperados < 5

r = stats.chisquare(tabla2, tabla2.sum() * proba)
print("X2 =", r.statistic, " gl = 3  p =", r.pvalue)                    # aproximación dudosa
print("exacta: p =", multinomial_exacta(tabla2.to_numpy(), proba))      # aquí manda la exacta
#@ fin

#@ p4
tum = datos[datos["Ciudad"] == "Tumbes"]
t = pd.crosstab(tum["Adición1"], tum["Adición2"]); print(t)
r = SquareTable(t, shift_zeros=False).homogeneity(method="stuart_maxwell")
print("X2 =", r.statistic, " gl =", r.df, " p =", r.pvalue)
#@ fin

#@ p5
tabla3 = pd.crosstab(datos["Ciudad"], datos["Lectura"])
print(tabla3)
print(pd.crosstab(datos["Ciudad"], datos["Lectura"], normalize="index").round(3))   # % de lectura por ciudad
res = stats.chi2_contingency(tabla3)
print("X2 =", res.statistic, " gl =", res.dof, " p =", res.pvalue)
esp = pd.DataFrame(res.expected_freq, tabla3.index, tabla3.columns)
print(esp)                                       # todos >= 5: la aproximación es válida
print(stats.chi2.isf(0.05, 4))                   # valor crítico
print(stats.chi2.sf(3.0179, 4))                  # p-valor
#@ fin

#@ p5_aporte
print(((tabla3 - esp) / np.sqrt(esp)).round(2))  # |residuo| > 2 sería llamativo
#@ fin

#@ p6
print(pd.crosstab(datos["Instagram"], datos["Ciudad"]))
# Ayacucho vs Iquitos: filas = (usa, no usa) Instagram
tabla = pd.DataFrame({"Ayacucho": [111, 87], "Iquitos": [100, 124]}, index=["si", "no"])
print(tabla); print(tabla / tabla.sum())         # % por ciudad

oc = contingency.odds_ratio(tabla)               # odds ratio condicional, el mismo que da R
print("odds ratio =", oc.statistic)
for h1 in ["greater", "two-sided"]:
    print(h1, " p =", stats.fisher_exact(tabla, alternative=h1).pvalue, " IC:", oc.confidence_interval(0.95, h1))
#@ fin

#@ p7
tablas = {c: pd.crosstab(g["Género"], g["Lectura"]) for c, g in datos.groupby("Ciudad")}
for c, t in tablas.items(): print(c); print(t)
st = StratifiedTable([t.to_numpy() for t in tablas.values()])
r = st.test_null_odds(correction=True)
print("Mantel-Haenszel X2 =", r.statistic, " p =", r.pvalue)
print("odds ratio común =", st.oddsratio_pooled, " IC 95 %:", st.oddsratio_pooled_confint())
r = st.test_equal_odds()                         # Breslow-Day: ¿el OR es el mismo en todas las ciudades?
print("Breslow-Day X2 =", r.statistic, " p =", r.pvalue)
#@ fin

#@ p8
tabla6 = pd.crosstab(truji["Género"], truji["Película"])
print(tabla6)
res = stats.chi2_contingency(tabla6)
print("X2 =", res.statistic, " gl =", res.dof, " p =", res.pvalue)
print(res.expected_freq.round(2))                # mínimo 6.9: la aproximación vale
print(stats.chi2.isf(0.05, 3))
print(stats.chi2.sf(172.38, 3))
#@ fin

#@ p9
tabla7 = pd.crosstab(iqui["Género"], iqui["Lectura"])
for t in [tabla6, tabla7]:
    print(t)
    x2 = stats.chi2_contingency(t, correction=False)
    g2 = stats.chi2_contingency(t, correction=False, lambda_="log-likelihood")
    print("Pearson          X2 =", x2.statistic, " p =", x2.pvalue)
    print("Razón de verosim. G2 =", g2.statistic, " p =", g2.pvalue)
    print("V de Cramér =", contingency.association(t, "cramer"), " contingencia =", contingency.association(t, "pearson"))
print("Phi =", np.sqrt(x2.statistic / tabla7.to_numpy().sum()))     # solo para tablas 2x2
#@ fin

#@ p10
r = stats.spearmanr(tum["Facebook"], tum["Tlectura"]); n = len(tum)
print("rho =", r.statistic, " S =", (n**3 - n) * (1 - r.statistic) / 6, " p =", r.pvalue)
r = stats.kendalltau(tum["Facebook"], tum["Tlectura"])
print("tau =", r.statistic, " |z| =", stats.norm.isf(r.pvalue / 2), " p =", r.pvalue)
#@ fin

#@ e_idea
x, n = 8, 10
print(n * 0.5)                                   # esperado bajo H0
print(stats.binom.pmf(range(11), 10, 0.5))       # P(X = 0), ..., P(X = 10)
print(stats.binom.pmf([8, 9, 10], 10, 0.5).sum())   # p-valor: P(X >= 8)
#@ fin

#@ e_binom
print(stats.binom.pmf(range(101), 224, 0.45).sum())   # P(X <= 100)
#@ fin

#@ e_mcnemar
b1, c1 = 15, 5
x2 = (b1 - c1)**2 / (b1 + c1); print(x2)         # chi-cuadrado de McNemar
print(stats.chi2.sf(x2, 1))
print(stats.binomtest(b1, b1 + c1, 0.5).pvalue)  # versión exacta: b ~ Bin(b + c, 0.5)
#@ fin

#@ e_gof
obs = np.array([5, 8, 9, 8, 10, 20]); esp = np.repeat(10, 6)
contrib = (obs - esp)**2 / esp
print(pd.DataFrame([obs, esp, contrib], index=["observado", "esperado", "aporte"]))
print(contrib.sum(), stats.chi2.sf(contrib.sum(), 5))
print(stats.chisquare(obs))                      # scipy da lo mismo
#@ fin

#@ p3_aporte
o = tabla1; e = o.sum() * proba
print(pd.DataFrame({"observado": o, "esperado": e, "aporte": ((o - e)**2 / e).round(1), "residuo": ((o - e) / np.sqrt(e)).round(1)}))
#@ fin

#@ e_homog
tab = np.array([[60, 40], [40, 60]])             # filas A y B; columnas lee, no lee
esp = np.outer(tab.sum(axis=1), tab.sum(axis=0)) / tab.sum()   # fila x columna / n
print(tab); print(esp)
print(((tab - esp)**2 / esp).sum())              # chi-cuadrado a mano
print(stats.chi2_contingency(tab, correction=False).statistic)
#@ fin

#@ e_fisher
te = np.array([[3, 1], [1, 3]]); print(te)       # filas = lo que dijo, columnas = lo real
# Con los márgenes fijos (4 y 4) los aciertos son hipergeométricos: hypergeom(total, leche primero, elegidas)
pr = stats.hypergeom.pmf(range(5), 8, 4, 4); print(pr)
print(pr[3:].sum())                              # p-valor unilateral = P(a >= 3)
print(stats.fisher_exact(te, alternative="greater").pvalue)
#@ fin

#@ e_simpson
ciudad1 = np.array([[80, 20], [70, 30]]); ciudad2 = np.array([[30, 70], [2, 8]])   # filas X, Y; columnas lee, no
juntas = ciudad1 + ciudad2
print("lee: X, Y =", juntas[:, 0] / juntas.sum(axis=1))        # juntas: al revés que en cada ciudad
print("OR juntas =", juntas[0, 0] * juntas[1, 1] / (juntas[0, 1] * juntas[1, 0]))
print("OR controlando la ciudad =", StratifiedTable([ciudad1, ciudad2]).oddsratio_pooled)
#@ fin

#@ p7_estratos
for c, t in tablas.items():
    m = t.to_numpy(); print(c, round(m[0, 0] * m[1, 1] / (m[0, 1] * m[1, 0]), 2))
#@ fin

#@ e_v
t1 = np.array([[30, 20], [20, 30]])
for t in [t1, t1 * 10]:
    print("n =", t.sum(), " chi2 =", stats.chi2_contingency(t, correction=False).statistic, " V =", contingency.association(t, "cramer"))
#@ fin

#@ e_spear
x = np.array([1, 2, 3, 4, 5]); y = np.array([2, 1, 4, 3, 5])
d = x - y; print(d)
print(1 - 6 * (d**2).sum() / (5 * (5**2 - 1)))   # fórmula de Spearman
print(np.corrcoef(x, y)[0, 1])                   # Pearson sobre los rangos: lo mismo
#@ fin

#@ pc0
PC1 = pd.read_excel("../../practicas-calificadas/PC1/PC1.xlsx")
print(PC1["sede"].value_counts().sort_index())
#@ fin

#@ pc1
orden = ["Muy insatisfecho", "Insatisfecho", "Neutral", "Satisfecho", "Muy satisfecho"]
sur = PC1[PC1["sede"] == "Sur"]
s1 = sur["satisfacción1"].map(orden.index)       # 0 = peor ... 4 = mejor
s2 = sur["satisfacción2"].map(orden.index)
r = stats.spearmanr(s1, s2, alternative="greater"); n = len(s1)
print("rho =", r.statistic, " S =", (n**3 - n) * (1 - r.statistic) / 6, " p =", r.pvalue)
#@ fin

#@ pc1_mal
# pandas también ordena las categorías alfabéticamente si no se le dice el orden
a1 = sur["satisfacción1"].astype("category"); a2 = sur["satisfacción2"].astype("category")
print(list(a1.cat.categories))
print(stats.spearmanr(a1.cat.codes, a2.cat.codes, alternative="greater"))
#@ fin

#@ pc2
este = PC1[PC1["sede"] == "Este"]
t = pd.crosstab(este["consulta1"], este["consulta2"]); print(t)
r = SquareTable(t, shift_zeros=False).homogeneity(method="stuart_maxwell")
print("X2 =", r.statistic, " gl =", r.df, " p =", r.pvalue)
#@ fin

#@ pc3
centro = PC1[PC1["sede"] == "Centro"]
tc = centro["contacto"].value_counts().sort_index()   # orden: Email, Llamada, WhatsApp
pc = np.array([0.30, 0.20, 0.50])                     # en ese mismo orden
r = stats.chisquare(tc, tc.sum() * pc)
print(pd.DataFrame({"observado": tc, "esperado": tc.sum() * pc}).T)
print("X2 =", r.statistic, " p =", r.pvalue, " exacta: p =", multinomial_exacta(tc.to_numpy(), pc))
#@ fin

#@ pc4
norte = PC1[PC1["sede"] == "Norte"]
print(norte["pago"].value_counts())
r = stats.binomtest(46, 134, p=0.35, alternative="less")
print("proporción =", 46 / 134, " p =", r.pvalue, " IC 95 %:", r.proportion_ci())
print(stats.binomtest(134 - 46, 134).proportion_ci(0.96))   # proporción que NO paga en efectivo
#@ fin

#@ pc5
h = PC1[(PC1["sede"] != "Este") & (PC1["género"] == "Masculino")]
yoga = np.where(h["actividad"] == "Yoga", "Yoga", "Otra")
th = pd.crosstab(h["sede"], yoga); print(th)
print(pd.crosstab(h["sede"], yoga, normalize="index"))
res = stats.chi2_contingency(th)
print("X2 =", res.statistic, " gl =", res.dof, " p =", res.pvalue)
print(res.expected_freq)
#@ fin

#@ pc5_mal
todos = PC1[PC1["sede"] != "Este"]               # lo que hace la solución del profesor
st = StratifiedTable([pd.crosstab(g["actividad"] == "Yoga", g["género"]).to_numpy() for _, g in todos.groupby("sede")])
r = st.test_null_odds(correction=True)
print("X2 =", r.statistic, " p =", r.pvalue, " OR común =", st.oddsratio_pooled, " IC:", st.oddsratio_pooled_confint())
#@ fin

#@ pc6
print(pd.crosstab(PC1["sede"], PC1["nivel"] == "Principiante"))
m = pd.DataFrame({"Sur": [30, 77], "Norte": [34, 100]}, index=["Principiante", "Otro"]); print(m)
oc = contingency.odds_ratio(m)
print("p =", stats.fisher_exact(m, alternative="less").pvalue, " OR =", oc.statistic, " IC:", oc.confidence_interval(0.95, "less"))
#@ fin
