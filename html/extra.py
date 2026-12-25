## Material extra, en Python. Mismas claves que extra.R: construir.py pega cada bloque, con su salida real, debajo del de R.
## Cada página muestra "prep" + "prepN" y sus bloques: no usar en una página funciones de otra.

#@ prep
import numpy as np
import pandas as pd
np.set_printoptions(legacy="1.25", suppress=True)   # que muestre 0.5 y no np.float64(0.5)
pd.set_option("display.width", 88, "display.max_columns", None)
from itertools import combinations, permutations, product
from math import comb, factorial
from scipy import stats

# Pruebas exactas que admiten empates (scipy no las trae). Trabajan con el doble de cada rango para tener enteros
def dist_signos(r):
    """P(V = j/2): cada rango es + o - con probabilidad 1/2."""
    dist = np.array([1.0])
    for a in np.rint(2*np.asarray(r)).astype(int): dist = (np.pad(dist, (0, a)) + np.pad(dist, (a, 0)))/2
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

def mann_whitney_exacta(x, y, alternativa="two-sided"):
    m = len(x); r = stats.rankdata(np.r_[x, y]); W = r[:m].sum()
    return W - m*(m + 1)/2, p_exacto(dist_suma(r, m), W, alternativa)

def intervalo(valores, w, dist, conf):
    """Los valores que la prueba no rechaza; w: el estadístico si la mediana (o la diferencia) fuera cada valor."""
    qi, qs = [np.argmax(dist.cumsum() >= q - 1e-12)/2 for q in ((1 - conf)/2, (1 + conf)/2)]
    centro = (np.arange(len(dist))/2*dist).sum(); est = (valores[w > centro].max() + valores[w <= np.ceil(centro)].min())/2
    return {"estimado": est, "desde": valores[w > qs].max() if (w > qs).any() else valores[0], "hasta": valores[w <= qi].min() if (w <= qi).any() else valores[-1]}

def walsh(x):
    """Promedios de todos los pares, incluido cada dato consigo mismo."""
    i, j = np.triu_indices(len(x)); x = np.asarray(x, float); return np.sort((x[i] + x[j])/2)

def ic_mediana(x, mu, conf):
    x = np.asarray(x, float); x = x[x != mu]; v = walsh(x); w = np.array([stats.rankdata(abs(x - m))[x > m].sum() for m in v])
    return intervalo(v, w, dist_signos(stats.rankdata(abs(x - mu))), conf)

def ic_dos(x, y, conf):
    x, y = np.asarray(x, float), np.asarray(y, float); m = len(x); difs = np.sort(np.subtract.outer(x, y).ravel())
    w = np.array([stats.rankdata(np.r_[x - v, y])[:m].sum() for v in difs])
    return intervalo(difs, w, dist_suma(stats.rankdata(np.r_[x, y]), m), conf)

def fisher_rxc(t):
    """Fisher exacta para una tabla de cualquier tamaño: recorre todas las tablas con los mismos márgenes."""
    t = np.asarray(t); t = t if t.shape[0] <= t.shape[1] else t.T
    t = t[:, np.argsort(-t.sum(axis=0))]                             # la columna más grande queda determinada por las demás
    filas = t.sum(axis=1); lf = np.append(0, np.log(np.arange(1, t.sum() + 1)).cumsum())     # lf[k] = log(k!)
    libre = filas[None, :]; lp = np.zeros(1); fila = lambda c: -lf[c].sum(axis=1)
    def reparte(n):
        c = np.array(list(combinations(range(n + len(filas) - 1), len(filas) - 1))).reshape(-1, len(filas) - 1)
        c = np.diff(c, axis=1, prepend=-1, append=n + len(filas) - 1) - 1; return c[(c <= filas).all(axis=1)]
    *medias, ultima = [reparte(n) for n in t.sum(axis=0)[:0:-1]]
    for c in medias:
        libre = (libre[:, None, :] - c[None]).reshape(-1, len(filas)); lp = np.add.outer(lp, fila(c)).ravel()
        ok = (libre >= 0).all(axis=1); libre, lp = libre[ok], lp[ok]
    obs = -lf[t].sum(); total = extremas = 0.0
    for c, l in zip(ultima, fila(ultima)):
        resto = libre - c; ok = (resto >= 0).all(axis=1); q = lp[ok] + l - lf[resto[ok]].sum(axis=1); p = np.exp(q - obs)
        total += p.sum(); extremas += p[p <= 1 + 1e-7].sum()
    return extremas/total
#@ fin

#@ prep1
Caso1 = pd.read_excel("01_datos-categoricos/Caso 1.xlsx"); Caso1.columns = Caso1.columns.str.strip()
tum = Caso1[Caso1["Ciudad"] == "Tumbes"]
tru = Caso1[Caso1["Ciudad"] == "Trujillo"]
#@ fin

#@ prep2
Caso2 = pd.read_excel("02_bondad-de-ajuste-y-aleatoriedad/Caso 2.xlsx"); Caso2.columns = Caso2.columns.str.strip()
#@ fin

#@ prep3
Caso3 = pd.read_excel("03_pareadas-y-dos-independientes/Caso 3.xlsx"); Caso3.columns = Caso3.columns.str.strip()

def P_rachas(r, m, n):                       # m signos de un tipo y n del otro
    k = r // 2
    if r % 2 == 0: return 2*comb(m-1, k-1)*comb(n-1, k-1)/comb(m+n, m)
    return (comb(m-1, k)*comb(n-1, k-1) + comb(m-1, k-1)*comb(n-1, k))/comb(m+n, m)
#@ fin

#@ prep4
Caso4 = pd.read_excel("04_varias-muestras-independientes/Caso 4.xlsx"); Caso4.columns = Caso4.columns.str.strip()

# datos de los problemas E6 y E8
horas = np.array([0.5, 0.7, 1.0, 1.2, 1.7, 2.3, 2.4, 3.1,   1.1, 1.6, 3.7, 4.3, 4.7, 5.6, 6.6, 8.8,
                  0.4, 1.9, 2.4, 2.8, 3.9, 5.4, 11.4, 20.4,  0.9, 2.1, 3.0, 4.7, 6.4, 6.6, 8.5, 10])
