#!/usr/bin/env python3
"""Árboles de decisión (SVG) de cada clase y el mapa general del curso.

construir.py usa svg(n) para {{mapa:n}}.  `python3 html/mapas.py` genera html/mapa-general.html.
Un nodo es (texto, [(respuesta, hijo), ...]) o una hoja ("Prueba|función de R", "ancla").
"""
import html, os, textwrap

H = os.path.dirname(os.path.abspath(__file__))
ARCH = {1: "clase-01_datos-categoricos.html", 2: "clase-02_bondad-de-ajuste-y-aleatoriedad.html",
        3: "clase-03_pareadas-y-dos-independientes.html", 4: "clase-04_varias-muestras-independientes.html"}
TITULO = {1: "Datos categóricos", 2: "Una muestra", 3: "Pareadas y dos independientes", 4: "Varias muestras"}

def H_(t, a): return (t, a)          # hoja
def Q(t, *ramas): return (t, list(ramas))

ARBOL = {
1: Q("Datos categóricos|¿qué tienes?",
     ("1 muestra", Q("¿Cuántas|categorías?",
        ("2", H_("Binomial|binom.test", "binomial")),
        ("más de 2", H_("χ² bondad / multinomial|chisq.test", "gof")))),
     ("mismas personas|2 veces", Q("¿Cuántas|categorías?",
        ("2", H_("McNemar|mcnemar.test", "mcnemar")),
        ("más de 2", H_("Stuart-Maxwell|StuartMaxwellTest", "sm")))),
     ("tabla cruzada", Q("¿Qué quieres|saber?",
        ("¿hay relación?", H_("χ² homogeneidad o indep.|chisq.test", "homog")),
        ("2×2, pocos datos", H_("Fisher|fisher.test", "fisher")),
        ("2×2 por estratos", H_("Mantel-Haenszel|mantelhaen.test", "mh")),
        ("¿qué tan fuerte?", H_("φ, V de Cramér, C|CramerV", "asoc")),
        ("hay orden", H_("Spearman / Kendall|cor.test", "corr"))))),
2: Q("Una variable|numérica",
     ("¿importa el orden|de llegada?", H_("Rachas, Bartels|runs.test", "azar")),
     ("¿qué forma|tiene?", Q("¿Contra qué|comparas?",
        ("modelo completo", H_("Kolmogorov-Smirnov|ks.test", "ks")),
        ("normal, μ y σ no dadas", H_("Lilliefors, AD, Shapiro|lillie.test", "norm")),
        ("conteos / discreta", H_("χ² de Pearson|chisq.test", "chi")),
        ("¿es simétrica?", H_("Cabilio-Masaro, MGG|symmetry.test", "sim")))),
     ("¿dónde está|el centro?", Q("¿Es simétrica?",
        ("no / no sé", H_("Signos|SIGN.test", "signos")),
        ("sí", H_("Wilcoxon|wilcox.exact", "wil")))),
     ("¿hay datos|raros?", H_("Grubbs, Dixon, Rosner|grubbs.test", "atip"))),
3: Q("Dos grupos o|dos mediciones",
     ("pareadas", Q("¿Qué puede|cambiar?",
        ("posición, sin supuestos", H_("Signos|SIGN.test", "signos")),
        ("posición, d simétricas", H_("Wilcoxon pareado|wilcox.exact", "wil")),
        ("dispersión", H_("Grambsch, McCulloch|grambsch.Var.test", "disp2")))),
     ("independientes", Q("¿Qué puede|diferir?",
        ("cualquier cosa", H_("KS, Wald-Wolfowitz|ks.test", "forma")),
        ("posición, misma forma", H_("Mann-Whitney|wilcox.exact", "mw")),
        ("posición, otra dispersión", H_("Fligner-Policello|fp.test", "fp")),
        ("dispersión", H_("Mood, AB, ST, Conover, Miller|mood.test", "disp")),
        ("valores extremos", H_("Moses|MosesTest", "moses"))))),
4: Q("3 o más|grupos",
     ("independientes", Q("¿Qué|comparas?",
        ("la distribución", H_("Anderson-Darling k|ad.test", "ad")),
        ("posición", Q("¿Grupos con|orden previsto?",
            ("no", H_("Kruskal-Wallis|kruskal.test", "kw")),
            ("no (variantes)", H_("Mediana / V. der Waerden|Median.test", "med")),
            ("sí", H_("Jonckheere-Terpstra|jonckheere.test", "jt")))),
        ("dispersión", H_("Levene, Fligner, Klotz, Conover|levene.test", "disp")))),
     ("relacionadas|(bloques)", Q("¿Qué datos|tienes?",
        ("sí / no", H_("Q de Cochran|cochran.qtest", "coch")),
        ("completos", H_("Friedman / Quade|quade.test", "fri")),
        ("completos, con orden", H_("Page|page.trend.test", "page")),
        ("incompletos balanceados", H_("Durbin|durbin.test", "durbin")),
        ("faltan algunos", H_("Skillings-Mack|Ski.Mack", "sm"))))),
}

