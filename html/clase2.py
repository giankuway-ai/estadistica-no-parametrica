## Clase 2 · Una muestra, en Python
## Mismas claves que clase2.R: construir.py pega cada bloque, con su salida real, debajo del de R.

#@ prep
import numpy as np
import pandas as pd
np.set_printoptions(legacy="1.25")                # que muestre 0.5 y no np.float64(0.5)
from scipy import stats
from statsmodels.sandbox.stats.runs import runstest_1samp
from statsmodels.stats.diagnostic import lilliefors, normal_ad

Caso2 = pd.read_excel("Caso 2.xlsx")
Caso2.columns = Caso2.columns.str.strip()        # el Excel trae espacios al final de los nombres
monto = Caso2["Monto"].to_numpy(float)
conc = Caso2["Concurrencia"].to_numpy(float)
print(Caso2["Monto"].describe())
#@ fin

#@ e_rachas
s = np.array(list("+++--+----"))                 # 10 observaciones sobre/bajo la mediana
R = 1 + int((s[1:] != s[:-1]).sum())             # cada cambio de signo empieza una racha
n1, n2 = int((s == "+").sum()), int((s == "-").sum())
print("R =", R, " n1 =", n1, " n2 =", n2, " esperado =", 1 + 2*n1*n2/(n1 + n2))
#@ fin

#@ p1
med = np.median(conc); print(med)
signo = conc > med
print("bajo o igual:", (~signo).sum(), " sobre:", signo.sum())
print("rachas:", 1 + (signo[1:] != signo[:-1]).sum())
print("z, p =", runstest_1samp(signo.astype(int), cutoff=0.5, correction=False))
#@ fin

#@ p2
def bartels(x):
    r, n = stats.rankdata(x), len(x)
    rvn = (np.diff(r)**2).sum() / ((r - r.mean())**2).sum()
    v = 4*(n - 2)*(5*n**2 - 2*n - 9) / (5*n*(n + 1)*(n - 1)**2)
    z = (rvn - 2) / np.sqrt(v)
    return rvn, z, 2*stats.norm.sf(abs(z))

print("RVN = %.4f  z = %.4f  p = %.4f" % bartels(conc))
#@ fin

#@ e_ks
x = np.array([2, 4, 5, 7, 9])                    # 5 datos; H0: uniforme(0, 10)
F0 = x / 10; antes = np.arange(5) / 5; despues = np.arange(1, 6) / 5
print(pd.DataFrame([x, antes, despues, F0], index=["x", "F_antes", "F_despues", "F0"]))
print(max(abs(despues - F0).max(), abs(antes - F0).max()))
print(stats.kstest(x, stats.uniform(0, 10).cdf).statistic)
#@ fin

#@ p3
# Pesos simulados (n = 200) de una N(78, 3). Otra semilla que en R: D y p cambian, la conclusión no
rng = np.random.default_rng(2)
pesos = rng.normal(78, 3, 200).round(1)
print(stats.kstest(pesos, stats.norm(78, 3).cdf, method="asymp"))   # H0 totalmente especificada: válido
print(stats.kstest(pesos, "expon", method="asymp"))                # contra una exponencial(1): se rechaza
#@ fin

#@ p4
print("Lilliefors: D, p =", lilliefors(monto, dist="norm", pvalmethod="approx"))   # parámetros estimados: correcto
print(stats.kstest(monto, stats.norm(monto.mean(), monto.std(ddof=1)).cdf, method="asymp"))   # mismo D, p-valor inválido
print(stats.kstest(monto, "norm", method="asymp"))                 # contra N(0,1): sin sentido
#@ fin

#@ p5
print("Anderson-Darling: A, p =", normal_ad(monto))                # ajusta por estimar media y sd

F = stats.norm.cdf(np.sort(monto), monto.mean(), monto.std(ddof=1)); n = len(F); i = np.arange(1, n + 1)
W = 1/(12*n) + ((F - (2*i - 1)/(2*n))**2).sum(); WW = W*(1 + 0.5/n)
p = np.exp(0.886 - 31.62*WW + 10.897*WW**2)                        # aproximación de Stephens para 0.051 < WW < 0.092
print("Cramér-von Mises: W =", W, " p =", p)

# los mismos estadísticos como si media y sd fueran conocidas: p-valores inflados
A = -n - ((2*i - 1)*(np.log(F) + np.log(1 - F[::-1]))).mean()
rng = np.random.default_rng(1); u = np.sort(rng.random((200_000, n)), axis=1)   # Anderson-Darling: por simulación
Asim = -n - ((2*i - 1)*(np.log(u) + np.log(1 - u[:, ::-1]))).mean(axis=1)
print((Asim >= A).mean())
print(stats.cramervonmises(monto, stats.norm(monto.mean(), monto.std(ddof=1)).cdf).pvalue)
#@ fin