grupo = np.repeat(["materno", "antes", "despues", "salina"], 8)
olvido = pd.DataFrame([[3,3,4], [5,1,3], [3,0,3], [2,4,5], [1,0,1], [1,4,3], [2,2,3], [3,1,5], [1,4,1], [1,5,4], [3,3,4], [2,1,3], [0,3,2], [1,1,2], [1,3,0]],
                      columns=["positivo", "neutro", "negativo"])

def por_grupo(y, g):
    return [v.to_numpy() for _, v in pd.Series(np.asarray(y)).groupby(np.asarray(g), sort=False)]

def empates(y):                              # suma de t^3 - t
    t = np.unique(y, return_counts=True)[1]; return (t**3 - t).sum()

def holm(p):
    p = np.asarray(p); o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum(1, np.maximum.accumulate((len(p) - np.arange(len(p)))*p[o])); return q

def dunn(y, g, alfa, orden=None):
    """Comparaciones por pares de Dunn, con corrección por empates."""
    orden = sorted(set(g)) if orden is None else orden; y, g = np.asarray(y), np.asarray(g); r = stats.rankdata(y); N = len(y)
    V = N*(N + 1)/12 - empates(y)/(12*(N - 1)); pares = list(combinations(orden, 2)); m = len(pares)
    dif = np.array([abs(r[g == a].mean() - r[g == b].mean()) for a, b in pares])
    ee = np.array([np.sqrt(V*(1/(g == a).sum() + 1/(g == b).sum())) for a, b in pares]); p = 2*stats.norm.sf(dif/ee)
    return pd.DataFrame({"par": [f"{a}-{b}" for a, b in pares], "dif": dif.round(2), "critico": (stats.norm.isf(alfa/(2*m))*ee).round(2),
                         "p": [f"{v:.3g}" for v in p], "Bonferroni": [f"{v:.3g}" for v in np.minimum(1, m*p)], "Holm": [f"{v:.3g}" for v in holm(p)]})

def nemenyi(m):
    """p-valores de Nemenyi después de Friedman. Filas = bloques."""
    n, k = m.shape; R = m.rank(axis=1).mean(); ee = np.sqrt(k*(k + 1)/(12*n))
    return {f"{a}-{b}": float(stats.studentized_range.sf(abs(R[a] - R[b])/ee, k, np.inf)) for a, b in combinations(m.columns, 2)}
#@ fin

#@ e_spear3
P = np.array(list(permutations([1, 2, 3])))
rs = np.array([np.corrcoef([1, 2, 3], s)[0, 1] for s in P]).round(10)
print(pd.DataFrame(P).assign(sum_d2=((P - [1, 2, 3])**2).sum(axis=1), rs=rs))
print(pd.Series(rs).value_counts(normalize=True).sort_index())
#@ fin

#@ e_spear5
y = [2, 1, 4, 3, 5]                          # los cinco jóvenes de la clase 1
rs = np.array([np.corrcoef(range(5), s)[0, 1] for s in permutations(range(5))])
extremas = abs(rs) >= 0.8 - 1e-9
print("ordenaciones =", len(rs), " observado =", np.corrcoef(range(1, 6), y)[0, 1], " tan extremas =", extremas.sum())
print(extremas.mean())                       # p-valor exacto, bilateral
print(stats.spearmanr(range(5), y).pvalue)   # scipy usa la t aproximada: con 5 datos no coincide con la exacta
#@ fin

#@ p_spear
rx, ry = stats.rankdata(tum["Facebook"]), stats.rankdata(tum["Tlectura"])
rx, ry = (rx - rx.mean())/rx.std(), (ry - ry.mean())/ry.std(); obs = (rx*ry).mean(); print(obs)
rng = np.random.default_rng(1)
sim = rng.permuted(np.tile(ry, (20_000, 1)), axis=1) @ rx / len(rx)
print((abs(sim) >= abs(obs) - 1e-9).mean())  # p-valor por permutación, con los empates incluidos
#@ fin

#@ e_rach
def P_rachas(r, m, n):                       # m signos de un tipo y n del otro
    k = r // 2
    if r % 2 == 0: return 2*comb(m-1, k-1)*comb(n-1, k-1)/comb(m+n, m)
    return (comb(m-1, k)*comb(n-1, k-1) + comb(m-1, k-1)*comb(n-1, k))/comb(m+n, m)

p = {r: P_rachas(r, 4, 6) for r in range(2, 10)}; print({r: round(v, 4) for r, v in p.items()})
print("suma =", sum(p.values()), " esperado =", sum(r*v for r, v in p.items()), " P(4 o menos) =", p[2] + p[3] + p[4])
#@ fin

#@ p_rach
r = np.arange(2, 40)                         # con 19 y 31 puede haber de 2 a 39 rachas
p = np.array([P_rachas(int(k), 19, 31) for k in r])
print("suma =", p.sum(), " P(28 o más) =", p[r >= 28].sum())
print("exacto =", min(1, 2*min(p[r <= 28].sum(), p[r >= 28].sum())))
ee = np.sqrt(((r - 24.56)**2*p).sum())
print("normal =", 2*stats.norm.sf((28 - 24.56)/ee), " normal corregida =", 2*stats.norm.sf((28 - 0.5 - 24.56)/ee))
#@ fin

#@ e_t4
S = np.array(list(product([0, 1], repeat=4)))   # 1: ese rango es positivo
V = S @ [1, 2, 3, 4]                            # suma de rangos positivos
print(pd.DataFrame({"casos": np.bincount(V), "contado": np.bincount(V)/16, "por_convolucion": dist_signos([1, 2, 3, 4])[::2]}))
print("P(V = 10) =", (V == 10).mean())
#@ fin

#@ pot
def pot_signos(n, p, alfa=0.05):             # p = P(dato > mediana propuesta)
    k = stats.binom.ppf(alfa/2, n, 0.5) - 1  # mayor k con P(S <= k) <= alfa/2
    return k, 2*stats.binom.cdf(k, n, 0.5), stats.binom.cdf(k, n, p) + stats.binom.sf(n - k - 1, n, p)

p = stats.norm.cdf(0.5); print(p)            # mediana real 10.5, propuesta 10, desviación 1
print("k = %.0f  alfa real = %.7f  potencia = %.7f" % pot_signos(45, p))
n = np.arange(10, 201); pots = pot_signos(n, p)[2]
print("n para 80 % =", n[np.flatnonzero(pots < 0.80).max() + 1])   # desde aquí ya no baja de 80 %
#@ fin

