## Más allá del curso, en Python. Mismas claves que masalla.R: construir.py pega cada bloque, con su salida real, debajo del de R.

#@ prep
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
np.set_printoptions(legacy="1.25", suppress=True)   # que muestre 0.5 y no np.float64(0.5)
from scipy import stats
from sklearn.tree import DecisionTreeClassifier

# los mismos datos reales que trae R (statsmodels los descarga)
Pima_tr = sm.datasets.get_rdataset("Pima.tr", "MASS", cache=True).data
Pima_te = sm.datasets.get_rdataset("Pima.te", "MASS", cache=True).data
faithful = sm.datasets.get_rdataset("faithful", cache=True).data
#@ fin

#@ m_wil
c45  = np.array([.763,.599,.954,.628,.882,.936,.661,.583,.775,1.000,.940,.619,.972,.957])
c45m = np.array([.768,.591,.971,.661,.888,.931,.668,.583,.838,1.000,.962,.666,.981,.978])
d = (c45m - c45).round(3); r = stats.rankdata(abs(d))
print("Rmas =", r[d > 0].sum() + r[d == 0].sum()/2, " Rmenos =", r[d < 0].sum() + r[d == 0].sum()/2)   # Demšar reparte los empates en cero
print(stats.wilcoxon(d, method="asymptotic", correction=True).pvalue)                                    # descarta los ceros, como R
#@ fin

#@ m_fri
auc = np.column_stack([c45, c45m, [.771,.590,.968,.654,.886,.916,.609,.563,.866,1,.965,.614,.9751,.946],
                       [.798,.569,.967,.657,.898,.931,.685,.625,.875,1,.962,.669,.975,.970]])     # C45, m, cf, m_cf
N, k = auc.shape; R = stats.rankdata(-auc, axis=1).mean(axis=0); print(R.round(3))
chi = 12*N/(k*(k + 1))*((R**2).sum() - k*(k + 1)**2/4); FF = (N - 1)*chi/(N*(k - 1) - chi)
print("chi2 = %.4f  FF = %.4f  p = %.4f" % (chi, FF, stats.f.sf(FF, k - 1, (k - 1)*(N - 1))))
q = stats.studentized_range.ppf([.95, .90], k, np.inf)/np.sqrt(2)
print("CD al 5 % y 10 %:", (q*np.sqrt(k*(k + 1)/(6*N))).round(2))
#@ fin

#@ m_modelos
X = [c for c in Pima_tr.columns if c != "type"]
tr, te = [d.assign(y=(d["type"] == "Yes").astype(int)) for d in (Pima_tr, Pima_te)]
logi = smf.logit("y ~ " + " + ".join(X), tr).fit(disp=0)
arbol = DecisionTreeClassifier(min_samples_split=20, min_samples_leaf=7, ccp_alpha=0.01, random_state=0).fit(tr[X], tr["y"])   # parecido a rpart, no igual
y = te["y"].to_numpy() == 1
s1 = logi.predict(te).to_numpy(); s2 = arbol.predict_proba(te[X])[:, 1]
print("con diabetes =", y.sum(), " sin =", (~y).sum())
#@ fin

#@ m_auc
def auc_u(s, y):
    r = stats.rankdata(s); n1, n0 = y.sum(), (~y).sum()
    return (r[y].sum() - n1*(n1 + 1)/2)/(n1*n0)                        # U / (n1 n0)

print("logística = %.3f  árbol = %.3f" % (auc_u(s1, y), auc_u(s2, y)))
print(np.greater.outer(s1[y], s1[~y]).mean())                          # contando pares, uno por uno
print(stats.ks_2samp(s1[y], s1[~y]).statistic)                         # el KS de un modelo de scoring
#@ fin

#@ m_mcn
ok1, ok2 = (s1 > .5) == y, (s2 > .5) == y
print(pd.crosstab(ok1, ok2, rownames=["logistica"], colnames=["arbol"]))
b, c = int((ok1 & ~ok2).sum()), int((~ok1 & ok2).sum())
print(stats.binomtest(b, b + c).pvalue)                                # McNemar exacta. Este árbol no es el de rpart: cambia el p, no la decisión
#@ fin

#@ m_perm
rng = np.random.default_rng(1); caida = {}; base = auc_u(s1, y)
Z = te[X].to_numpy(float); beta = logi.params[X].to_numpy(); eta = Z @ beta     # el AUC solo depende del orden: basta la parte lineal
for j, v in enumerate(X):                                              # desordenar una variable rompe su relación con y
    caida[v] = np.mean([base - auc_u(eta + beta[j]*(rng.permutation(Z[:, j]) - Z[:, j]), y) for _ in range(300)])
print(pd.Series(caida).sort_values(ascending=False).round(3))
#@ fin

