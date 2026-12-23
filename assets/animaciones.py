# /// script
# dependencies = ["numpy", "scipy", "openpyxl"]
# ///
"""Genera banner.svg y clase-1.svg … clase-4.svg. Uso: uv run assets/animaciones.py

Cada animación usa un ejemplo del material; los assert comparan con la salida de R publicada.
Solo CSS: sin JavaScript, y con prefers-reduced-motion se ve el cuadro final.
"""
from itertools import combinations
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from scipy import stats

RAIZ = Path(__file__).resolve().parent.parent
DATO, H0, RES = '#58a6ff', '#fb923c', '#c084fc'      # datos · lo esperado si H0 es cierta · resultado
TXT, GRIS, EJE = '#e6edf3', '#8b949e', '#30363d'


class Lienzo:
    def __init__(self, titulo, sub, w=440, h=260, dur=13, t=(17, 12.5), x=20, y=13):
        self.w, self.h, self.dur, self.c, self.css = w, h, dur, [], {}
        self.titulo, self.sub = titulo, sub
        self.texto(x, y + t[0], titulo, TXT, t[0], peso=700)
        self.texto(x, y + t[0] + t[1] * 1.55, sub, GRIS, t[1])

    def regla(self, cuadros):
        """cuadros: [(porcentaje, css)]; el estado final debe ser el natural del elemento."""
        k = ''.join(f'{p:g}%{{{c}}}' for p, c in cuadros)
        return self.css.setdefault(k, f'k{len(self.css)}')

    def ver(self, a, b=96):
        """Aparece en a % y se va en b %."""
        return self.regla([(0, 'opacity:0'), (a, 'opacity:0'), (a + 2, 'opacity:1'), (b, 'opacity:1'),
                           (min(b + 2, 100), 'opacity:0')] + ([(100, 'opacity:0')] if b < 98 else []))

    def mover(self, dx, dy, a, b, fin=96):
        """Empieza desplazado (dx, dy) y llega a su sitio entre a % y b %."""
        o = f'transform:translate({dx:.1f}px,{dy:.1f}px)'
        return self.regla([(0, o), (a, o), (b, 'transform:none'), (fin, 'transform:none'), (fin + 2, o), (100, o)])

    def crecer(self, a, b, eje='Y', desde=0):
        o = f'transform:scale{eje}({desde:g})' if eje else f'transform:scale({desde:g})'
        return self.regla([(0, o), (a, o), (b, 'transform:none'), (96, 'transform:none'), (98, o), (100, o)])

    def add(self, s, *clases, final=True, origen=''):
        for c in clases:
            s = f'<g class="{c}{origen and " " + origen}"{"" if final else " opacity=\"0\""}>{s}</g>'
        self.c.append(s)

    def texto(self, x, y, s, color=TXT, t=13, ancla='start', *clases, peso=400, final=True):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-size="{t}" font-weight="{peso}" text-anchor="{ancla}">{s}</text>',
                 *clases, final=final)

    def guarda(self, archivo):
        kf = ''.join(f'@keyframes {n}{{{k}}}' for k, n in self.css.items())
        us = ''.join(f'.{n}{{animation:{n} {self.dur}s ease-in-out -{self.dur*.86:.1f}s infinite}}' for n in self.css.values())
        (Path(__file__).with_name(archivo)).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" font-family="system-ui,sans-serif">\n'
            f'<title>{self.titulo}: {self.sub}</title>\n<style>.ab,.ce{{transform-box:fill-box}}.ab{{transform-origin:bottom}}'
            f'.ce{{transform-origin:center}}{kf}@media (prefers-reduced-motion:no-preference){{{us}}}</style>\n'
            f'<rect width="{self.w}" height="{self.h}" rx="14" fill="#0d1117"/>\n' + '\n'.join(self.c) + '\n</svg>\n', encoding='utf-8')


def camino(xs, ys):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))


def excel(ruta):
    filas = list(load_workbook(RAIZ / ruta, data_only=True).active.iter_rows(values_only=True))
    return [dict(zip(filas[0], f)) for f in filas[1:]]


