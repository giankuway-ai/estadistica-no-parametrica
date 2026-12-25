## Clase 3 · Muestras pareadas y dos independientes, en Python
## Mismas claves que clase3.R: construir.py pega cada bloque, con su salida real, debajo del de R.

#@ prep
import numpy as np
import pandas as pd
np.set_printoptions(legacy="1.25")               # que muestre 0.5 y no np.float64(0.5)
from math import comb
from scipy import stats

Caso3 = pd.read_excel("Caso 3.xlsx")
Caso3.columns = Caso3.columns.str.strip()
mas = Caso3[Caso3["Género"] == "Masculino"]
fem = Caso3[Caso3["Género"] == "Femenino"]
print("hombres =", len(mas), " mujeres =", len(fem))

# Pruebas exactas que admiten empates (scipy no las trae). Trabajan con el doble de cada rango para tener enteros
def dist_signos(r):
    """P(V = j/2): cada rango es + o - con probabilidad 1/2."""
    dist = np.array([1.0])
    for a in np.rint(2*r).astype(int): dist = (np.pad(dist, (0, a)) + np.pad(dist, (a, 0)))/2
    return dist

def dist_suma(a, m):
    """P(suma = j/2) al elegir al azar m de los puntajes a."""
    a = np.rint(2*np.asarray(a)).astype(int); f = np.zeros((m + 1, a.sum() + 1)); f[0, 0] = 1
    for v in a: f[1:, v:] += f[:-1, :f.shape[1] - v].copy()
    return f[m]/f[m].sum()

def p_exacto(dist, obs, alternativa):
    v = np.arange(len(dist))/2; centro = (v*dist).sum()
    cola = {"less": v <= obs, "greater": v >= obs, "two-sided": abs(v - centro) >= abs(obs - centro) - 1e-9}[alternativa]
    return min(1, dist[cola].sum())

def wilcoxon_exacta(d, alternativa="two-sided"):
    d = np.asarray(d, float); d = d[d != 0]; r = stats.rankdata(abs(d)); V = r[d > 0].sum()
    return V, p_exacto(dist_signos(r), V, alternativa)

def mann_whitney_exacta(x, y, alternativa="two-sided", mu=0):
    m = len(x); r = stats.rankdata(np.r_[np.asarray(x) - mu, y]); W = r[:m].sum()
    return W - m*(m + 1)/2, p_exacto(dist_suma(r, m), W, alternativa)

def intervalo(valores, w, dist, conf):
    """Los valores que la prueba no rechaza; w: el estadístico si la diferencia fuera cada valor."""
    qi, qs = [np.argmax(dist.cumsum() >= q - 1e-12)/2 for q in ((1 - conf)/2, (1 + conf)/2)]
    return valores[w > qs].max(), valores[w <= qi].min()

def ic_pareado(d, conf):
    d = np.asarray(d, float); d = d[d != 0]; i, j = np.triu_indices(len(d)); walsh = np.sort((d[i] + d[j])/2)
    w = np.array([stats.rankdata(abs(d - v))[d > v].sum() for v in walsh])
    return intervalo(walsh, w, dist_signos(stats.rankdata(abs(d))), conf)

def ic_dos(x, y, conf):
    x, y = np.asarray(x, float), np.asarray(y, float); m = len(x); difs = np.sort(np.subtract.outer(x, y).ravel())
    w = np.array([stats.rankdata(np.r_[x - v, y])[:m].sum() for v in difs])
    return intervalo(difs, w, dist_suma(stats.rankdata(np.r_[x, y]), m), conf)

def simetria(x):
    """Miao, Gel y Gastwirth. H0: la distribución es simétrica."""
    x = np.asarray(x, float); med = np.median(x)
    z = np.sqrt(len(x))*(x.mean() - med)/(np.sqrt(np.pi/2)*abs(x - med).mean()*np.sqrt(np.pi/2 - 1))
    return z, 2*stats.norm.sf(abs(z))
#@ fin