#@ p6
# las 80 respuestas que salieron en R (para sortear otras: np.random.default_rng(12).integers(0, 6, 80))
respu = np.repeat(range(6), [4, 16, 12, 17, 20, 11])
tabla = np.bincount(respu); print(tabla)
p = respu.mean() / 5; print(p)                   # un parámetro estimado
prob = stats.binom.pmf(range(6), 5, p)
print((80 * prob).round(2))                      # esperados: hay uno menor que 5 en los extremos
junta = lambda v: np.array([v[:2].sum(), v[2], v[3], v[4:].sum()])
print(pd.DataFrame([junta(tabla), (80 * junta(prob)).round(2)], index=["observado", "esperado"], columns=range(1, 5)))
r = stats.chisquare(junta(tabla), 80 * junta(prob), ddof=1)      # gl = k - 1 - parámetros estimados
print("X2 =", r.statistic, " p =", r.pvalue)
#@ fin

#@ p7
def shapiro_francia(x):
    n = len(x); m = stats.norm.ppf((np.arange(1, n + 1) - 0.375)/(n + 0.25))
    W = np.corrcoef(np.sort(x), m)[0, 1]**2; u = np.log(n); v = np.log(u)
    z = (np.log(1 - W) - (-1.2725 + 1.0521*(v - u))) / (1.0308 - 0.26758*(v + 2/u))
    return W, stats.norm.sf(z)

def pearson_normal(x):
    n = len(x); k = int(np.ceil(2*n**0.4))       # clases con la misma probabilidad
    o = np.bincount((k*stats.norm.cdf(x, x.mean(), x.std(ddof=1))).astype(int), minlength=k)
    P = ((o - n/k)**2/(n/k)).sum()
    return P, stats.chi2.sf(P, k - 3)

print("Shapiro-Wilk       ", *stats.shapiro(monto))
print("Shapiro-Francia    ", *shapiro_francia(monto))
print("D'Agostino omnibus ", *stats.normaltest(monto))
print("  asimetría        ", *stats.skewtest(monto))
print("  curtosis         ", *stats.kurtosistest(monto))
print("Jarque-Bera        ", *stats.jarque_bera(monto))
print("Pearson chi2       ", *pearson_normal(monto))
print("asimetría =", stats.skew(monto), " curtosis =", stats.kurtosis(monto, fisher=False))
#@ fin

#@ p8
def simetria(x, opcion="MGG"):
    """MGG: Miao, Gel y Gastwirth. CM: Cabilio y Masaro. H0: la distribución es simétrica."""
    x = np.asarray(x, float); dif = x.mean() - np.median(x)
    escala = x.std(ddof=1) if opcion == "CM" else np.sqrt(np.pi/2)*abs(x - np.median(x)).mean()
    z = np.sqrt(len(x))*dif/(escala*np.sqrt(np.pi/2 - 1))
    return z, 2*stats.norm.sf(abs(z))

print("media =", monto.mean(), " mediana =", np.median(monto))
print("CM : z = %.5f  p = %.4f" % simetria(monto, "CM"))
print("MGG: z = %.5f  p = %.4f" % simetria(monto))
#@ fin