#@ e_walsh
x = np.array([-1, 2, 3, 5, 8])
w = walsh(x); print(w)
print("promedios =", len(w), " positivos =", (w > 0).sum(), " V =", stats.rankdata(abs(x))[x > 0].sum())
print("HL =", np.median(w), " mediana =", np.median(x), " media =", x.mean())
print("90 %:", ic_mediana(x, 0, 0.90))
#@ fin

#@ p_walsh
monto = Caso2["Monto"].to_numpy(float); w = walsh(monto)
print("promedios =", len(w), " HL =", np.median(w), " mediana =", np.median(monto), " media =", monto.mean())
print("97 %:", ic_mediana(monto, 29, 0.97))   # sin los que valen 29, como hace la prueba
sucio = np.append(monto, 400)                # un cliente con el monto mal digitado
print("limpio:    HL =", np.median(w), " media =", monto.mean())
print("con error: HL =", np.median(walsh(sucio)), " media =", sucio.mean())
#@ fin

#@ e_u
pos = np.array(list(combinations(range(1, 6), 2)))   # dónde caen los 2 datos de Y entre los 5 puestos
suma = pos.sum(axis=1); U = suma - 2*3//2            # U = pares en que gana Y
print(pd.DataFrame(pos, columns=["y1", "y2"]).assign(suma=suma, U=U).T.to_string(header=False))
print("contado =", np.bincount(U)/len(pos)); print("por convolución =", dist_suma([1, 2, 3, 4, 5], 2)[6::2])
#@ fin

#@ e_hl2
A = np.array([3, 5, 8]); B = np.array([6, 9, 10, 12])   # el ejemplo de Mann-Whitney de la clase 3
D = pd.DataFrame(np.subtract.outer(B, A), [f"B={b}" for b in B], [f"A={a}" for a in A]); print(D)
D = D.to_numpy()
print("pares =", D.size, " gana_B =", (D > 0).sum(), " U =", stats.mannwhitneyu(B, A).statistic)
print("HL =", np.median(D), " dif_medianas =", np.median(B) - np.median(A))
#@ fin

#@ p_hl2
fem = Caso3.loc[Caso3["Género"] == "Femenino", "Ingresos"].to_numpy(float)
mas = Caso3.loc[Caso3["Género"] == "Masculino", "Ingresos"].to_numpy(float)
D = np.subtract.outer(fem, mas)
print("pares =", D.size, " HL =", np.median(D), " dif_medianas =", np.median(fem) - np.median(mas))
print("gana_mujer =", (D > 0).mean() + (D == 0).mean()/2)      # U / (n1 n2)
print("96 %:", ic_dos(fem, mas, 0.96))
#@ fin

#@ e_falsas
for g, m in [(3, 3), (4, 6), (5, 10)]:       # grupos y pares; si las comparaciones fueran independientes
    print(g, "grupos:", round(1 - 0.95**m, 3))
#@ fin

#@ p_dunn
print(stats.kruskal(*por_grupo(Caso4["Peso1"], Caso4["Centro"])).pvalue)
print(dunn(Caso4["Peso1"], Caso4["Centro"], alfa=0.03))
#@ fin

#@ p_ratas
print(stats.kruskal(*por_grupo(horas, grupo)))
print(dunn(horas, grupo, alfa=0.05))
#@ fin

#@ p_fri
A = Caso4.loc[Caso4["Centro"] == "A", ["Peso1", "Peso2", "Peso3"]]; n, k = A.shape
R = A.rank(axis=1).sum(); print(R)
print(stats.friedmanchisquare(*A.to_numpy().T).pvalue)
alfa = 0.03; m = k*(k - 1)/2
print("crítico =", stats.norm.isf(alfa/(2*m))*np.sqrt(n*k*(k + 1)/6))
print("d12 =", abs(R.iloc[0] - R.iloc[1]), " d13 =", abs(R.iloc[0] - R.iloc[2]), " d23 =", abs(R.iloc[1] - R.iloc[2]))
print("Nemenyi:", nemenyi(A))
#@ fin

#@ p_mem
print(olvido.rank(axis=1).sum())
print(stats.friedmanchisquare(*olvido.to_numpy().T))
print(stats.chi2.ppf(0.95, 2))
#@ fin

#@ l1_multi
o = np.array([5, 1, 0]); n = o.sum(); p = np.repeat(1/3, 3)
R = np.array([v for v in product(range(n + 1), repeat=3) if sum(v) == n])      # todos los resultados posibles
pr = stats.multinomial.pmf(R, n, p); x2 = lambda v: ((v - n*p)**2/(n*p)).sum(axis=-1)
print("resultados =", len(R), " suma =", pr.sum(), " X2 =", x2(o))
print("exacto =", pr[x2(R) >= x2(o) - 1e-9].sum(), " aproximado =", stats.chi2.sf(x2(o), 2))
#@ fin

#@ l1_empates
rx, ry = stats.rankdata(tum["Facebook"]), stats.rankdata(tum["Tlectura"]); n = len(rx); d2 = ((rx - ry)**2).sum(); M = n*(n**2 - 1)
def b(v): t = np.unique(v, return_counts=True)[1]; return (t**3 - t).sum()/12          # corrección por empates
print("pearson en rangos =", np.corrcoef(rx, ry)[0, 1], " corta =", 1 - 6*d2/M)
print("corregida =", (M - 6*d2 - 6*(b(rx) + b(ry)))/np.sqrt((M - 12*b(rx))*(M - 12*b(ry))))
def b2(v): t = np.unique(v, return_counts=True)[1]; return ((t - 1)**2*t).sum()/12     # como está impresa en Corzo
print("impresa =", (M - 6*d2 - 6*(b2(rx) - b2(ry)))/np.sqrt((M - 12*b2(rx))*(M - 12*b2(ry))))
#@ fin