COL, ANCHO, ALTO, PASO = 250, 128, 44, 56      # columna, caja, alto, separación vertical

def lista(n, enlace=""):
    """El mismo árbol como lista vertical, para el celular."""
    def nodo(x):
        texto, resto = x
        if isinstance(resto, str):
            nom, fn = texto.split("|")
            return f'<a href="{enlace}#{resto}"><b>{html.escape(nom)}</b><small>{html.escape(fn)}</small></a>'
        items = "".join(f'<li><i>{html.escape(r.replace("|", " "))}</i>{nodo(h)}</li>' for r, h in resto)
        return f'<p>{html.escape(texto.replace("|", " "))}</p><ul>{items}</ul>'
    return f'<div class="arbolm">{nodo(ARBOL[n])}</div>'

def svg(n, enlace=""):
    """SVG del árbol de la clase n; 'enlace' es el archivo al que apuntan las hojas ('' = mismo)."""
    fila, cajas, lineas, prof = [0], [], [], [0]
    def poner(nodo, d):
        prof[0] = max(prof[0], d)
        texto, resto = nodo
        x = 10 + d * COL
        if isinstance(resto, str):
            y = 30 + fila[0] * PASO; fila[0] += 1
            nom, fn = texto.split("|")
            cajas.append(f'<a href="{enlace}#{resto}"><rect class="h" x="{x}" y="{y-23}" width="232" height="46" rx="8"/>'
                         f'<text class="hn" x="{x+10}" y="{y-3}">{html.escape(nom)}</text><text class="hf" x="{x+10}" y="{y+15}">{html.escape(fn)}</text></a>')
            return x, y
        hijos = [(resp, poner(h, d + 1)) for resp, h in resto]
        y = (hijos[0][1][1] + hijos[-1][1][1]) / 2
        for resp, (hx, hy) in hijos:
            x0, xm = x + ANCHO, x + ANCHO + 14
            lineas.append(f'<path d="M{x0} {y}H{xm}V{hy}H{hx}"/>')
            partes = textwrap.wrap(resp.replace("|", " "), 17)
            for i, p in enumerate(partes):
                lineas.append(f'<text class="r" x="{xm+6}" y="{hy - 5 - 12*(len(partes)-1-i)}">{html.escape(p)}</text>')
        ls = texto.split("|")
        cajas.append(f'<rect class="q" x="{x}" y="{y-ALTO/2}" width="{ANCHO}" height="{ALTO}" rx="8"/>' + "".join(
            f'<text class="qt" x="{x+ANCHO/2}" y="{y + 4 + 15*(i - (len(ls)-1)/2)}">{html.escape(t)}</text>' for i, t in enumerate(ls)))
        return x, y
    poner(ARBOL[n], 0)
    w, h = 10 + prof[0] * COL + 242, 30 + (fila[0] - 1) * PASO + 30
    return lista(n, enlace) + (f'<div class="scroll ancho"><svg class="arbol" viewBox="0 0 {w} {h}" style="width:100%;min-width:{int(w*.8)}px;height:auto" role="img" aria-label="Árbol de decisión, clase {n}">'
            '<style>.arbol path{fill:none;stroke:#94a3b8;stroke-width:1.4}.arbol .q{fill:#0f766e}.arbol .qt{fill:#fff;font:600 13px system-ui,sans-serif;text-anchor:middle}'
            '.arbol .r{fill:#475569;font:11px system-ui,sans-serif}.arbol .h{fill:#effaf7;stroke:#7cc4b8}.arbol a:hover .h{fill:#cdeee6}'
            '.arbol .hn{fill:#1f2937;font:600 12.5px system-ui,sans-serif}.arbol .hf{fill:#64748b;font:11px ui-monospace,Menlo,monospace}</style>'
            + "".join(lineas) + "".join(cajas) + '</svg></div>')

