## Clase 4 · Varias muestras independientes y relacionadas, en Python
## Mismas claves que clase4.R: construir.py pega cada bloque, con su salida real, debajo del de R.

#@ prep
import numpy as np
import pandas as pd
np.set_printoptions(legacy="1.25", suppress=True)   # que muestre 0.5 y no np.float64(0.5)
from itertools import combinations
from scipy import stats
from statsmodels.stats.contingency_tables import cochrans_q
from statsmodels.stats.multitest import multipletests

Caso4 = pd.read_excel("Caso 4.xlsx")
Caso4.columns = Caso4.columns.str.strip()
print(Caso4["Centro"].value_counts().sort_index())
A, B, C = [Caso4[Caso4["Centro"] == c] for c in "ABC"]

def por_grupo(y, g):
    """Los datos de cada grupo, en una lista."""
    return [v.to_numpy() for _, v in pd.Series(np.asarray(y)).groupby(np.asarray(g))]

def prueba_puntajes(a, g):
    """chi-cuadrado para comparar puntajes a (rangos, normales...) entre grupos: la forma que usan Klotz, Conover y Van der Waerden."""
    a = np.asarray(a, float); x2 = sum(len(v)*(v.mean() - a.mean())**2 for v in por_grupo(a, g))/a.var(ddof=1)
    gl = len(np.unique(g)) - 1
    return x2, gl, stats.chi2.sf(x2, gl)

def comparaciones(a, g, alfa):
    """Diferencias de puntaje medio por pares, con su valor crítico (Conover)."""
    a = np.asarray(a, float); x2, gl, _ = prueba_puntajes(a, g); n, k = len(a), gl + 1
    cm = a.var(ddof=1)*(n - 1 - x2)/(n - k); grupos = dict(zip(np.unique(g), por_grupo(a, g))); filas = []
    for i, j in combinations(grupos, 2):
        dif = grupos[i].mean() - grupos[j].mean(); ee = np.sqrt(cm*(1/len(grupos[i]) + 1/len(grupos[j])))
        filas.append([f"{i} - {j}", dif, stats.t.ppf(1 - alfa/2, n - k)*ee, 2*stats.t.sf(abs(dif)/ee, n - k)])
    return pd.DataFrame(filas, columns=["par", "diferencia", "critico", "p"]).assign(difieren=lambda f: abs(f["diferencia"]) > f["critico"]).round(4)

def puntajes_conover(y, g):
    y = pd.Series(np.asarray(y, float)); return stats.rankdata(abs(y - y.groupby(np.asarray(g)).transform("mean")).round(9))**2   # round: que el redondeo no rompa empates
#@ fin

#@ p1
print(Caso4.groupby("Centro")["Peso1"].mean())
grupos = por_grupo(Caso4["Peso1"], Caso4["Centro"])
for version in ["right", "midrank"]:             # las versiones 1 y 2 de R; scipy recorta el p-valor entre 0.001 y 0.25
    r = stats.anderson_ksamp(grupos, variant=version); print(version, " T.AD =", r.statistic, " p =", r.pvalue)
#@ fin

#@ p2
r = stats.median_test(*grupos, ties="below", correction=False); print("chi2 =", r.statistic, " p =", r.pvalue, " mediana =", r.median)
print(Caso4.groupby("Centro")["Peso1"].describe()[["50%", "count", "min", "max", "25%", "75%"]])
for (i, a), (j, b) in combinations(zip("ABCD", grupos), 2):
    r = stats.median_test(a, b, ties="below", correction=False); print(i, j, " mediana = %.3f  chi2 = %.5f  p = %.4f" % (r.median, r.statistic, r.pvalue))
#@ fin

#@ e_kw
y = np.array([2, 4, 5,  6, 7, 9,  8, 10, 11]); r = stats.rankdata(y)
Rj = r.reshape(3, 3).sum(axis=1); print("X, Y, Z =", Rj)
print(12/(9*10) * (Rj**2/3).sum() - 3*10)
print(stats.kruskal(*y.reshape(3, 3)).statistic)
#@ fin