#@ l1_mcnemar
antes   = np.array([1,1,1,1,0,0,1,0,1,0,1,0,0,1,1,0,1,0,0,1])     # 1 = dolor alto
despues = np.array([1,0,1,0,0,0,1,0,0,1,1,0,0,0,0,1,1,1,0,0])
t = pd.crosstab(antes, despues, rownames=["antes"], colnames=["despues"]); print(t)
print("baja el dolor:", stats.binom.cdf(3, 9, 0.5), " bilateral:", stats.binomtest(3, 9).pvalue)
b_, c_ = t.loc[0, 1], t.loc[1, 0]
print(stats.chi2.sf((abs(b_ - c_) - 1)**2/(b_ + c_), 1))           # chi-cuadrado con corrección
#@ fin

#@ l1_indep
alcohol = pd.DataFrame([[7, 1, 33, 1], [10, 12, 55, 2], [2, 1, 9, 0], [1, 1, 6, 0]],
                       ["primaria", "secundaria", "tecnica", "universitaria"], ["riesgo", "exceso", "ninguno", "dependencia"])
r = stats.chi2_contingency(alcohol)
print("X2 =", r.statistic, " gl =", r.dof, " p =", r.pvalue, " esperados bajo 5 =", (r.expected_freq < 5).sum())
print("Fisher: p =", fisher_rxc(alcohol))
print("V =", np.sqrt(r.statistic/(alcohol.to_numpy().sum()*3)))
junta = pd.DataFrame({"algun_problema": alcohol.drop(columns="ninguno").sum(axis=1), "ninguno": alcohol["ninguno"]})
junta = junta.groupby(["primaria", "secundaria", "superior", "superior"]).sum(); print(junta)
r = stats.chi2_contingency(junta); print("X2 =", r.statistic, " gl =", r.dof, " p =", r.pvalue, " esperado mínimo =", r.expected_freq.min())
#@ fin

#@ l1_homog
audit = np.array([[13, 13, 9], [9, 10, 10], [76, 75, 80], [2, 2, 1]])   # filas: riesgo, exceso, ninguno, dependencia; columnas: afro, blancos, indígenas
r = stats.chi2_contingency(audit)
print("X2 =", r.statistic, " p =", r.pvalue, " esperados bajo 5 =", (r.expected_freq < 5).sum(), " de", audit.size)
junta = np.vstack([audit[0] + audit[3], audit[1:3]])                    # riesgo y dependencia, juntos
r = stats.chi2_contingency(junta); print("X2 =", r.statistic, " p =", r.pvalue)
print("Fisher: p =", fisher_rxc(audit))
#@ fin

#@ l1_kendall
e1 = np.array([83,78,79,81,68,79,89,90,83,91,86,89,77])
e2 = np.array([85,76,89,78,90,77,69,77,85,89,82,78,77])
i, j = np.triu_indices(13, 1); s = np.sign(e1[i] - e1[j])*np.sign(e2[i] - e2[j])
print("pares =", len(s), " concordantes =", (s > 0).sum(), " discordantes =", (s < 0).sum(), " empatados =", (s == 0).sum())
cuenta = lambda v: np.unique(v, return_counts=True)[1]; emp = lambda v: (cuenta(v)*(cuenta(v) - 1)/2).sum()
print("tau_b =", s.sum()/np.sqrt((78 - emp(e1))*(78 - emp(e2))), " scipy =", stats.kendalltau(e1, e2).statistic)

n = 13; f = lambda v, g: g(cuenta(v)).sum()                             # varianza de C - D con empates
v0 = n*(n-1)*(2*n+5) - f(e1, lambda t: t*(t-1)*(2*t+5)) - f(e2, lambda t: t*(t-1)*(2*t+5))
v1 = f(e1, lambda t: t*(t-1))*f(e2, lambda t: t*(t-1))/(2*n*(n-1))
v2 = f(e1, lambda t: t*(t-1)*(t-2))*f(e2, lambda t: t*(t-1)*(t-2))/(9*n*(n-1)*(n-2))
print("p con corrección por continuidad =", 2*stats.norm.sf((abs(s.sum()) - 1)/np.sqrt(v0/18 + v1 + v2)))
#@ fin

#@ l1_spear
IME = np.array([0.893,0.904,0.884,0.912,0.897,0.904,0.937,0.918,0.906,0.945,0.916,0.916,0.870,0.911,0.914,0.887,0.907,0.890,0.877,0.854,0.859,0.866,0.882])
NBI = np.array([18.2,17.5,7.7,32.7,26.7,16.0,26.9,24.9,34.0,71.3,43.0,20.1,22.2,32.9,36.9,22.8,27.4,17.0,17.8,12.7,37.6,22.5,12.7])
r = stats.spearmanr(IME, NBI); n = len(IME)
print("rho =", r.statistic, " S =", (n**3 - n)*(1 - r.statistic)/6, " p =", r.pvalue)
sin = np.arange(n) != NBI.argmax()                                      # sin la ciudad con NBI = 71.3
for nombre, x, y in [("todas", IME, NBI), ("sin_extrema", IME[sin], NBI[sin])]:
    print(nombre, " Spearman =", stats.spearmanr(x, y).statistic.round(3), " Pearson =", stats.pearsonr(x, y).statistic.round(3))
print(stats.spearmanr(IME[sin], NBI[sin]).pvalue)
#@ fin

#@ l2_updown
rng = np.random.default_rng(1); n = 51
s = (np.diff(rng.random((10_000, n)), axis=1) < 0).astype(int)          # series al azar, dicotomizadas con "bajó / no bajó"
n1 = s.sum(axis=1); n2 = s.shape[1] - n1; R = 1 + (np.diff(s, axis=1) != 0).sum(axis=1)
E = 1 + 2*n1*n2/(n1 + n2); V = 2*n1*n2*(2*n1*n2 - n1 - n2)/((n1 + n2)**2*(n1 + n2 - 1))
print("rachas medias =", R.mean())
print("rechazos, mal  =", (abs(R - E)/np.sqrt(V) > 1.96).mean())        # con alfa = 0.05
print("rechazos, bien =", (abs(R - (2*n - 1)/3)/np.sqrt((16*n - 29)/90) > 1.96).mean())
#@ fin