# ---------------- conexiones ENTRE clases
# familia: (título, explicación, nodos); nodo = (clase, ancla, nombre, padre, qué cambia)
FAMILIAS = [
 ("Contar signos", "Todo es una binomial sobre «¿quién gana?».", [(1,"binomial","Binomial",None,""),(2,"signos","Signos (1 muestra)",0,"mediana"),(3,"signos","Signos pareado",1,"pares"),(4,"fri","Friedman",2,"k veces")]),
 ("Rangos con signo", "Además del signo, cuenta cuán lejos está.", [(2,"wil","Wilcoxon (1 muestra)",None,""),(3,"wil","Wilcoxon pareado",0,"pares"),(4,"quade","Quade",1,"k veces")]),
 ("Rangos entre grupos", "Se ordena todo junto y se comparan los rangos.", [(3,"mw","Mann-Whitney",None,""),(4,"kw","Kruskal-Wallis",0,"k grupos"),(4,"jt","Jonckheere",1,"orden")]),
 ("Sí / no repetido", "Solo informan quienes cambian.", [(1,"mcnemar","McNemar",None,""),(1,"sm","Stuart-Maxwell",0,"k categorías"),(4,"coch","Q de Cochran",0,"k veces")]),
 ("Observado vs. esperado", "La misma suma (O−E)²/E.", [(1,"gof","χ² de bondad",None,""),(1,"homog","χ² homog. / indep.",0,"tabla"),(2,"chi","χ² con parámetros",0,"estimados")]),
 ("Curvas acumuladas", "Se mide la separación entre escaleras.", [(2,"ks","KS (1 muestra)",None,""),(3,"forma","KS (2 muestras)",0,"2 muestras"),(4,"ad","AD (k muestras)",1,"k + colas")]),
 ("Rachas", "Contar tramos seguidos.", [(2,"azar","Rachas de azar",None,""),(3,"forma","Wald-Wolfowitz",0,"2 muestras")]),
 ("Dispersión", "Comparar cuán esparcidos están.", [(3,"disp","Mood, AB, Conover…",None,""),(4,"disp","Klotz, Conover, Levene",0,"k grupos")]),
]

def red():
    """Dibujo: una columna por clase, una franja por familia, flechas entre clases."""
    cw, bw, bh, x0 = 262, 168, 34, 170
    out = ['<defs><marker id="fl" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="#64748b"/></marker></defs>']
    y = 46; fondo = []
    for k, (tit, _, nodos) in enumerate(FAMILIAS):
        usados, pos = {}, []
        for c, *_r in nodos:
            f = usados.get(c, 0); usados[c] = f + 1
            pos.append((x0 + (c-1)*cw, y + 8 + f*(bh+24)))
        alto = 16 + max(usados.values())*(bh+24) - 8
        fondo.append(f'<rect x="0" y="{y-4}" width="{x0+4*cw-60}" height="{alto}" rx="8" fill="{"#f1f5f4" if k%2==0 else "#fff"}"/>'
                     f'<text class="fm" x="10" y="{y+30}">{html.escape(tit)}</text>')
        for i, (c, a, nom, padre, lab) in enumerate(nodos):
            x, ny = pos[i]
            if padre is not None:
                px, py = pos[padre]
                if px == x:
                    out.append(f'<path class="a" d="M{px+bw/2} {py+bh}V{ny-2}"/><text class="l" x="{px+bw/2+6}" y="{ny-9}">{lab}</text>')
                else:
                    # por el borde superior de la franja para no cruzar cajas
                    out.append(f'<path class="a" d="M{px+bw} {py+bh/2}C{px+bw+40} {py+bh/2} {x-40} {ny+bh/2} {x-2} {ny+bh/2}"/>'
                               f'<text class="l" text-anchor="middle" x="{x-48}" y="{ny+bh/2-6}">{lab}</text>')
            out.append(f'<a href="{ARCH[c]}#{a}"><rect class="n c{c}" x="{x}" y="{ny}" width="{bw}" height="{bh}" rx="7"/><text class="t" x="{x+bw/2}" y="{ny+22}">{html.escape(nom)}</text></a>')
        y += alto + 8
    cab = "".join(f'<a href="{ARCH[c]}"><text class="cab" x="{x0+(c-1)*cw+bw/2}" y="18">Clase {c}</text><text class="sub" x="{x0+(c-1)*cw+bw/2}" y="34">{TITULO[c]}</text></a>' for c in ARCH)
    w = x0 + 4*cw - 60
    movil = ""
    for tit, expl, nodos in FAMILIAS:
        items = "".join(f'<li>{f"<i>{lab} · desde {nodos[p][2]}</i>" if p is not None else ""}'
                        f'<a href="{ARCH[c]}#{a}"><b>{html.escape(nom)}</b><small>Clase {c}</small></a></li>' for c, a, nom, p, lab in nodos)
        movil += f'<p>{html.escape(tit)}</p><ul>{items}</ul>'
    return f'<div class="arbolm">{movil}</div>' + (f'<div class="scroll ancho"><svg viewBox="0 0 {w} {y}" style="width:100%;min-width:900px;height:auto" role="img" aria-label="Conexiones entre clases">'
            '<style>.a{fill:none;stroke:#64748b;stroke-width:1.5;marker-end:url(#fl)}.l{fill:#334155;font:11px system-ui}.t{fill:#111827;font:600 12.5px system-ui;text-anchor:middle}'
            '.fm{fill:#0f766e;font:700 12.5px system-ui}.cab{fill:#111827;font:700 14px system-ui;text-anchor:middle}.sub{fill:#64748b;font:11px system-ui;text-anchor:middle}'
            '.n{stroke-width:1.4}.c1{fill:#e8f5f2;stroke:#4fae9f}.c2{fill:#fdf0e9;stroke:#e0926f}.c3{fill:#eaf0fb;stroke:#7d9bd1}.c4{fill:#f3ecfa;stroke:#a98bcb}</style>'
            + "".join(fondo) + cab + "".join(out) + '</svg></div>')