def banner():
    """Clase 3, ejemplo a mano de Mann-Whitney: A = 3, 5, 8 y B = 6, 9, 10, 12."""
    L = Lienzo('Del dato al rango', 'Se ordenan los datos y se cuenta qué tan raro es ese orden', 900, 340, 14, (32, 18), 44, 24)
    A, B = [3, 5, 8], [6, 9, 10, 12]
    todos = sorted(A + B)
    rangos = [todos.index(v) + 1 for v in A]
    W = sum(rangos)
    sumas = [sum(c) for c in combinations(range(1, 8), 3)]
    extremos = [s for s in sumas if abs(s - 12) >= abs(W - 12)]
    p = len(extremos) / len(sumas)
    assert W == 7 and len(sumas) == 35 and abs(p - .1142857) < 1e-6
    # izquierda: del valor al rango
    x_val, x_ran = lambda v: 60 + 330 * (v - 3) / 9, lambda r: 60 + 55 * (r - 1)
    y = 190
    L.add(f'<path d="M44,{y}H406" stroke="{EJE}" stroke-width="2"/>')
    L.texto(44, 128, 'valores', GRIS, 17, 'start', L.ver(2, 22), final=False)
    L.texto(44, 128, 'rangos', GRIS, 17, 'start', L.ver(26))
    for r, v in enumerate(todos, 1):
        es_a = v in A
        dx = x_val(v) - x_ran(r)
        L.add(f'<circle cx="{x_ran(r)}" cy="{y}" r="15" fill="{DATO if es_a else "#0d1117"}" stroke="{DATO}" stroke-width="3"/>',
              L.mover(dx, 0, 14, 26))
        L.texto(x_val(v), y - 26, v, TXT, 18, 'middle', L.ver(2, 12), final=False)
        L.texto(x_ran(r), y + 44, r, DATO if es_a else GRIS, 22, 'middle', L.ver(26 + r), peso=700 if es_a else 400)
    L.add(f'<circle cx="54" cy="291" r="8" fill="{DATO}"/>')
    L.texto(70, 297, 'grupo A', TXT, 17)
    L.add(f'<circle cx="164" cy="291" r="7" fill="none" stroke="{DATO}" stroke-width="3"/>')
    L.texto(180, 297, 'grupo B', TXT, 17)
    L.texto(406, 297, ' + '.join(map(str, rangos)) + f' = {W}', DATO, 22, 'end', L.ver(36), peso=700)
    # derecha: los 35 repartos posibles
    lado, x0, base = 27, 490, 272
    L.texto(490, 128, 'si A y B fueran iguales: 35 repartos', H0, 17, 'start', L.ver(42))
    L.add(f'<path d="M{x0-6},{base+2}H{x0+13*lado+4}" stroke="{EJE}" stroke-width="2"/>')
    pila = {}
    for i, s in enumerate(sorted(sumas, key=lambda s: (abs(s - 12), s))):
        n = pila[s] = pila.get(s, 0) + 1
        cx, cy = x0 + (s - 6) * lado, base - n * lado
        t = 44 + .75 * i
        L.add(f'<rect x="{cx+2}" y="{cy+2}" width="{lado-4}" height="{lado-4}" rx="4" fill="#1c2430"/>')
        L.add(f'<rect x="{cx+2}" y="{cy+2}" width="{lado-4}" height="{lado-4}" rx="4" fill="{H0}" fill-opacity=".75"/>', L.ver(t))
        if s in extremos:
            L.add(f'<rect x="{cx+2}" y="{cy+2}" width="{lado-4}" height="{lado-4}" rx="4" fill="{RES}"/>', L.ver(75))
    for s in (6, 9, 12, 15, 18):
        L.texto(x0 + (s - 6 + .5) * lado, base + 22, s, GRIS, 15, 'middle')
    L.texto(x0 + 13 * lado, base + 46, f'tan extremos como el 7: {len(extremos)} de 35 · p = {p:.2f}', RES, 18, 'end', L.ver(77), peso=700)
    L.guarda('banner.svg')