#@ l2_tend
P = np.array(list(permutations([1, 2, 3, 4]))); D = ((P - [1, 2, 3, 4])**2).sum(axis=1)
t = pd.Series(D).value_counts().sort_index()
print(pd.DataFrame({"casos": t, "acumulado": (t.cumsum()/24).round(3)}))
r = stats.rankdata(Caso2["Concurrencia"]); n = len(r); i = np.arange(1, n + 1)
print("D =", ((r - i)**2).sum(), " esperado =", (n**3 - n)/6, " rs =", np.corrcoef(r, i)[0, 1])
print(stats.spearmanr(i, r).pvalue)
#@ fin

#@ l2_empates
d = np.array([-2.1, -1.2, -0.5, 1.2, 2.2]); r = stats.rankdata(abs(d)); print(r)
V = np.array(list(product([0, 1], repeat=5))) @ r                       # cada rango es + o -: 2^5 casos
print("V =", r[d > 0].sum(), " casos =", len(V), " P(7.5 o más) =", (V >= 7.5).mean())
print(wilcoxon_exacta(d, "greater")[1])
print(np.mean([sum(c) >= 7.5 for c in combinations(r, 2)]))             # lo que calcula el libro: siempre 2 positivos
#@ fin

#@ l2_lillie
rng = np.random.default_rng(1); i = np.arange(1, 207)
z = np.sort(rng.normal(size=(4000, 206)), axis=1)
F0 = stats.norm.cdf((z - z.mean(axis=1, keepdims=True))/z.std(axis=1, ddof=1, keepdims=True))
D = np.maximum(i/206 - F0, F0 - (i - 1)/206).max(axis=1)
print("KS del libro = 0.7798  Lilliefors simulado =", (D >= 0.045054).mean(), " Shapiro del libro = 0.0002594")
#@ fin

#@ l2_gas
g = np.array([11.5, 11.8, 12.0, 12.4, 12.5, 12.6, 12.8, 12.9, 13.0, 13.2]); n = len(g)
F0 = stats.norm.cdf(g, 12, 1); i = np.arange(1, n + 1)
print(pd.DataFrame({"x": g, "F0": F0, "despues": abs(i/n - F0), "antes": abs(F0 - (i - 1)/n)}).round(4))
print(stats.kstest(g, stats.norm(12, 1).cdf))
#@ fin

#@ l2_palomas
ang = np.array([6,7,9,17,18,18,22,28,32,35,36,42,42,42,48,48,51,52,53,55,56,57,58,63,72,83,91,97])
S = int((ang > 90).sum()); print("n =", len(ang), " S =", S)
print(stats.binomtest(S, len(ang), alternative="less").pvalue)
print(np.median(ang))
for k in (8, 9): print("k =", k, " IC [", ang[k], ",", ang[27 - k], "]  confianza", round(1 - 2*stats.binom.cdf(k, 28, 0.5), 3))
#@ fin

#@ l2_lab
efe = np.array([0.41, 0.68, 0.52, 0.82, 0.45, 0.78, 0.96, 0.91, 0.75])
print("sobre 0.9 =", (efe > 0.9).sum(), " n =", len(efe), " mediana =", np.median(efe))
print(stats.binomtest(2, 9).pvalue)
#@ fin

#@ l2_ves
VES = np.array([80,78,78,77,76,76,88,89,89,90,95,65,60,60,56,56,50,45], float)
print("V = %.1f  p = %.5f" % wilcoxon_exacta(VES - 80), " 95 %:", ic_mediana(VES, 80, 0.95))
d = VES[VES != 80] - 80; n = len(d); t = np.unique(abs(d), return_counts=True)[1]
v = n*(n + 1)*(2*n + 1)/24 - (t*(t**2 - 1)).sum()/48                   # varianza corregida por empates
print("sin corregir =", n*(n + 1)*(2*n + 1)/24, " corregida =", v, " p =", 2*stats.norm.sf(abs(40.5 - n*(n + 1)/4)/np.sqrt(v)))
print("signos: quitando el cero =", stats.binomtest(5, 17).pvalue, " cero en contra de rechazar =", stats.binomtest(6, 18).pvalue)
#@ fin

#@ l2_talla
O = np.array([25, 31, 42, 47, 12])                                     # hasta 70, 80, 90, 100 y más
E = 157*np.diff(np.r_[0, stats.norm.cdf([70, 80, 90, 100], 84.4293, 11.70881), 1])
print(pd.DataFrame([O, E, (O - E)**2/E], index=["observado", "esperado", "aporte"]).round(2))
X2 = ((O - E)**2/E).sum()
print("X2 =", X2, " p con 2 gl =", stats.chi2.sf(X2, 2), " p con 4 gl =", stats.chi2.sf(X2, 4))
#@ fin

#@ l2_ejer
a, b, lam = 2, 10, 0.5
print("uniforme:", stats.uniform.ppf(0.5, a, b - a), (a + b)/2, " exponencial:", stats.expon.ppf(0.5, scale=1/lam), np.log(2)/lam)
p = dist_signos(range(1, 11))[::2]; V = np.arange(56); m = (V*p).sum() # n = 10
print("E:", m, 10*11/4, " Var:", ((V - m)**2*p).sum(), 10*11*21/24)
#@ fin

#@ l3_exacta
antes = np.array([18, 19, 11, 3, 5, 3]); despues = np.array([10, 16, 7, 4, 7, 2])      # hipnosis (Rincón, cap. 2)
manana = np.array([201, 182, 191, 188, 188, 174]); noche = np.array([203, 178, 186, 183, 181, 165])   # tallas (cap. 3)
d = manana - noche; print(d); print(stats.rankdata(abs(d)))
print("exacta =", wilcoxon_exacta(d)[1])
print("normal =", stats.wilcoxon(d, method="asymptotic").pvalue, " normal corregida =", stats.wilcoxon(d, method="asymptotic", correction=True).pvalue)
print("mínimo posible =", 2/2**6)
#@ fin

#@ l3_empates
r = stats.rankdata([2.1, 1.2, 0.5, 1.2, 2.2])                          # 3 datos de X y luego 2 de Y
W = np.array([sum(c) for c in combinations(r, 2)])                     # suma de rangos de Y en los 10 repartos
print(pd.Series(W).value_counts(normalize=True).sort_index().to_dict())
print("W =", r[3:].sum(), " P(7.5 o más) =", (W >= 7.5).mean())
m, n, N = 3, 2, 5; t = np.unique(r, return_counts=True)[1]
print("sin corregir =", m*n*(N + 1)/12, " corregida =", m*n*(N + 1)/12 - m*n*(t**3 - t).sum()/(12*N*(N - 1)), " real =", W.var())
#@ fin