def cintas(n):
    """{ancla: html} con el recorrido de cada prueba de la clase n por todo el curso."""
    res = {}
    for tit, expl, nodos in FAMILIAS:
        for c, a, *_r in nodos:
            if c != n: continue
            pasos = []
            for c2, a2, nom, padre, lab in nodos:
                href = ("" if c2 == n else ARCH[c2]) + "#" + a2
                aqui = " aqui" if (c2, a2) == (c, a) else ""
                de = f'<em>{lab} · desde {nodos[padre][2]}</em>' if padre is not None else '<em>punto de partida</em>'
                pasos.append(f'<a class="hito{aqui}" href="{href}"><small>Clase {c2}</small>{html.escape(nom)}{de}</a>')
            res[a] = res.get(a, "") + (f'<div class="cinta"><p><b>Conexión entre clases · {tit}.</b> {expl}</p><div>' + "".join(pasos) + '</div></div>')
    return res

def general():
    def L(n, a, t): return f'<a href="{ARCH[n]}#{a}">{t}</a>'
    matriz = [
     ("Posición (centro)", L(2,"signos","Signos")+" · "+L(2,"wil","Wilcoxon"), L(3,"signos","Signos")+" · "+L(3,"wil","Wilcoxon"), L(3,"mw","Mann-Whitney")+" · "+L(3,"fp","Fligner-Policello"),
        L(4,"kw","Kruskal-Wallis")+" · "+L(4,"med","Mediana")+" · "+L(4,"vdw","V. der Waerden")+" · "+L(4,"jt","Jonckheere"), L(4,"fri","Friedman")+" · "+L(4,"quade","Quade")+" · "+L(4,"page","Page")+" · "+L(4,"durbin","Durbin")+" · "+L(4,"sm","Skillings-Mack")),
     ("Dispersión", "—", L(3,"disp2","Grambsch · McCulloch"), L(3,"disp","Mood · Ansari-Bradley · Siegel-Tukey · Conover · Miller")+" · "+L(3,"moses","Moses"), L(4,"disp","Levene · Fligner-Killeen · Klotz · Conover"), "—"),
     ("Forma / distribución", L(2,"ks","KS · Lilliefors")+" · "+L(2,"colas","AD · CvM")+" · "+L(2,"norm","Shapiro…")+" · "+L(2,"sim","simetría"), "—", L(3,"forma","KS · Wald-Wolfowitz"), L(4,"ad","Anderson-Darling k"), "—"),
     ("Proporciones / conteos", L(1,"binomial","Binomial")+" · "+L(1,"gof","χ² bondad")+" · "+L(2,"chi","χ² Pearson"), L(1,"mcnemar","McNemar")+" · "+L(1,"sm","Stuart-Maxwell"), L(1,"homog","χ² homogeneidad")+" · "+L(1,"fisher","Fisher")+" · "+L(1,"mh","Mantel-Haenszel"),
        L(1,"homog","χ² homogeneidad"), L(4,"coch","Q de Cochran")),
     ("Azar y datos raros", L(2,"azar","Rachas · Bartels")+" · "+L(2,"atip","Grubbs · Dixon · Rosner"), "—", "—", "—", "—")]
    tabla = "".join("<tr><th>%s</th>%s</tr>" % (f[0], "".join(f"<td>{c}</td>" for c in f[1:])) for f in matriz)
    arboles = "".join(f'<h3>Clase {n} · {TITULO[n]} <a class="ir" href="{ARCH[n]}">abrir clase →</a></h3>{svg(n, ARCH[n])}' for n in ARBOL)
    pagina = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mapa del curso — Estadística No Paramétrica</title>