#@ m_drift
rng = np.random.default_rng(2)
def rechaza(n, desv): return np.mean([stats.ks_2samp(rng.normal(size=n), rng.normal(desv, 1, n), method="asymp").pvalue < .05 for _ in range(300)])
n = [100, 1000, 20000]
print(pd.DataFrame([[rechaza(m, d) for m in n] for d in (0, .05)], ["sin_cambio", "cambio_0.05"], n).round(2))
#@ fin

#@ m_conf
rng = np.random.default_rng(3); x, w = faithful["eruptions"].to_numpy(), faithful["waiting"].to_numpy(); res = []
for _ in range(2000):
    i = rng.permutation(272); ent, cal, pru = i[:100], i[100:199], i[199:]
    recta = np.polyfit(x[ent], w[ent], 1); error = abs(w - np.polyval(recta, x))
    q = np.sort(error[cal])[int(np.ceil(100*.90)) - 1]                 # el residuo en el puesto 90 de 99
    res.append([q, (error[pru] <= q).mean()])
print("q = %.3f  cubre = %.3f" % tuple(np.mean(res, axis=0)))
#@ fin

#@ a_mw
rng = np.random.default_rng(4)
A, B = rng.exponential(1, (2000, 2000)), rng.lognormal(-.5, 1, (2000, 2000))    # 2000 pruebas; las dos con media 1
print("welch =", (stats.ttest_ind(A, B, axis=1, equal_var=False).pvalue < .05).mean(),
      " mw =", (stats.mannwhitneyu(A, B, axis=1, method="asymptotic").pvalue < .05).mean())
A, B = rng.exponential(1, 10**6), rng.lognormal(-.5, 1, 10**6)
print("media A = %.3f  media B = %.3f  P(B > A) = %.3f" % (A.mean(), B.mean(), (B > A).mean()))
#@ fin

#@ a_datos
rng = np.random.default_rng(5); n = 8000                               # gasto por usuario: muchos ceros, pocos montos altos
A = rng.binomial(1, .10, n)*rng.lognormal(3.0, 1, n)
B = rng.binomial(1, .12, n)*rng.lognormal(3.1, 1, n)
print("A = %.3f  B = %.3f  dif = %.3f" % (A.mean(), B.mean(), B.mean() - A.mean()))
print("compran A = %.3f  compran B = %.3f" % ((A > 0).mean(), (B > 0).mean()))
#@ fin

#@ a_perm
z = np.r_[A, B]; obs = B.mean() - A.mean(); dif = []
for _ in range(5000):
    s = z[rng.permutation(2*n)[:n]].sum(); dif.append((2*s - z.sum())/n)        # media de un grupo menos la del otro
print("permutación =", (1 + (abs(np.array(dif)) >= abs(obs)).sum())/5001)
print("welch =", stats.ttest_ind(B, A, equal_var=False).pvalue, " mann_whitney =", stats.mannwhitneyu(B, A).pvalue)
#@ fin

#@ a_boot
bt = [B[rng.integers(0, n, n)].mean() - A[rng.integers(0, n, n)].mean() for _ in range(5000)]
print(np.quantile(bt, [.025, .975]).round(3))                          # bootstrap percentil
print(np.round(stats.ttest_ind(B, A, equal_var=False).confidence_interval(), 3))   # Welch
#@ fin

#@ a_razon
rng = np.random.default_rng(6)
def una(U=200):
    ses = 1 + rng.poisson(4, U); cl = rng.binomial(ses, rng.beta(1, 4, U)); g = np.repeat([0, 1], U//2)   # cada usuario con su propia tasa
    def razon(G): return G @ cl/(G @ ses) - (1 - G) @ cl/((1 - G) @ ses)
    G = rng.permuted(np.tile(g, (199, 1)), axis=1)                     # 199 repartos de usuarios
    c1, s1, c0, s0 = g @ cl, g @ ses, (1 - g) @ cl, (1 - g) @ ses; p = (c1 + c0)/(s1 + s0)
    z = (c1/s1 - c0/s0)/np.sqrt(p*(1 - p)*(1/s1 + 1/s0))               # comparación de proporciones, sesión por sesión
    return abs(z) > stats.norm.ppf(.975), (1 + (abs(razon(G)) >= abs(razon(g))).sum())/200 <= .05

print("por sesión, permutar usuarios:", np.mean([una() for _ in range(2000)], axis=0))      # sin efecto: debería dar 0.05
#@ fin

#@ a_peek
rng = np.random.default_rng(7); A, B = rng.exponential(1, (2000, 1000)), rng.exponential(1, (2000, 1000))     # sin efecto
p = np.array([stats.mannwhitneyu(A[:, :m], B[:, :m], axis=1, method="asymptotic").pvalue for m in range(100, 1001, 100)])
print("solo al final =", (p[-1] < .05).mean(), " diez miradas =", (p < .05).any(axis=0).mean(), " bonferroni =", (p < .005).any(axis=0).mean())
#@ fin