#@ l3_mood
A = [2, 9, 12]; B = [5, 6, 7, 8]; m, n, N = 3, 4, 7
a = (stats.rankdata(A + B) - (N + 1)/2)**2; print(a)                   # distancia al rango central, al cuadrado
M = a[:3].sum(); todos = np.array([sum(c) for c in combinations(a, 3)])
print("M =", M, " E =", m*(N**2 - 1)/12, " V =", m*n*(N + 1)*(N**2 - 4)/180, " exacta =", (todos >= M).mean())
print("E contada =", todos.mean(), " V contada =", todos.var())
print(stats.mood(A, B, alternative="greater"))
#@ fin

#@ l3_ratones
enr = np.array([689,663,653,740,699,690,685,718,742,651,687,679])      # corteza, ambiente enriquecido
emp = np.array([657,646,642,650,698,621,647,689,652,661,612,678])      # hermano en ambiente pobre
d = enr - emp; print(d)
print("V = %.0f  p = %.6f" % wilcoxon_exacta(d, "greater"))
w = walsh(d); k = 14
print("HL =", np.median(w), " desde =", w[k], " hasta =", w[len(w) - k - 1], " confianza =", 1 - 2*dist_signos(range(1, 13))[::2][:k + 1].sum())
print("signos =", stats.binomtest(11, 12, alternative="greater").pvalue, " t =", stats.ttest_1samp(d, 0, alternative="greater").pvalue)
#@ fin

#@ l3_hipnosis
d = antes - despues; print(d)
print("signos =", stats.binomtest(4, 6, alternative="greater").pvalue, " wilcoxon =", wilcoxon_exacta(d, "greater")[1])
#@ fin

#@ l3_notas
trad = np.array([68, 69, 72, 78, 79, 80, 84]); nuevo = np.array([60, 64, 68, 70, 72, 73])
D = np.subtract.outer(trad, nuevo)
print("W = %.0f  p = %.4f" % mann_whitney_exacta(trad, nuevo), " 95 %:", ic_dos(trad, nuevo, 0.95))
print("gana tradicional =", (D > 0).mean() + (D == 0).mean()/2)
#@ fin

#@ l3_estudio
hom = np.array([5.6, 4.8, 5.7, 7.0, 5.4, 3.4, 5.4, 8.0, 3.4, 4.7, 4.8, 5.0])
muj = np.array([6.5, 7.8, 7.5, 8.1, 7.9, 8.1, 6.5, 8.0, 4.3, 5.6, 7.1])
h = np.r_[hom, muj]; g = np.repeat([0, 1], [12, 11])                   # 0 = hombre, 1 = mujer
cuenta = lambda primero: 1 + (np.diff(g[np.lexsort((g != primero, h))]) != 0).sum()      # a quién se pone primero en un empate
print("rachas: hombres primero =", cuenta(0), " mujeres primero =", cuenta(1))