def clase1():
    """Ejemplo a mano de bondad de ajuste: un dado, 60 lanzamientos."""
    L = Lienzo('Observado contra esperado', 'Un dado, 60 lanzamientos: ¿está cargado?')
    obs = np.array([5, 8, 9, 8, 10, 20])
    ap = (obs - 10)**2 / 10
    chi, p = ap.sum(), stats.chi2.sf(ap.sum(), 5)
    assert abs(chi - 13.4) < 1e-9 and abs(p - .01990522) < 1e-7
    base, u, ac = 206, 5.6, 0
    L.add(f'<path d="M24,{base}H300" stroke="{EJE}" stroke-width="1.5"/>')
    for i, o in enumerate(obs):
        x = 32 + 44 * i
        L.add(f'<rect x="{x}" y="{base-o*u:.1f}" width="32" height="{o*u:.1f}" rx="3" fill="{DATO}"/>', L.crecer(3 + 2 * i, 11 + 2 * i), origen='ab')
        a, b = sorted((base - o * u, base - 10 * u))
        if o != 10:
            L.add(f'<rect x="{x}" y="{a:.1f}" width="32" height="{b-a:.1f}" fill="{RES}" fill-opacity=".55" stroke="{RES}"/>', L.ver(40 + 6 * i))
        L.texto(x + 16, base + 17, i + 1, GRIS, 13, 'middle')
        L.texto(x + 16, base + 36, f'{ap[i]:g}', RES, 13, 'middle', L.ver(40 + 6 * i), peso=700)
        ac += ap[i]
        L.texto(420, 134, f'{ac:.1f}', RES, 34, 'end', L.ver(40 + 6 * i, 96 if i == 5 else 44 + 6 * i), peso=700, final=i == 5)
    L.add(f'<path d="M24,{base-10*u}H300" stroke="{H0}" stroke-width="2.4" stroke-dasharray="6 5"/>', L.ver(26))
    L.texto(26, base - 10 * u - 8, 'esperado: 10', H0, 13, 'start', L.ver(26))
    L.texto(420, 98, 'distancia χ²', GRIS, 13, 'end', L.ver(40))
    L.texto(420, 160, f'p = {p:.3f}', TXT, 17, 'end', L.ver(80), peso=700)
    L.texto(420, 180, 'se rechaza', TXT, 13, 'end', L.ver(80))
    L.texto(420, 242, '← (O − E)² / E', GRIS, 12, 'end', L.ver(40))
    L.guarda('clase-1.svg')


def clase2():
    """Problema 4: monto consumido (n = 50), Lilliefors."""
    L = Lienzo('La escalera y la curva', '¿El monto de 50 clientes sigue una normal?')
    m = np.sort([f['Monto'] for f in excel('clases/02_bondad-de-ajuste-y-aleatoriedad/Caso 2.xlsx') if f['Monto'] is not None])
    n, F0 = len(m), stats.norm(m.mean(), m.std(ddof=1)).cdf
    v, k = np.unique(m, return_counts=True)
    sube = k.cumsum() / n
    antes = sube - k / n
    difs = np.maximum(abs(sube - F0(v)), abs(antes - F0(v)))
    j = difs.argmax()
    D = difs[j]
    assert n == 50 and abs(D - .09886) < 5e-5
    fx, fy = lambda x: 40 + 290 * (np.asarray(x) - 17) / 25, lambda q: 222 - 150 * np.asarray(q)
    L.add(f'<path d="M40,222H330" stroke="{EJE}" stroke-width="1.5"/>')
    for q in (20, 25, 30, 35, 40):
        L.texto(fx(q), 240, q, GRIS, 12, 'middle')
    for q in (0, 1):
        L.texto(32, fy(q) + 4, q, GRIS, 12, 'end')
    xs, ys = [17], [0]
    for a, b, c in zip(v, antes, sube):
        xs += [a, a]; ys += [b, c]
    xs.append(42); ys.append(1)
    # la escalera se descubre de izquierda a derecha con una cortina
    tapa = L.regla([(0, 'transform:translateX(0)'), (4, 'transform:translateX(0)'), (32, 'transform:translateX(296px)'),
                    (96, 'transform:translateX(296px)'), (98, 'transform:translateX(0)'), (100, 'transform:translateX(0)')])
    L.add(f'<path d="{camino(fx(xs), fy(ys))}" fill="none" stroke="{DATO}" stroke-width="2.4"/>')
    L.add(f'<rect class="{tapa}" x="38" y="66" width="296" height="155" fill="#0d1117" transform="translate(500)" style="transform-origin:0 0"/>')
    x = np.linspace(17, 42, 90)
    L.add(f'<path d="{camino(fx(x), fy(F0(x)))}" fill="none" stroke="{H0}" stroke-width="2.2" stroke-dasharray="6 4"/>', L.ver(36))
    # una regla recorre las separaciones y se queda en la mayor
    arriba = lambda i: sube[i] if abs(sube[i] - F0(v[i])) >= abs(antes[i] - F0(v[i])) else antes[i]
    paradas = [i for i in np.linspace(1, len(v) - 2, 7).astype(int) if i != j]
    for q, i in enumerate(paradas):
        t = 46 + 4 * q
        L.add(f'<path d="M{fx(v[i]):.1f},{fy(arriba(i)):.1f}V{fy(F0(v[i])):.1f}" stroke="{RES}" stroke-width="4"/>'
              f'<circle cx="{fx(v[i]):.1f}" cy="{fy((arriba(i)+F0(v[i]))/2):.1f}" r="11" fill="none" stroke="{RES}" stroke-width="1.4"/>', L.ver(t, t + 3), final=False)
    t = 46 + 4 * len(paradas)
    L.add(f'<path d="M{fx(v[j]):.1f},{fy(arriba(j)):.1f}V{fy(F0(v[j])):.1f}" stroke="{RES}" stroke-width="5"/>'
          f'<circle cx="{fx(v[j]):.1f}" cy="{fy((arriba(j)+F0(v[j]))/2):.1f}" r="16" fill="none" stroke="{RES}" stroke-width="1.6"/>', L.ver(t))
    L.texto(424, 96, 'mayor', GRIS, 13, 'end', L.ver(t))
    L.texto(424, 112, 'separación', GRIS, 13, 'end', L.ver(t))
    L.texto(424, 140, f'{D:.3f}', RES, 26, 'end', L.ver(t), peso=700)
    L.texto(424, 166, 'p = 0.257', TXT, 16, 'end', L.ver(t + 5), peso=700)       # lillie.test, salida de R
    L.texto(424, 184, 'no se rechaza', TXT, 12.5, 'end', L.ver(t + 5))
    L.texto(50, 84, '— datos', DATO, 13)
    L.texto(50, 102, '– – normal', H0, 13, 'start', L.ver(36))
    L.guarda('clase-2.svg')