#@ p8_triadas
def triadas(x):
    x = np.asarray(x, float); n = len(x)
    a, b, d = x[:, None, None], x[None, :, None], x[None, None, :]
    voto = np.sign(a + b - 2*d) + np.sign(a + d - 2*b) + np.sign(b + d - 2*a)
    i = np.arange(n); voto[i, i, :] = 0; voto[i, :, i] = 0; voto[:, i, i] = 0     # solo tríos de datos distintos
    T = voto.sum()/6; Bi = voto.sum(axis=(1, 2))/2; Bij = voto.sum(axis=2); N = n*(n - 1)*(n - 2)
    v = ((n-3)*(n-4)/((n-1)*(n-2))*(Bi**2).sum() + (n-3)/(n-4)*(Bij**2).sum()/2 + N/6 - (1 - (n-3)*(n-4)*(n-5)/N)*T**2)
    z = T/np.sqrt(v)
    return dict(trios=N//6, derecha=int((voto > 0).sum()/6), izquierda=int((voto < 0).sum()/6), T=int(T), Z=round(float(z), 4), p=round(float(2*stats.norm.sf(abs(z))), 4))

r = triadas([1, 2, 3, 4, 20])                    # ejemplo chico: 5 datos, 10 tríos
print({k: r[k] for k in ["trios", "derecha", "izquierda", "T"]})
print(triadas(monto))
#@ fin

#@ e_signos
d = np.array([3, -1, 4, 2, -2, 5, 1, 6, -0.5, 7])   # diferencias con la mediana propuesta
print("positivos =", (d > 0).sum(), " negativos =", (d < 0).sum())
print(stats.binomtest(int((d < 0).sum()), 10, 0.5, alternative="less").pvalue)
r = stats.rankdata(abs(d))
print(pd.DataFrame([d, r, np.sign(d)*r], index=["d", "rango", "rango_con_signo"]))
print("Vmas =", r[d > 0].sum(), " Vmenos =", r[d < 0].sum())
print(stats.wilcoxon(d, alternative="greater", method="asymptotic", correction=True).pvalue)   # hay empates: normal, como R
#@ fin

#@ p9
menos, mas = int((monto < 29).sum()), int((monto > 29).sum())
print("bajo 29:", menos, " empates:", (monto == 29).sum(), " sobre 29:", mas)
print(stats.binomtest(mas, menos + mas, 0.5, alternative="less").pvalue)   # prueba de signos
print(stats.binom.cdf(20, 48, 0.5))                                 # el mismo p-valor: binomial
print(stats.norm.cdf((20 - 0.5*48)/(np.sqrt(48)/2)))                # aproximación normal sin corrección
print("IC 97 % de la mediana:", stats.quantile_test(monto, q=0, p=0.5).confidence_interval(0.97))
#@ fin

#@ p10
def dist_signos(r):
    """Distribución exacta de V con los rangos r (sirve con empates). Trabaja con 2r para tener enteros."""
    dist = np.array([1.0])
    for a in np.rint(2*r).astype(int):           # cada rango es + o - con probabilidad 1/2
        dist = (np.pad(dist, (0, a)) + np.pad(dist, (a, 0))) / 2
    return dist                                  # dist[j] = P(V = j/2)

def wilcoxon_exacta(d, alternativa="two-sided"):
    d = np.asarray(d, float); d = d[d != 0]; r = stats.rankdata(abs(d)); V = r[d > 0].sum()
    dist = dist_signos(r); j = int(round(2*V))
    menor, mayor = dist[:j + 1].sum(), dist[j:].sum()
    return V, {"less": menor, "greater": mayor, "two-sided": min(1, 2*min(menor, mayor))}[alternativa]

def ic_wilcoxon(x, mu, conf, normal=False):
    """Intervalo para la mediana: los valores (promedios de Walsh) que la prueba no rechaza."""
    d = x[x != mu]; i, j = np.triu_indices(len(d)); walsh = np.sort((d[i] + d[j])/2)
    r = stats.rankdata(abs(d - mu)); colas = ((1 - conf)/2, (1 + conf)/2)
    if normal: qi, qs = stats.norm(r.sum()/2, np.sqrt((r**2).sum()/4)).ppf(colas)
    else: qi, qs = [np.argmax(dist_signos(r).cumsum() >= q - 1e-12)/2 for q in colas]
    w = np.array([stats.rankdata(abs(d - m))[d > m].sum() for m in walsh])    # V si la mediana fuera m
    return walsh[w > qs].max(), walsh[w <= qi].min()

print("exacta: V = %.1f  p = %.5f" % wilcoxon_exacta(monto - 29, "less"))
print("normal:", stats.wilcoxon(monto - 29, alternative="less", method="asymptotic", correction=True).pvalue)
print("IC 97 %:", ic_wilcoxon(monto, 29, 0.97))
#@ fin

#@ p10_pot
def potencia(n, mu0, mu, des, r, alfa, rng):
    d = rng.normal(mu, des, (r, n)) - mu0                       # r muestras, una por fila
    k = (d > 0).sum(axis=1)
    s = np.minimum(1, 2*stats.binom.cdf(np.minimum(k, n - k), n, 0.5))
    w = stats.wilcoxon(d, axis=1).pvalue                        # exacta con n <= 50, normal después
    return "signos %.1f  wilcoxon %.1f" % ((s < alfa).mean()*100, (w < alfa).mean()*100)

rng = np.random.default_rng(1)
print(potencia(45, 10, 10.5, 1, 200, 0.05, rng))                # % de rechazos
print(potencia(500, 10, 10.5, 1, 200, 0.05, rng))
#@ fin

#@ e_grubbs
x = np.array([10, 11, 9, 10, 12, 25])
print("media =", x.mean(), " sd =", x.std(ddof=1))
print((x.max() - x.mean()) / x.std(ddof=1))      # G: a cuántas desviaciones está el más lejano
print((25 - 12) / (25 - 9))                      # Q de Dixon: brecha / rango
#@ fin

#@ p11
def grubbs(x):
    n = len(x); G = abs(x - x.mean()).max()/x.std(ddof=1)
    t = np.sqrt(n*(n - 2)*G**2/((n - 1)**2 - n*G**2))
    return G, min(1, 2*n*stats.t.sf(t, n - 2))                  # bilateral

def dixon_r22(x, r=200_000, semilla=1):
    """Q = brecha/rango con los dos extremos (n de 14 a 30). R usa una tabla; aquí el p-valor se simula."""
    def Q(z):
        z = np.sort(z, axis=-1); bajo = (z[..., 2] - z[..., 0])/(z[..., -3] - z[..., 0])
        alto = (z[..., -1] - z[..., -3])/(z[..., -1] - z[..., 2]); m = z.mean(axis=-1)
        return bajo, alto, z[..., -1] - m < m - z[..., 0]       # ¿el sospechoso es el menor?
    bajo, alto, menor = Q(x); q = bajo if menor else alto
    sim = Q(np.random.default_rng(semilla).normal(size=(r, len(x))))[0]
    p = 2*(sim >= q).mean()
    return q, p if p <= 1 else 2 - p

def rosner(x, k, alfa):
    x, n, filas = x.copy(), len(x), []
    for i in range(1, k + 1):
        j = abs(x - x.mean()).argmax(); R = abs(x[j] - x.mean())/x.std(ddof=1)
        t = stats.t.ppf(1 - alfa/(2*(n - i + 1)), n - i - 1)
        filas.append([x[j], R, (n - i)*t/np.sqrt((n - i - 1 + t**2)*(n - i + 1))]); x = np.delete(x, j)
    return pd.DataFrame(filas, columns=["valor", "R", "lambda"]).assign(atipico=lambda f: f["R"] > f["lambda"])

print("Grubbs: G = %.5f  p = %.4f" % grubbs(monto))
print("Dixon:  Q = %.6f  p = %.3f" % dixon_r22(monto[:25]))     # Dixon solo admite n <= 30
print(rosner(monto, k=4, alfa=0.05))
#@ fin

#@ pc20
PC2 = pd.read_excel("../../practicas-calificadas/PC2/PC2.xlsx")
print(PC2.shape)
#@ fin

#@ pc2_1
genero = (PC2["Genero"] == PC2["Genero"].iloc[0]).astype(int)
print("rachas:", 1 + (genero.diff().iloc[1:] != 0).sum())
print("z, p =", runstest_1samp(genero, cutoff=0.5, correction=False))
#@ fin

#@ pc2_2
oferta = 3100 * (1 + 0.12/12) + 100; print(oferta)      # 12 % anual = 1 % mensual, más 100
sueldo = PC2["Sueldo"].to_numpy(float)
print("simetría: p =", simetria(sueldo)[1])             # supuesto para Wilcoxon
V, p = wilcoxon_exacta(sueldo - oferta, "less")
print("exacta: V =", V, " p =", p)
print("normal: p =", stats.wilcoxon(sueldo - oferta, alternative="less", method="asymptotic").pvalue)   # la que usa R con 50 datos
print("IC 94 %:", ic_wilcoxon(sueldo, oferta, 0.94, normal=True))
#@ fin

#@ pc2_3
cap = PC2["Capacitaciones"].to_numpy(); lam = cap.mean(); print(lam)
obs = np.bincount(cap, minlength=10)                            # valores 0 a 9
pr = np.append(stats.poisson.pmf(range(9), lam), stats.poisson.sf(8, lam))   # la última es "9 o más"
grupos = [1, 1, 1, 2, 3, 4, 5, 6, 6, 6]                         # junta clases con pocos esperados
o = pd.Series(obs).groupby(grupos).sum(); e = pd.Series(50*pr).groupby(grupos).sum()
print(pd.DataFrame({"observado": o, "esperado": e.round(2)}).T)   # clases: 0-2, 3, 4, 5, 6, 7+
r = stats.chisquare(o, e, ddof=1)                               # un grado menos por estimar lambda
print("X2 =", r.statistic, " p =", r.pvalue)
#@ fin

#@ pc2_4
puntaje = PC2["Puntaje"].to_numpy(float); print("tasa =", 1/puntaje.mean())
r = stats.cramervonmises(puntaje, stats.expon(0, puntaje.mean()).cdf)   # escala = 1/tasa
print("W =", r.statistic, " p =", r.pvalue)                     # p-valor que asume tasa conocida

def W(z):                                                       # una muestra por fila
    z = np.sort(z, axis=-1); n = z.shape[-1]; u = 1 - np.exp(-z/z.mean(axis=-1, keepdims=True))
    return 1/(12*n) + ((u - (2*np.arange(1, n + 1) - 1)/(2*n))**2).sum(axis=-1)

rng = np.random.default_rng(1)
sim = W(rng.exponential(puntaje.mean(), (10_000, 50)))          # p-valor correcto: simulación
print("simulado: p =", (sim >= W(puntaje)).mean())
#@ fin

#@ pc2_5
print(stats.jarque_bera(PC2["Edad"]))
#@ fin