def ks_exacta(x, y):
    """Kolmogorov-Smirnov de dos muestras, exacta aunque haya empates: cuenta los órdenes con distancia menor que D."""
    x, y = np.sort(x), np.sort(y); m, n = len(x), len(y); z = np.sort(np.r_[x, y])
    D = abs(np.searchsorted(x, z, "right")/m - np.searchsorted(y, z, "right")/n).max()
    corte = np.r_[True, z[1:] != z[:-1], True]                         # solo se mira al terminar cada grupo de empates
    f = [[0]*(n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if not (corte[i + j] and abs(i/m - j/n) >= D - 1e-9):
                f[i][j] = 1 if i + j == 0 else (f[i - 1][j] if i else 0) + (f[i][j - 1] if j else 0)
    return D, 1 - f[m][n]/comb(m + n, m)

print("p: rachas =", sum(P_rachas(r, 12, 11) for r in range(2, 11)), " KS =", ks_exacta(hom, muj)[1], " Mann-Whitney =", mann_whitney_exacta(hom, muj)[1])
print("medianas: H =", np.median(hom), " M =", np.median(muj), " HL =", np.median(np.subtract.outer(muj, hom)))
#@ fin

#@ l3_salk
sube = pd.DataFrame({"latido": [71, 31], "sin_latido": [37, 75]}, index=["sube", "no sube"]); print(sube)
print(stats.fisher_exact(sube, alternative="greater").pvalue)
#@ fin

#@ l3_ejer
m, n = 4, 3; N = m + n
W = np.array([sum(c) for c in combinations(range(1, N + 1), n)])
print("E:", W.mean(), n*(N + 1)/2, " Var:", W.var(), m*n*(N + 1)/12)
#@ fin

#@ l4_empH
r = stats.rankdata(horas); N = len(horas); grupos = por_grupo(r, grupo)
H = 12/(N*(N + 1))*sum(v.sum()**2/len(v) for v in grupos) - 3*(N + 1); fac = 1 - empates(horas)/(N**3 - N)
print("H =", H, " factor =", fac, " corregida =", H/fac, " scipy =", stats.kruskal(*por_grupo(horas, grupo)).statistic)
m = olvido.to_numpy(); n, k = m.shape; R = stats.rankdata(m, axis=1).sum(axis=0)
Q = 12/(n*k*(k + 1))*(R**2).sum() - 3*n*(k + 1); fF = 1 - sum(empates(f) for f in m)/(n*k*(k**2 - 1))
print("Q =", Q, " factor =", fF, " corregida =", Q/fF, " scipy =", stats.friedmanchisquare(*m.T).statistic)
#@ fin

#@ l4_jt
def U(x, y): return (np.subtract.outer(np.array(y), np.array(x)) > 0).sum()      # veces que gana el grupo de la derecha
def JT(a, b, c): return U(a, b) + U(a, c) + U(b, c)
A, B, C = [1, 3, 4], [2, 6], [5, 7, 8]; J = JT(A, B, C); print("AB =", U(A, B), " AC =", U(A, C), " BC =", U(B, C), " J =", J)
n = np.array([3, 2, 3]); N = n.sum(); E, V = (N**2 - (n**2).sum())/4, (N**2*(2*N + 3) - (n**2*(2*n + 3)).sum())/72; print("E =", E, " V =", V)
todos = []
for a in combinations(range(1, 9), 3):                                           # los 560 repartos
    r = sorted(set(range(1, 9)) - set(a)); todos += [JT(a, b, sorted(set(r) - set(b))) for b in combinations(r, 2)]
todos = np.array(todos)
print("casos =", len(todos), " E contada =", todos.mean(), " V contada =", todos.var(), " exacta =", (todos >= J).mean(), " normal =", stats.norm.sf((J - E)/np.sqrt(V)))
#@ fin

#@ l4_estres
estres = {"medicos": [82,72,88,75,95,80,75,86,84], "economistas": [60,50,66,75,80,66,70,75], "ingenieros": [45,56,68,64,70,65,48,49,50],
          "arquitectos": [45,35,45,26,30,45,46,39], "abogados": [22,10,25,35,26,29,16,48,22,19]}
y = np.concatenate(list(estres.values())); g = np.repeat(list(estres), [len(v) for v in estres.values()])
M = np.median(y); print("mediana =", M, " iguales a M =", (y == M).sum())
tab = pd.crosstab(y > M, g)[list(estres)]; print(tab)
r = stats.chi2_contingency(tab); print("esperado mínimo =", r.expected_freq.min())
print("p: chi2 =", r.pvalue, " Fisher =", fisher_rxc(tab), " Kruskal-Wallis =", stats.kruskal(*estres.values()).pvalue)
print(dunn(y, g, 0.05, orden=list(estres))[["par", "dif", "Holm"]])
#@ fin

#@ l4_ves
salud = {"indigenas": [78,79,89,79,81,83,95], "gitanos": [67,78,78,79,80], "afro": [95,99,89,87,90,92], "otros": [78,80,81,78,67,70,71,73]}
y = np.concatenate(list(salud.values())); g = np.repeat(list(salud), [len(v) for v in salud.values()]); r = stats.rankdata(y)
print(pd.DataFrame({k: [np.median(y[g == k]), r[g == k].mean()] for k in salud}, index=["mediana", "rango_medio"]).round(1))
print(stats.kruskal(*salud.values()))
print(dunn(y, g, 0.05, orden=list(salud)))
#@ fin

#@ l4_notas
notas = pd.DataFrame({"basica": [98,95,76,95,83,99,82,75,88], "fisiologia": [95,71,80,81,77,70,80,72,81], "anatomia": [77,79,91,84,80,93,87,81,83]})
print(notas.rank(axis=1).sum())
print(stats.friedmanchisquare(*notas.to_numpy().T))
print("Nemenyi:", nemenyi(notas))
#@ fin

#@ l4_cochran
resp = np.array([[0,0,0,1,0,1,1,1,0,0,0,1], [1,1,1,1,0,1,1,1,0,1,1,1], [1,1,0,0,0,1,1,0,1,0,1,1]]).T       # columnas T1, T2, T3
Cj, Ri, N, k = resp.sum(axis=0), resp.sum(axis=1), resp.sum(), 3; print(Cj)
Q = (k - 1)*(k*(Cj**2).sum() - N**2)/(k*N - (Ri**2).sum()); print("Q =", Q, " p =", stats.chi2.sf(Q, k - 1))
util = resp[(Ri > 0) & (Ri < k)]; print(len(util))                     # solo informan quienes no responden igual en todo
raro = (util.sum(axis=1) == 1).astype(int)                             # el valor que aparece una sola vez en la fila
pos = np.array(list(product(range(3), repeat=len(util))))              # 3^8 formas de reordenar las filas
C = np.stack([np.where(pos == j, raro, 1 - raro).sum(axis=1) for j in range(3)], axis=1)
print("casos =", len(C), " p exacto =", ((C**2).sum(axis=1) >= (util.sum(axis=0)**2).sum()).mean())
#@ fin

#@ l4_ejer
R = np.array([v.sum() for v in por_grupo(stats.rankdata(horas), grupo)]); n, N = 8, 32
print("forma 1 =", 12/(N*(N + 1))*((R - n*(N + 1)/2)**2/n).sum(), " forma 2 =", 12/(N*(N + 1))*(R**2/n).sum() - 3*(N + 1))
print("%.6e" % (factorial(32)//factorial(8)**4))                       # repartos posibles de 32 ratas en 4 grupos de 8
#@ fin

#@ e_coef
x = np.array([1, 1, 2, 2, 3])                # deporte: 1 poco, 2 medio, 3 mucho
y = np.array([1, 2, 2, 3, 3])                # adicción: 1 baja, 2 media, 3 alta
i, j = np.triu_indices(5, 1); s = (x[i] - x[j])*(y[i] - y[j])      # un valor por par de personas
C, D = (s > 0).sum(), (s < 0).sum(); print("concordantes =", C, " discordantes =", D, " empatados =", (s == 0).sum())
#@ fin

#@ e_coef2
n, m = len(x), 3                             # m: el menor entre filas y columnas de la tabla
print("gamma =", (C - D)/(C + D), " tau_b =", stats.kendalltau(x, y).statistic, " tau_c =", 2*m*(C - D)/(n**2*(m - 1)))
print("scipy: tau_c =", stats.kendalltau(x, y, variant="c").statistic)
#@ fin

#@ p_coef
dep = tru["deporte"].map({"poco": 0, "medio": 1, "mucho": 2}).to_numpy()       # el orden hay que decirlo
adi = tru["Adición1"].map({"baja": 0, "media": 1, "alta": 2}).to_numpy()
tab = pd.crosstab(dep, adi).to_numpy(); print(tab)     # filas: poco, medio, mucho; columnas: baja, media, alta

def ordinales(t, conf=0.95):
    """gamma, tau-b y tau-c con su intervalo (error estándar asintótico)."""
    n = t.sum(); F, K = t.shape; m = min(F, K); C = np.zeros(t.shape); D = np.zeros(t.shape)
    for i, j in np.ndindex(t.shape):
        C[i, j] = t[:i, :j].sum() + t[i+1:, j+1:].sum(); D[i, j] = t[:i, j+1:].sum() + t[i+1:, :j].sum()
    P, Q = (t*C).sum(), (t*D).sum(); wr, wc = n**2 - (t.sum(axis=1)**2).sum(), n**2 - (t.sum(axis=0)**2).sum(); w = np.sqrt(wr*wc)
    tb = (P - Q)/w; v = t.sum(axis=1)[:, None]*wc + t.sum(axis=0)[None, :]*wr
    ee = {"gamma": 4/(P + Q)**2*np.sqrt((t*(Q*C - P*D)**2).sum()),
          "tau_b": np.sqrt((t*(2*w*(C - D) + tb*v)**2).sum() - n**3*tb**2*(wr + wc)**2)/w**2,
          "tau_c": 2*m/((m - 1)*n**2)*np.sqrt((t*(C - D)**2).sum() - (P - Q)**2/n)}
    est = {"gamma": (P - Q)/(P + Q), "tau_b": tb, "tau_c": m*(P - Q)/(n**2*(m - 1))}; z = stats.norm.isf((1 - conf)/2)
    return pd.DataFrame({k: [est[k], est[k] - z*ee[k], est[k] + z*ee[k]] for k in est}, index=["estimado", "desde", "hasta"]).T.round(3)

print(ordinales(tab))
print(stats.kendalltau(dep, adi).pvalue)
#@ fin

#@ p_tschu
tab2 = pd.crosstab(tru["Género"], tru["Película"]); f, k = tab2.shape; print(f, k)
X2 = stats.chi2_contingency(tab2, correction=False).statistic; n = tab2.to_numpy().sum()
print("V =", np.sqrt(X2/(n*min(f - 1, k - 1))), " T =", np.sqrt(X2/(n*np.sqrt((f - 1)*(k - 1)))))
print(stats.contingency.association(tab2, method="tschuprow"))
print((min(f - 1, k - 1)/max(f - 1, k - 1))**(1/4))                    # lo máximo que puede valer T aquí
#@ fin

#@ p_parcial
def parcial(metodo):
    r = tum[["Facebook", "Tlectura", "Tcaminata"]].corr(method=metodo).to_numpy(); xy, xz, yz = r[0, 1], r[0, 2], r[1, 2]
    return np.array([xy, xz, yz, (xy - xz*yz)/np.sqrt((1 - xz**2)*(1 - yz**2))])

rs, tau = parcial("spearman"), parcial("kendall")
print(pd.DataFrame([rs, tau], ["spearman", "kendall"], ["xy", "xz", "yz", "parcial"]).round(4))
N, g = len(tum), 1                                                     # g: variables que se controlan
t = rs[3]*np.sqrt((N - 2 - g)/(1 - rs[3]**2)); z = tau[3]/np.sqrt(2*(2*(N - g) + 5)/(9*(N - g)*(N - g - 1)))
print("t =", t, " p spearman =", 2*stats.t.sf(abs(t), N - 2 - g), " z =", z, " p kendall =", 2*stats.norm.sf(abs(z)))
#@ fin

#@ p_parcial2
# lo mismo con residuos: a los rangos de X e Y se les quita lo que explica Z
R = tum[["Facebook", "Tlectura", "Tcaminata"]].rank()
residuo = lambda v: v - np.polyval(np.polyfit(R["Tcaminata"], v, 1), R["Tcaminata"])
print(np.corrcoef(residuo(R["Facebook"]), residuo(R["Tlectura"]))[0, 1])
#@ fin

#@ e_pitman
from scipy.integrate import quad
dens = {"normal": (stats.norm.pdf, 40), "uniforme": (lambda x: 0.5*(abs(x) <= 1), 1), "logistica": (stats.logistic.pdf, 100),
        "t5": (stats.t(5).pdf, np.inf), "laplace": (stats.laplace.pdf, 50)}
filas = {}
for k, (f, lim) in dens.items():
    I = lambda h: 2*quad(h, 0, lim, epsrel=1e-9, limit=200)[0]         # son simétricas
    s2 = I(lambda x: x**2*f(x)); filas[k] = [4*s2*f(0)**2, 12*s2*I(lambda x: f(x)**2)**2]
print(pd.DataFrame(filas, index=["signos", "wilcoxon"]).T.round(3))
#@ fin

#@ p_pitman
rng = np.random.default_rng(2026)
def rechaza(n, prueba, azar): return (prueba(azar(size=(4000, n)) + 0.3) < 0.05).mean()
t_ = lambda x: stats.ttest_1samp(x, 0, axis=1).pvalue
w_ = lambda x: stats.wilcoxon(x, axis=1, method="asymptotic", correction=True).pvalue
print(pd.DataFrame({k: [rechaza(100, t_, f), rechaza(100, w_, f), rechaza(105, w_, f)] for k, f in [("normal", rng.normal), ("laplace", rng.laplace)]},
                   index=["t_100", "wilcoxon_100", "wilcoxon_105"]).T.round(3))
#@ fin

#@ e_lepage
r = stats.rankdata([1, 6, 3, 4, 5]); N = 5                             # X = 1, 6 en los extremos; Y = 3, 4, 5 al centro
print("rango      ", r); print("puntaje_AB ", np.minimum(r, N + 1 - r))
#@ fin

#@ p_lepage
def lepage(x, y):
    m, N = len(x), len(x) + len(y); r = stats.rankdata(np.r_[x, y])
    estandar = lambda a: (a[:m].sum() - m*a.mean())/np.sqrt(m*(N - m)/(N*(N - 1))*((a - a.mean())**2).sum())
    W, AB = estandar(r), estandar(np.minimum(r, N + 1 - r)); L = W**2 + AB**2
    return W, AB, L, stats.chi2.sf(L, 2)

mas = Caso3.loc[Caso3["Género"] == "Masculino", "Ingresos"].to_numpy(); fem = Caso3.loc[Caso3["Género"] == "Femenino", "Ingresos"].to_numpy()
print("hombres =", len(mas), " mujeres =", len(fem))
print("W = %.4f  AB = %.4f  L = %.4f  p = %.4f" % lepage(mas, fem))
#@ fin

#@ p_lepage2
rng = np.random.default_rng(2026); todo = np.r_[mas, fem]; obs = lepage(mas, fem)[2]; azar = []
for _ in range(10_000):
    z = rng.permutation(todo); azar.append(lepage(z[:len(mas)], z[len(mas):])[2])
print((np.sum(np.array(azar) >= obs - 1e-9) + 1)/10_001)               # p-valor por permutación
#@ fin