<style>
body{{margin:0;background:#fbfbfa;color:#1f2937;font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:28px 18px 80px}}
h1{{margin:0 0 4px;font-size:1.9rem}}h2{{margin:44px 0 8px;padding-top:16px;border-top:1px solid #e5e7eb}}h3{{margin:22px 0 6px;font-size:1.05rem}}
a{{color:#0f766e}}.scroll{{overflow-x:auto}}
table{{border-collapse:collapse;font-size:.88rem;min-width:900px}}th,td{{border:1px solid #e5e7eb;padding:8px 10px;vertical-align:top;text-align:left;background:#fff}}th{{background:#f3f4f6}}
ol.q{{background:#effaf7;border-radius:10px;padding:12px 16px 12px 36px}}
.fam{{background:#fff;border:1px solid #e5e7eb;border-radius:10px;padding:4px 16px 8px;margin:12px 0}}.fam h3{{margin:10px 0}}.fam p{{margin:8px 0;color:#475569;font-size:.92rem}}
.cadena{{display:flex;flex-wrap:wrap;align-items:center;gap:8px}}.paso{{border:1px solid #7cc4b8;background:#effaf7;border-radius:8px;padding:5px 12px;font-weight:600}}.paso small{{display:block;font-weight:400;color:#64748b}}.f{{color:#94a3b8;font-size:1.3rem}}
.ir{{font-size:.85rem;font-weight:400;margin-left:8px}}
</style></head><body><main>
<h1>Mapa del curso</h1>
<p>Cómo se conectan las pruebas de las cuatro clases. Cada nombre abre su explicación (deja este archivo en la misma carpeta que los HTML de las clases).</p>
<p>¿Quieres ir más allá? El <a href="material-extra.html">material extra</a> agrega p-valores exactos, potencia, estimación y comparaciones por pares. <a href="mas-alla.html">Más allá del curso</a> muestra qué temas siguen: modelos y A/B testing.</p>
<h2>Cómo se conectan las clases</h2>
<p>Cada franja es una misma idea; la flecha dice qué cambia al pasar de una prueba a la otra. Haz clic en una caja para ir a su explicación.</p>
{red()}
<h2>1. Tres preguntas para elegir</h2>
<ol class="q"><li><b>¿Cuántos grupos o mediciones?</b> Uno, dos o más de dos.</li><li><b>¿Son las mismas personas?</b> Pareadas/relacionadas o independientes.</li><li><b>¿Qué quieres comparar?</b> Centro, dispersión, forma, proporciones o relación.</li></ol>
<h2>2. El cuadro completo</h2>
<div class="scroll"><table><tr><th>Quiero comparar ↓</th><th>1 muestra</th><th>2 mediciones pareadas</th><th>2 grupos independientes</th><th>k grupos independientes</th><th>k mediciones relacionadas</th></tr>{tabla}</table></div>
<p><b>Relación entre dos variables</b> (una sola muestra, dos datos por persona): {L(1,"homog","χ² de independencia")} si son categóricas, {L(1,"asoc","φ, V de Cramér o C")} para medir su fuerza y {L(1,"corr","Spearman o Kendall")} si tienen orden.</p>
<h2>3. Árboles de decisión por clase</h2>
{arboles}
</main></body></html>'''
    dest = os.path.join(H, "mapa-general.html")
    import movil
    pagina = movil.adaptar(pagina)
    open(dest, "w", encoding="utf8").write(pagina)
    print(dest, os.path.getsize(dest) // 1024, "KB")

if __name__ == "__main__":
    general()