#@ p3
print(stats.kruskal(*grupos))
R = stats.rankdata(Caso4["Peso1"])
print(pd.Series(R).groupby(Caso4["Centro"]).mean())     # rango medio
print(comparaciones(R, Caso4["Centro"], alfa=0.03))
#@ fin

#@ p4
a = stats.norm.ppf(R/(len(R) + 1))                      # Van der Waerden: puntajes normales (agricolae redondea R/(N+1) a 3 decimales)
print("chi2 = %.5f  gl = %d  p = %.6g" % prueba_puntajes(a, Caso4["Centro"]))
print(pd.Series(a).groupby(Caso4["Centro"]).agg(["mean", "std", "count"]))
print(comparaciones(a, Caso4["Centro"], alfa=0.03))
#@ fin

#@ p5
def jonckheere(grupos, alternativa="increasing"):
    """Grupos en el orden que dice H1. JT: pares en que gana el grupo de la derecha (empate = 1/2)."""
    JT = sum((np.subtract.outer(b, a) > 0).sum() + (np.subtract.outer(b, a) == 0).sum()/2 for a, b in combinations(grupos, 2))
    n = np.array([len(g) for g in grupos]); N = n.sum()
    z = (JT - (N**2 - (n**2).sum())/4)/np.sqrt((N**2*(2*N + 3) - (n**2*(2*n + 3)).sum())/72)
    return JT, stats.norm.sf(z) if alternativa == "increasing" else stats.norm.cdf(z)

print(Caso4.groupby("Centro")["Peso2"].median())
print("JT = %.1f  p = %.4f" % jonckheere(por_grupo(Caso4["Peso2"], Caso4["Centro"])))
#@ fin

#@ p6
print(Caso4.groupby("Centro")["Peso1"].std())
print(stats.levene(*grupos, center="median"))    # Brown-Forsythe (mediana)
print(stats.fligner(*grupos))
#@ fin

#@ p7
print("Klotz:   chi2 = %.3f  gl = %d  p = %.6f" % prueba_puntajes(a**2, Caso4["Centro"]))      # puntajes normales al cuadrado
s = puntajes_conover(Caso4["Peso1"], Caso4["Centro"])                                          # rangos al cuadrado
print("Conover: chi2 = %.3f  gl = %d  p = %.5f" % prueba_puntajes(s, Caso4["Centro"]))
print(comparaciones(s, Caso4["Centro"], alfa=0.03))
#@ fin

#@ p8
def signos_por_pares(m, nombres):
    """Prueba de signos en cada par de columnas, con p-valores ajustados por fdr."""
    pares = list(combinations(range(m.shape[1]), 2)); p = []
    for i, j in pares:
        d = m[:, j] - m[:, i]; p.append(stats.binomtest(int((d > 0).sum()), int((d != 0).sum())).pvalue if (d != 0).any() else 1)
    return {f"{nombres[i]}-{nombres[j]}": round(q, 6) for (i, j), q in zip(pares, multipletests(p, method="fdr_bh")[1])}

m = C[["Colesterol1", "Colesterol2", "Colesterol3"]].to_numpy()
if m.dtype.kind not in "iuf": m = (m == np.unique(m)[1]).astype(int)
r = cochrans_q(m); print("Q =", r.statistic, " gl =", r.df, " p =", r.pvalue)
print("proporciones:", m.mean(axis=0)); print(signos_por_pares(m, [1, 2, 3]))
#@ fin

#@ e_friedman
m = np.array([[5, 7, 9], [6, 5, 8], [4, 6, 7], [5, 8, 9]])     # filas = personas
r = stats.rankdata(m, axis=1); print(r)                        # rangos DENTRO de cada persona
R = r.sum(axis=0); print(R)
print(12/(4*3*4) * (R**2).sum() - 3*4*4)                       # chi-cuadrado de Friedman
print(stats.friedmanchisquare(*m.T).statistic)
#@ fin