def clase3():
    """Problemas 1 y 2: puntaje de la web antes y después, 27 hombres."""
    L = Lienzo('Las mismas personas, dos veces', 'Puntaje de 27 hombres: después menos antes')
    d = np.array([f['WebD'] - f['WebA'] for f in excel('clases/03_pareadas-y-dos-independientes/Caso 3.xlsx') if f['Género'] == 'Masculino'])
    r = stats.rankdata(abs(d[d != 0]))
    V = r[d[d != 0] > 0].sum()
    mas, menos, cero = (d > 0).sum(), (d < 0).sum(), (d == 0).sum()
    ps = stats.binom.sf(mas - 1, mas + menos, .5)
    # p exacto de Wilcoxon con empates: distribución de V sobre los 2^20 signos
    dist = np.array([1.])
    for q in (2 * r).astype(int):
        nueva = np.zeros(len(dist) + q); nueva[:len(dist)] += dist / 2; nueva[q:] += dist / 2; dist = nueva
    pw = dist[int(2 * V):].sum()
    assert (mas, menos, cero) == (13, 7, 7) and V == 141.5 and abs(ps - .131588) < 1e-5 and abs(pw - .08962) < 1e-4
    rango = dict(zip(abs(d[d != 0]), r))
    fx, base = lambda v: 140 + 40 * v, 214
    L.add(f'<path d="M24,{base}H272" stroke="{EJE}" stroke-width="1.5"/>')
    for v in range(d.min(), d.max() + 1):
        L.texto(fx(v), base + 18, f'{v:+d}'.replace('-', '−') if v else '0', GRIS, 13, 'middle')
    L.texto(24, 250, '← bajó', GRIS, 12)
    L.texto(272, 250, 'subió →', GRIS, 12, 'end')
    alto = {}
    for i, v in enumerate(sorted(d, key=lambda v: (abs(v), v))):
        n = alto[v] = alto.get(v, 0) + 1
        cy = base - 9 - 17 * (n - 1)
        cae = (L.mover(0, 66 - cy, 3 + .7 * i, 8 + .7 * i), L.ver(2 + .7 * i))
        if v == 0:
            apaga = L.regla([(0, 'opacity:1'), (32, 'opacity:1'), (36, 'opacity:.22'), (96, 'opacity:.22'), (98, 'opacity:1'), (100, 'opacity:1')])
            L.add(f'<circle class="{apaga}" cx="{fx(v)}" cy="{cy}" r="7" fill="{GRIS}" opacity=".22"/>', *cae)
        else:
            f = rango[abs(v)] / max(r)
            relleno = f'fill="{DATO}"' if v > 0 else f'fill="#0d1117"'
            L.add(f'<g class="{L.crecer(62, 68, "", 7 / (4 + 5 * f))} ce"><circle cx="{fx(v)}" cy="{cy}" r="{4 + 5 * f:.1f}" {relleno} stroke="{DATO}" stroke-width="2"/></g>', *cae)
    L.texto(284, 84, f'{cero} empates no cuentan', GRIS, 12.5, 'start', L.ver(34, 40), final=False)
    L.texto(284, 84, 'Signos', TXT, 14, 'start', L.ver(43), peso=700)
    L.texto(284, 102, f'suben {mas} de {mas + menos}', DATO, 13, 'start', L.ver(43))
    L.texto(284, 119, f'esperado: {(mas + menos) // 2}', H0, 13, 'start', L.ver(47))
    L.texto(284, 138, f'p = {ps:.3f}', RES, 16, 'start', L.ver(51), peso=700)
    L.texto(284, 168, 'Wilcoxon', TXT, 14, 'start', L.ver(62), peso=700)
    L.texto(284, 186, f'suma de rangos: {V:g}', DATO, 13, 'start', L.ver(68))
    L.texto(284, 203, f'esperado: {r.sum() / 2:g}', H0, 13, 'start', L.ver(71))
    L.texto(284, 222, f'p = {pw:.3f}', RES, 16, 'start', L.ver(75), peso=700)
    L.guarda('clase-3.svg')