#@ p1
d = (mas["WebD"] - mas["WebA"]).to_numpy(float)
print("empeora:", (d < 0).sum(), " igual:", (d == 0).sum(), " mejora:", (d > 0).sum())
print(stats.binomtest(13, 20, 0.5, alternative="greater").pvalue)   # prueba de signos: 13 mejoras en 20 cambios
print(stats.norm.sf((13 - 0.5 - 10)/(np.sqrt(20)/2)))               # normal con corrección
#@ fin

#@ p2
print("simetría: z = %.4f  p = %.5f" % simetria(d))                 # supuesto de Wilcoxon
print("Wilcoxon: V = %.1f  p = %.5f" % wilcoxon_exacta(d, "greater"))
print("IC 96 %:", ic_pareado(d, 0.96))
#@ fin

#@ p3
def grambsch(x, y, alternativa="two-sided"):
    D, S = x - y, x + y; Z = (D - D.mean())*(S - S.mean())
    z = np.sqrt(len(Z))*Z.mean()/Z.std(ddof=1)
    return z, {"greater": stats.norm.sf(z), "less": stats.norm.cdf(z), "two-sided": 2*stats.norm.sf(abs(z))}[alternativa]

print("var_antes =", mas["WebA"].var(), " var_despues =", mas["WebD"].var())
print("z = %.5f  p = %.4f" % grambsch(mas["WebA"], mas["WebD"], "greater"))
#@ fin

#@ p4
# McCulloch: Spearman entre la diferencia y la suma
r = stats.spearmanr(mas["WebA"] - mas["WebD"], mas["WebA"] + mas["WebD"], alternative="greater"); n = len(mas)
print("rho =", r.statistic, " S =", (n**3 - n)*(1 - r.statistic)/6, " p =", r.pvalue)
#@ fin