#@ p9
def friedman(m, alfa):
    b, k = m.shape; r = stats.rankdata(m, axis=1); Rj = r.sum(axis=0)
    x2, p = stats.friedmanchisquare(*m.T); F = (b - 1)*x2/(b*(k - 1) - x2); gl = (b - 1)*(k - 1)
    t = stats.t.ppf(1 - alfa/2, gl); lsd = t*np.sqrt(2*(b*(r**2).sum() - (Rj**2).sum())/gl)
    print("sumas de rangos:", Rj); print("chi2 =", x2, " p =", p); print("F =", F, " p =", stats.f.sf(F, k - 1, gl))
    print("t =", t, " diferencia mínima =", lsd)
    for i, j in combinations(range(k), 2): print(i + 1, "-", j + 1, abs(Rj[i] - Rj[j]), "DIFIEREN" if abs(Rj[i] - Rj[j]) > lsd else "no difieren")

pesos = A[["Peso1", "Peso2", "Peso3"]].to_numpy()
friedman(pesos, alfa=0.03)
#@ fin

#@ p10
def quade(m):
    b, k = m.shape; q = stats.rankdata(np.ptp(m, axis=1))                   # rango de la amplitud de cada bloque
    s = q[:, None]*(stats.rankdata(m, axis=1) - (k + 1)/2); S = s.sum(axis=0)
    A2, B2 = (s**2).sum(), (S**2).sum()/b; F = (b - 1)*B2/(A2 - B2); gl = (b - 1)*(k - 1)
    print("F =", F, " p =", stats.f.sf(F, k - 1, gl))
    pares = list(combinations(range(k), 2)); ee = np.sqrt(2*b*(A2 - B2)/gl)
    p = [2*stats.t.sf(abs(S[i] - S[j])/ee, gl) for i, j in pares]
    for (i, j), v in zip(pares, multipletests(p, method="holm")[1]): print(i + 1, "-", j + 1, " p (Holm) = %.2g" % v)

quade(pesos)
#@ fin

#@ p11
def page(m):
    """H1: crece de izquierda a derecha."""
    n, k = m.shape; L = (stats.rankdata(m, axis=1).sum(axis=0)*np.arange(1, k + 1)).sum()
    E, V = n*k*(k + 1)**2/4, n*k**2*(k + 1)*(k**2 - 1)/144; z = (L - E)/np.sqrt(V)
    print("L =", L, " E =", E, " Var =", V, " Z =", z, " p =", stats.norm.sf(z))

m = B[["Peso1", "Peso2", "Peso3"]]; print(m.median()); page(m.to_numpy())
print(stats.page_trend_test(m, method="asymptotic"))      # scipy también la trae
#@ fin

#@ p12
estudiantes = np.repeat(np.arange(14), 4)
definicion = np.array([1,3,4,6, 2,3,5,6, 1,2,6,7, 4,5,6,7, 2,5,7,8, 1,4,7,8, 3,4,5,8,
                       1,2,3,8, 3,6,7,8, 1,5,6,8, 2,4,6,8, 1,2,4,5, 2,3,4,7, 1,3,5,7])
puntajes = np.array([3,1,4,2, 4,1,3,2, 2,4,1,3, 2,4,1,3, 4,3,2,1, 1,2,4,3, 1,3,4,2,
                     2,4,1,3, 1,2,3,4, 1,4,2,3, 4,2,1,3, 1,3,2,4, 4,2,1,3, 2,1,4,3])

def durbin(bloque, trat, y, alfa):
    r = pd.Series(y).groupby(bloque).rank(); R = r.groupby(trat).sum()
    b, t, k = len(np.unique(bloque)), len(R), len(y)//len(np.unique(bloque)); rep = len(y)//t
    A2, C2 = (r**2).sum(), b*k*(k + 1)**2/4; x2 = (t - 1)*((R - rep*(k + 1)/2)**2).sum()/(A2 - C2)
    gl = b*k - t - b + 1; q = stats.t.ppf(1 - alfa/2, gl); lsd = q*np.sqrt(2*rep*(A2 - C2)*(1 - x2/(b*(k - 1)))/gl)
    print("sumas de rangos:", R.astype(int).to_dict()); print("Durbin =", x2, " gl =", t - 1, " p =", stats.chi2.sf(x2, t - 1))
    print("t =", q, " gl =", gl, " diferencia mínima =", lsd, " lambda =", rep*(k - 1)/(t - 1))
    print("difieren:", [(int(i), int(j)) for i, j in combinations(R.index, 2) if abs(R[i] - R[j]) > lsd])