def clase4():
    """Ejemplo a mano de Kruskal-Wallis."""
    L = Lienzo('Tres grupos en una sola fila', 'Se ordenan juntos y se compara el rango medio')
    g = {'X': [2, 4, 5], 'Y': [6, 7, 9], 'Z': [8, 10, 11]}
    todos = sorted(sum(g.values(), []))
    R = {k: [todos.index(v) + 1 for v in vs] for k, vs in g.items()}
    H, p = stats.kruskal(*g.values())
    assert [sum(v) for v in R.values()] == [6, 16, 23] and abs(H - 6.488889) < 1e-6
    fv, fr = lambda v: 56 + 240 * (v - 2) / 9, lambda q: 56 + 30 * (q - 1)
    L.texto(56, 80, 'valores', GRIS, 13, 'start', L.ver(2, 20), final=False)
    L.texto(56, 80, 'rangos', GRIS, 13, 'start', L.ver(26))
    L.add(f'<path d="M{fr(5)},88V226" stroke="{H0}" stroke-width="2.2" stroke-dasharray="6 5"/>', L.ver(38))
    for i, (k, vs) in enumerate(g.items()):
        y = 110 + 46 * i
        L.texto(26, y + 5, k, TXT, 16, 'middle', peso=700)
        L.add(f'<path d="M44,{y}H308" stroke="{EJE}" stroke-width="1.5"/>')
        for v, q in zip(vs, R[k]):
            L.add(f'<circle cx="{fr(q)}" cy="{y}" r="12" fill="{DATO}"/>', L.mover(fv(v) - fr(q), 0, 16, 26))
            L.texto(fv(v), y + 4.5, v, '#0d1117', 13, 'middle', L.ver(2, 13), peso=700, final=False)
            L.texto(fr(q), y + 4.5, q, '#0d1117', 13, 'middle', L.ver(27), peso=700)
        med = np.mean(R[k])
        L.add(f'<path d="M{fr(5)},{y+17}H{fr(med):.1f}" stroke="{RES}" stroke-width="5"/>'
              f'<path d="M{fr(med):.1f},{y+11}v12" stroke="{RES}" stroke-width="3"/>', L.ver(52 + 7 * i))
        L.texto(420, y + 5, f'{med:.2f}', RES, 17, 'end', L.ver(52 + 7 * i), peso=700)
    L.texto(fr(5), 243, 'esperado: 5', H0, 13, 'middle', L.ver(38))
    L.texto(420, 80, 'rango medio', GRIS, 13, 'end', L.ver(52))
    L.texto(420, 243, f'H = {H:.2f} · p = {p:.3f}', TXT, 14, 'end', L.ver(78), peso=700)
    L.guarda('clase-4.svg')


for f in (banner, clase1, clase2, clase3, clase4):
    f()