#@ p5
def ks_exacta(x, y):
    """Kolmogorov-Smirnov de dos muestras, exacta aunque haya empates: cuenta los órdenes con distancia menor que D."""
    x, y = np.sort(x), np.sort(y); m, n = len(x), len(y); z = np.sort(np.r_[x, y])
    D = abs(np.searchsorted(x, z, "right")/m - np.searchsorted(y, z, "right")/n).max()
    corte = np.r_[True, z[1:] != z[:-1], True]                     # solo se mira al terminar cada grupo de empates
    f = [[0]*(n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if not (corte[i + j] and abs(i/m - j/n) >= D - 1e-9):
                f[i][j] = 1 if i + j == 0 else (f[i - 1][j] if i else 0) + (f[i][j - 1] if j else 0)
    return D, 1 - f[m][n]/comb(m + n, m)

print("D = %.5f  p = %.4f" % ks_exacta(mas["Ingresos"], fem["Ingresos"]))
#@ fin

#@ p6
def rachas_dos(x, y):
    """Wald-Wolfowitz: rachas al ordenar las dos muestras juntas (en un empate, primero la de x)."""
    g = np.r_[np.zeros(len(x)), np.ones(len(y))][np.lexsort((np.r_[np.zeros(len(x)), np.ones(len(y))], np.r_[x, y]))]
    R = 1 + int((np.diff(g) != 0).sum()); m, n = len(x), len(y); N = m + n
    E = 1 + 2*m*n/N; V = 2*m*n*(2*m*n - N)/(N**2*(N - 1)); dif = R - E
    z = np.sign(dif)*max(abs(dif) - 0.5, 0)/np.sqrt(V)             # con corrección por continuidad
    return z, R, 2*stats.norm.sf(abs(z))

print("z = %.5f  rachas = %d  p = %.4f" % rachas_dos(mas["Ingresos"], fem["Ingresos"]))
#@ fin

#@ e_mw
A = np.array([3, 5, 8]); B = np.array([6, 9, 10, 12])
r = stats.rankdata(np.r_[A, B]); print(np.r_[A, B]); print(r)
W = r[:3].sum(); print("suma de rangos de A =", W, " U_A =", W - 3*4/2)
print(stats.mannwhitneyu(A, B))                  # sin empates y con pocos datos, scipy usa la exacta
#@ fin

#@ p7
print("mediana_F =", fem["Ingresos"].median(), " mediana_M =", mas["Ingresos"].median())
print("W = %.0f  p = %.4f" % mann_whitney_exacta(fem["Ingresos"], mas["Ingresos"], "greater", mu=10))
print("IC 96 %:", ic_dos(fem["Ingresos"], mas["Ingresos"], 0.96))
#@ fin

#@ p8
def fligner_policello(x, y):
    x, y = np.asarray(x), np.asarray(y)
    Px = np.array([(y < v).sum() + 0.5*(y == v).sum() for v in x]); Py = np.array([(x < v).sum() + 0.5*(x == v).sum() for v in y])
    V = ((Px - Px.mean())**2).sum() + ((Py - Py.mean())**2).sum()
    z = (Py.sum() - Px.sum())/(2*np.sqrt(V + Px.mean()*Py.mean()))
    return z, 2*stats.norm.sf(abs(z))

print("simetría: F", simetria(fem["Familiaridad"])[1], " M", simetria(mas["Familiaridad"])[1])
print("sd_F =", fem["Familiaridad"].std(), " sd_M =", mas["Familiaridad"].std())
print("Fligner-Policello: z = %.4f  p = %.3g" % fligner_policello(fem["Familiaridad"], mas["Familiaridad"]))
print(simetria(mas["Ingresos"])[1])              # aquí FP no sería válida
#@ fin

#@ p8_pot
def potencia(n, mu1, mu2, des, r, alfa, rng):
    a, b = rng.normal(mu1, des, (r, n)), rng.normal(mu2, des, (r, n))      # r pares de muestras, uno por fila
    p = {"t_student": stats.ttest_ind(a, b, axis=1).pvalue,
         "mann_whitney": stats.mannwhitneyu(a, b, axis=1, method="exact").pvalue,
         "fligner": np.array([fligner_policello(u, v)[1] for u, v in zip(a, b)])}
    return {k: round((v < alfa).mean()*100, 1) for k, v in p.items()}

print(potencia(n=20, mu1=10, mu2=12, des=2, r=1000, alfa=0.05, rng=np.random.default_rng(1)))
#@ fin

#@ p9
def conover_dos(x, y):
    """Rangos al cuadrado de las distancias a la media de cada grupo."""
    a = stats.rankdata(np.r_[abs(x - np.mean(x)), abs(y - np.mean(y))])**2; m, N = len(x), len(a)
    z = (a[:m].sum() - m*a.mean())/np.sqrt(m*(N - m)/N*a.var(ddof=1))
    return z, 2*stats.norm.sf(abs(z))

print("Z = %.5f  p = %.4f" % conover_dos(fem["Horas"], mas["Horas"]))
#@ fin

#@ p10
def moses(x, y, extremos=0):
    """S: puestos que abarca x al ordenar todo, quitando 'extremos' datos de x en cada punta."""
    m, n, h = len(x), len(y), extremos; r = np.sort(stats.rankdata(np.r_[x, y])[:m])[h:m - h]
    S = int(np.ceil(r[-1] - r[0] + 1))
    casos = sum(comb(i + m - 2*h - 2, i)*comb(n + 2*h + 1 - i, n - i) for i in range(min(S - m + 2*h, n) + 1))
    return S, casos/comb(m + n, m)

print("S = %d  p = %.4f" % moses(mas["Horas"], fem["Horas"]))
print("S = %d  p = %.4f" % moses(fem["Horas"], mas["Horas"]))
print("S = %d  p = %.4f" % moses(fem["Horas"], mas["Horas"], extremos=3))
#@ fin

#@ p11
def ansari_exacta(x, y, alternativa="two-sided"):
    """"greater": x es más disperso. Ojo: ansari.exact de R toma la cola contraria."""
    m = len(x); r = stats.rankdata(np.r_[x, y]); a = np.minimum(r, len(r) + 1 - r); AB = a[:m].sum()
    al_reves = {"greater": "less", "less": "greater"}              # más dispersión = puntajes más bajos
    return AB, p_exacto(dist_suma(a, m), AB, al_reves.get(alternativa, alternativa))

def siegel_tukey(x, y, alternativa="two-sided"):
    """Puesto 1 al menor, 2 y 3 a los dos mayores, 4 y 5 a los dos menores... y luego Mann-Whitney. "greater": x es más disperso."""
    z = np.sort(np.r_[x, y]); N = len(z); puesto = np.empty(N); i, j = 0, N - 1
    for k in range(1, N + 1):
        if k % 4 < 2: puesto[i] = k; i += 1
        else: puesto[j] = k; j -= 1
    puesto = pd.Series(puesto).groupby(z).mean()                   # empates: el promedio
    a, b = puesto[np.asarray(x)].to_numpy(), puesto[np.asarray(y)].to_numpy()
    cola = {"greater": "less", "less": "greater"}.get(alternativa, alternativa)      # más dispersión = puestos más bajos
    return b.sum(), stats.mannwhitneyu(a, b, alternative=cola, method="asymptotic").pvalue

def miller(x, y):
    """Jackknife del logaritmo de la varianza. H1: x varía más."""
    def pseudo(v):
        v = np.asarray(v, float); n = len(v)
        return n*np.log(v.var(ddof=1)) - (n - 1)*np.log([np.delete(v, i).var(ddof=1) for i in range(n)])
    a, b = pseudo(x), pseudo(y); J = (a.mean() - b.mean())/np.sqrt(a.var(ddof=1)/len(a) + b.var(ddof=1)/len(b))
    return J, stats.norm.sf(J)

# las cuatro con H1: los hombres son más dispersos. R da la cola contraria en Ansari, Siegel-Tukey y Miller
x, y = mas["Ingresos"], fem["Ingresos"]
r = stats.mood(x, y, alternative="greater"); print("Mood: Z = %.5f  p = %.4f" % (r.statistic, r.pvalue))
print("Ansari-Bradley: AB = %.0f  p = %.4f" % ansari_exacta(x, y, "greater"))
print("Siegel-Tukey: ST = %.0f  p = %.4f" % siegel_tukey(x, y, "greater"))
print("Miller: J = %.6f  p = %.4f" % miller(x, y))
print("sd_M =", x.std(), " sd_F =", y.std())
#@ fin

#@ pc30
inter = pd.read_excel("../../practicas-calificadas/PC3/PC3.xlsx", sheet_name=0)
con = pd.read_excel("../../practicas-calificadas/PC3/PC3.xlsx", sheet_name=1)
print("intervención =", len(inter), " control =", len(con))
#@ fin

#@ pc3_1
d = inter["Energia_despues"] - inter["Energia_antes"]
print("simetría: p =", simetria(d)[1])
print("Wilcoxon: V = %.1f  p = %.4f" % wilcoxon_exacta(d, "greater"))
print("IC 96 %:", ic_pareado(d, 0.96))
#@ fin

#@ pc3_2
print("z = %.5f  p = %.4f" % grambsch(inter["IMC_despues"], inter["IMC_antes"], "less"))
print("var_antes =", inter["IMC_antes"].var(), " var_despues =", inter["IMC_despues"].var())
#@ fin

#@ pc3_3
print("z = %.4f  rachas = %d  p = %.4f" % rachas_dos(inter["Edad"], con["Edad"]))      # misma forma
print("W = %.0f  p = %.3f" % mann_whitney_exacta(inter["Edad"], con["Edad"]))
print("IC 96 %:", ic_dos(inter["Edad"], con["Edad"], 0.96))
#@ fin

#@ pc3_4
print(mann_whitney_exacta(inter["Actividad"], con["Actividad"])[1])                    # medianas iguales
print("AB = %.0f  p = %.4f" % ansari_exacta(inter["Actividad"], con["Actividad"], "greater"))   # R da la cola contraria
#@ fin

#@ pc3_5
print("mediana_int =", inter["IMC_antes"].median(), " mediana_con =", con["IMC"].median())
print("Z = %.5f  p = %.4f" % conover_dos(con["IMC"], inter["IMC_antes"]))
#@ fin