durbin(estudiantes, definicion, puntajes, alfa=0.05)
#@ fin

#@ p13
def skillings_mack(m):
    """Friedman que admite datos faltantes (nan). Filas = bloques, columnas = tratamientos."""
    hay = ~np.isnan(m); k = hay.sum(axis=1, keepdims=True)
    r = np.where(hay, stats.rankdata(m, axis=1, nan_policy="omit"), (k + 1)/2)
    A = (np.sqrt(12/(k + 1))*(r - (k + 1)/2)).sum(axis=0)
    V = -(hay.T.astype(float) @ hay); np.fill_diagonal(V, 0); np.fill_diagonal(V, -V.sum(axis=0))
    x2 = A @ np.linalg.pinv(V) @ A; gl = np.linalg.matrix_rank(V)
    return x2, gl, stats.chi2.sf(x2, gl)

print("Skillings-Mack = %.6f  gl = %d  p = %.6f" % skillings_mack(C[["Peso1", "Peso2", "Peso3"]].to_numpy(float)))
#@ fin

#@ pc40
PC4 = pd.read_excel("../../practicas-calificadas/PC4/PC4.xlsx")
print(PC4["Raza"].value_counts().sort_index())
#@ fin

#@ pc4_1
grupos = por_grupo(PC4["Globulos_Blancos10mg"], PC4["Raza"])
for version in ["right", "midrank"]:             # misma forma
    r = stats.anderson_ksamp(grupos, variant=version); print(version, " T.AD =", r.statistic, " p =", r.pvalue)
print(stats.kruskal(*grupos))
#@ fin

#@ pc4_2
tres = PC4[PC4["Raza"].isin(["Beagle", "Labrador", "Gran Danes"])]
print(tres.groupby("Raza")["Peso20mg"].agg(["count", "std"]))
s = puntajes_conover(tres["Peso20mg"], tres["Raza"])
print("Conover: chi2 = %.4f  gl = %d  p = %.5f" % prueba_puntajes(s, tres["Raza"]))
print(comparaciones(s, tres["Raza"], alfa=0.05))
#@ fin

#@ pc4_2mal
# el mismo error del archivo del profesor: comparar fila a fila con la lista repetida, en vez de usar isin
mal = PC4[PC4["Raza"].to_numpy() == np.resize(["Beagle", "Labrador", "Gran Danes"], len(PC4))]
print(mal["Raza"].value_counts().sort_index())
print("Conover: chi2 = %.4f  gl = %d  p = %.4f" % prueba_puntajes(puntajes_conover(mal["Peso20mg"], mal["Raza"]), mal["Raza"]))
#@ fin

#@ pc4_3
orden = ["Gran Danes", "Pastor Aleman", "Labrador", "Beagle", "Chihuahua"]
grupos = [PC4.loc[PC4["Raza"] == r, "Anticuerpos40mg"].to_numpy() for r in orden]
print({r: float(np.median(g)) for r, g in zip(orden, grupos)})
print("JT = %.1f  p = %.5f" % jonckheere(grupos, "decreasing"))
#@ fin

#@ pc4_4
beagle = PC4[PC4["Raza"] == "Beagle"]
temp = beagle[["Temperatura80mg", "Temperatura40mg", "Temperatura20mg", "Temperatura10mg"]]
print(temp.median())                             # de dosis alta a baja: ¿sube la temperatura?
page(temp.to_numpy())                            # H1: crece de izquierda a derecha
#@ fin

#@ pc4_5
gd = PC4[PC4["Raza"] == "Gran Danes"]
M = gd[["Anticuerpos10mg", "Anticuerpos20mg", "Anticuerpos40mg", "Anticuerpos80mg"]].to_numpy()
entre = ((M >= 10) & (M <= 20)).astype(int)      # "inclusive"
print("proporciones:", entre.mean(axis=0))
r = cochrans_q(entre); print("Q =", r.statistic, " gl =", r.df, " p =", r.pvalue)
print(signos_por_pares(entre, [10, 20, 40, 80]))
#@ fin
