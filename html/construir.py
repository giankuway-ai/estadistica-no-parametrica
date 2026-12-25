#!/usr/bin/env python3
"""Construye un HTML autocontenido por clase.

Uso:  python3 html/construir.py 1        (o 2, 3, 4; "extra" arma material-extra.html y uno por clase; "masalla" arma mas-alla.html)

- Ejecuta html/claseN.R con R (dentro de la carpeta de la clase, para que lea el .xlsx).
- Pega el código y la salida REAL de cada bloque en html/claseN.tpl.html.
- Debajo pone, cerrada, la versión en Python (html/claseN.py, mismas claves) con su salida real. Falla si falta alguna
  y avisa de los números de R que no salen en Python (necesita uv; "masalla" descarga datos la primera vez).
- Verifica con {{check:clave|texto}} que los números escritos a mano en la teoría
  aparezcan en la salida de R (si no, falla); {{checkpy:clave|texto}}, en la de Python.
- Convierte las fórmulas con KaTeX al construir (necesita node) y mete estilos y figuras dentro del archivo: se abre sin internet.
"""
import base64, html, json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = os.path.join(RAIZ, "html")
CLASES = {1: "01_datos-categoricos", 2: "02_bondad-de-ajuste-y-aleatoriedad",
          3: "03_pareadas-y-dos-independientes", 4: "04_varias-muestras-independientes"}


# temas del material extra que completan cada clase
EXTRA = {1: [("c1", "dónde leerlo y problemas de los libros resueltos"), ("spear", "p-valor exacto de Spearman"), ("coef", "gamma, tau-b, tau-c y Tschuprow"), ("parcial", "correlación parcial")],
         2: [("c2", "dónde leerlo y problemas de los libros resueltos"), ("rachas", "rachas exactas"), ("texacta", "Wilcoxon exacta"), ("potencia", "potencia de signos"), ("walsh", "estimar la mediana"), ("pitman", "eficiencia de Pitman")],
         3: [("c3", "dónde leerlo y problemas de los libros resueltos"), ("uexacta", "U exacta"), ("hl2", "cuánto se separan los grupos"), ("lepage", "Lepage: posición y dispersión a la vez")],
         4: [("c4", "dónde leerlo y problemas de los libros resueltos"), ("dunn", "qué grupos difieren (Dunn)"), ("nemenyi", "comparaciones después de Friedman")]}

EXTRA_CSS = """<style>
.cinta{border:1px solid #d8e2e0;background:#f6faf9;border-radius:10px;padding:8px 12px;margin:10px 0 14px}
.cinta p{margin:0 0 6px;font-size:.9rem}.cinta>div{display:flex;flex-wrap:wrap;gap:6px}
.cinta a.hito{display:block;border:1px solid #cbd5e1;background:#fff;border-radius:8px;padding:4px 10px;text-decoration:none;color:#1f2937;font-size:.86rem;font-weight:600;line-height:1.35}
.cinta a.hito small,.cinta a.hito em{display:block;font-style:normal;font-weight:400;color:#64748b;font-size:.72rem}
.cinta a.aqui{border:2px solid #0f766e;background:#e3f4f0}
details.res,details.ejemplo{border:1px solid #e2e8f0;border-radius:10px;background:#fff;margin:10px 0;padding:0 14px}
details.ejemplo{border-style:solid;border-left:4px solid #0f766e;background:#fcfdfd}
details.res{border-left:4px solid #94a3b8}
details.py{border:1px solid #e2e8f0;border-left:4px solid #3776ab;border-radius:10px;background:#fff;margin:10px 0;padding:0 14px}
details.py p{margin:8px 0;font-size:.86rem;color:#64748b}
details>summary{list-style:none;display:flex;align-items:center;gap:10px;margin:0 -14px;padding:10px 14px!important;cursor:pointer;user-select:none}
details>summary::-webkit-details-marker{display:none}
details>summary::before{content:"▸";font-size:1rem;color:#0f766e;transition:transform .15s}
details[open]>summary::before{transform:rotate(90deg)}
details>summary::after{content:"mostrar";margin-left:auto;font-size:.72rem;font-weight:400;color:#64748b;border:1px solid #cbd5e1;border-radius:99px;padding:0 9px}
details[open]>summary::after{content:"ocultar"}
details>summary:hover{background:#f1f5f4}details[open]>summary{border-bottom:1px solid #e2e8f0;margin-bottom:8px}
details[open]{padding-bottom:6px}
#todo{position:fixed;right:14px;bottom:14px;z-index:9;border:1px solid #0f766e;background:#0f766e;color:#fff;border-radius:99px;padding:8px 14px;font:600 13px system-ui;cursor:pointer;box-shadow:0 2px 8px #0003}
@media print{#todo{display:none}}
</style>"""
EXTRA_JS = """<script>(function(){var b=document.body.appendChild(document.createElement('button')),abierto=false;b.id='todo';b.type='button';b.textContent='Abrir todo';b.onclick=function(){abierto=!abierto;document.querySelectorAll('details').forEach(function(d){d.open=abierto});b.textContent=abierto?'Cerrar todo':'Abrir todo'}})();</script>
"""


def bloques(texto):
    """[(tipo, clave, codigo)] a partir de las marcas #@ clave ... #@ fin."""
    out, cur = [], None
    for linea in texto.splitlines():
        m = re.match(r"#@(fig)?\s*(\S+)$", linea)
        if m and m.group(2) != "fin":
            cur = [("fig" if m.group(1) else "code"), m.group(2), []]
        elif m and m.group(2) == "fin":
            out.append((cur[0], cur[1], "\n".join(cur[2]))); cur = None
        elif cur is not None:
            cur[2].append(linea)
    return out


def ejecutar(n, bl, carpeta):
    figs = os.path.join(H, "figs"); os.makedirs(figs, exist_ok=True)
    r = ['options(warn = 1, width = 88, OutDec = ".")']
    for tipo, clave, codigo in bl:
        r.append(f'cat("\\n@@@BEGIN {clave}\\n")')
        if tipo == "fig":
            codigo = codigo.replace('svg("figs/', f'svg("{figs}/')
            r.append("invisible(capture.output({\n" + codigo + "\n}))")
        else:
            r.append(codigo)
        r.append('cat("\\n@@@END\\n")')
    arch = os.path.join(H, f".run{n}.R")
    open(arch, "w", encoding="utf8").write("\n".join(r))
    p = subprocess.run(["Rscript", arch], cwd=carpeta, capture_output=True, text=True)
    os.remove(arch)
    if p.returncode:
        sys.exit("R falló:\n" + p.stdout[-1500:] + p.stderr[-1500:])
    salida = p.stdout + p.stderr
    res = {}
    for m in re.finditer(r"@@@BEGIN (\S+)\n(.*?)\n@@@END", salida, re.S):
        res[m.group(1)] = m.group(2).strip("\n")
    return res


def ejecutar_python(fuente, carpeta):
    p = subprocess.run(["uv", "run", "--quiet", "--script", os.path.join(H, "correr_python.py"), fuente], cwd=carpeta, capture_output=True, text=True, encoding="utf8")
    if p.returncode:
        sys.exit("Python falló:\n" + p.stderr[-1500:])
    return json.loads(p.stdout)


def ver_python(codigo, salida):
    """El desplegable «Ver en Python» que va debajo de cada bloque de R."""
    s = f'<details class="py"><summary><span>🐍 Ver en Python</span></summary>\n<pre class="codigo"><code>{html.escape(codigo.rstrip())}</code></pre>\n'
    if salida:
        azar = " Los números al azar de Python no son los de R: lo simulado cambia un poco, la conclusión no." if re.search(r"\brng\b|simula", codigo) else ""
        s += f'<p>Salida:{azar}</p>\n<pre class="salida"><code>{html.escape(salida)}</code></pre>\n'
    return s + "</details>"


NUMERO = re.compile(r"(?<![\w.])-?\d+\.\d+(?:e[+-]?\d+)?(?![\w])")
def sin_par(r, py):
    """Números con decimales de la salida de R que no aparecen en la de Python (sin mirar el signo)."""
    vals, mal = [abs(float(x)) for x in NUMERO.findall(py)] + [abs(float(x)) for x in re.findall(r"(?<![\w.])\d+(?![\w.])", py)], []
    for x in NUMERO.findall(r):
        base, _, e = x.partition("e"); v = abs(float(x)); d = len(base.partition(".")[2])
        if not any(abs(v - p) <= .51*10**(int(e or 0) - d) + v*2e-6 for p in vals): mal.append(x)
    return mal


def katex_css():
    css = open(os.path.join(H, "vendor/katex.min.css"), encoding="utf8").read()
    def fuente(m):
        f = os.path.join(H, "vendor/fonts", os.path.basename(m.group(1)))
        b = base64.b64encode(open(f, "rb").read()).decode()
        return f"url(data:font/woff2;base64,{b}) format('woff2')"
    # solo woff2 (los navegadores actuales); se descartan woff y ttf
    css = re.sub(r"url\((fonts/[^)]+\.woff2)\) format\(\"woff2\"\)", fuente, css)
    css = re.sub(r",url\(fonts/[^)]+\) format\(\"(?:woff|truetype)\"\)", "", css)
    return css


def main(n):
    extra_ = n == "extra"                    # complemento de las cuatro clases
    aparte = extra_ or n == "masalla"        # páginas que no son de una clase
    fuente = n if aparte else f"clase{n}"
    carpeta = os.path.join(RAIZ, "clases", "" if aparte else CLASES[n])
    bl = bloques(open(os.path.join(H, fuente + ".R"), encoding="utf8").read())
    if n == "masalla":                       # grupos que no dependen entre sí (cada uno fija su semilla): van en paralelo
        from concurrent.futures import ThreadPoolExecutor
        grupo = lambda k: k if k in ("m_drift", "m_conf", "a_mw", "a_razon", "a_peek") else k[:2]
        with ThreadPoolExecutor(4) as ex:
            partes = ex.map(lambda g: ejecutar(n + g, [b for b in bl if b[1] == "prep" or grupo(b[1]) == g], carpeta), sorted({grupo(b[1]) for b in bl} - {"pr"}))
            res = {k: v for parte in partes for k, v in parte.items()}
    else:
        res = ejecutar(n, bl, carpeta)
    codigo = {c: k for t, c, k in bl if t == "code"}
    tpl = open(os.path.join(H, fuente + ".tpl.html"), encoding="utf8").read()
    pyt = {c: k for _, c, k in bloques(open(os.path.join(H, fuente + ".py"), encoding="utf8").read())}
    if set(pyt) != set(codigo):
        sys.exit(f"Bloques sin su par en Python: {sorted(set(codigo) - set(pyt))}; sobran en Python: {sorted(set(pyt) - set(codigo))}")
    res_py = ejecutar_python(fuente, carpeta)
    for k in codigo:
        mal = sin_par(res.get(k, ""), res_py[k])
        if mal: print(f"  {fuente} {k}: R da {' '.join(mal[:9])} y no sale en Python")

    errores, tpl0 = [], tpl
    def sub(m):
        tipo, clave, extra = m.group(1), m.group(2), m.group(3)
        if tipo == "code":
            solo = "" if f"{{{{out:{clave}}}}}" in tpl0 else ver_python(pyt[clave], res_py[clave])
            return f'<pre class="codigo"><code>{html.escape(codigo[clave])}</code></pre>{solo}'
        if tipo == "out":
            if clave not in res: errores.append(f"sin salida: {clave}"); return ""
            return f'<details class="res"><summary>Ver salida de R</summary><pre class="salida"><code>{html.escape(res[clave])}</code></pre></details>{ver_python(pyt[clave], res_py[clave])}'
        if tipo == "fig":
            svg = open(os.path.join(H, "figs", clave + ".svg"), encoding="utf8").read()
            svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
            # los SVG de R reusan los mismos id (glyph0-1...): sin prefijo, chocan entre figuras
            svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{clave}-{m.group(1)}"', svg)
            svg = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{clave}-{m.group(1)}"', svg)
            svg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{clave}-{m.group(1)})', svg)
            return f'<figure>{svg}<figcaption>{extra or ""}</figcaption></figure>'
        if tipo == "checkpy":
            if extra not in res_py.get(clave, ""): errores.append(f"{clave} (Python): no aparece «{extra}»")
            return ""
        if tipo == "check":
            if extra not in res.get(clave, ""): errores.append(f"{clave}: no aparece «{extra}»")
            return ""
    tpl = re.sub(r"\{\{(code|out|fig|checkpy|check):([^}|]+)(?:\|([^}]*))?\}\}", sub, tpl)
    if errores:
        sys.exit("Números que no coinciden con la salida de R:\n  " + "\n  ".join(errores))

    sys.path.insert(0, H); import mapas, movil
    if not aparte:
        tpl = tpl.replace("{{mapa}}", mapas.svg(n))
        temas = " · ".join(f'<a href="material-extra-clase-{n}.html#{a}">{t}</a>' for a, t in EXTRA[n])
        tpl = tpl.replace("</header>", f'<div class="caja"><b class="t">Para profundizar</b><p>En el <a href="material-extra-clase-{n}.html">material extra de esta clase</a>: {temas}.</p></div>\n</header>', 1)
    if extra_:
        for nombre, pagina in partir(tpl).items():
            terminar(pagina, nombre, movil)
        return
    for ancla, cinta in mapas.cintas(n).items():
        tpl, k = re.subn(rf'(<h2 id="{ancla}">.*?</h2>)', lambda m: m.group(1) + cinta, tpl, count=1, flags=re.S)
        if not k: sys.exit(f"conexión sin sección: {ancla}")
    terminar(tpl, "mas-alla.html" if aparte else f"clase-{CLASES[n]}.html", movil)


TITULOS = {1: ("Datos categóricos", "5 problemas"), 2: ("Una muestra", "8 problemas"), 3: ("Pareadas y dos muestras", "6 problemas"), 4: ("Tres o más grupos", "5 problemas")}
RESUMEN = {1: "Dónde leer cada prueba, empates en Spearman y Kendall, el p-valor exacto de la χ² y de Spearman, gamma y sus parientes, y correlación parcial.",
           2: "Tendencia, empates y ceros en Wilcoxon, la trampa de KS, rachas exactas, potencia, cómo estimar la mediana y eficiencia de Pitman.",
           3: "Empates en Mann-Whitney, rachas contra rangos, Mood, U exacta, cuánto se separan dos grupos y Lepage.",
           4: "Empates en Kruskal-Wallis y Friedman, Jonckheere, Cochran exacta y qué grupos difieren."}


def trozos_extra(tpl):
    """El cuerpo del material extra, en cuatro partes: una por clase."""
    return re.split(r"<!-- complemento [234] -->", tpl.split("<!-- complemento 1 -->", 1)[1].split('<h2 id="fuentes">', 1)[0])


def partir(tpl):
    """Una página por clase y una portada. Los enlaces #ancla a otra clase pasan a apuntar a su archivo."""
    ini, resto = tpl.split("<!-- complemento 1 -->", 1)
    fin = resto.split('<h2 id="fuentes">', 1)[1]
    fin = '<h2 id="fuentes">' + fin
    trozos = trozos_extra(tpl)
    assert len(trozos) == 4
    antes, hoja = ini.split("</header>", 1)
    codigo = {c: k for t, c, k in bloques(open(os.path.join(H, "extra.R"), encoding="utf8").read())}
    pyt = {c: k for _, c, k in bloques(open(os.path.join(H, "extra.py"), encoding="utf8").read())}
    arch = {i: f"material-extra-clase-{i}.html" for i in TITULOS}
    pag, donde = {}, {"hoja": "material-extra.html"}
    for i, c in enumerate(trozos, 1):
        donde.update({a: arch[i] for a in re.findall(r'\sid="([^"]+)"', c)})
        cab, k = re.subn(r"<h1>.*?</h1>\n<p>.*?</p>", f"<h1>Material extra · Clase {i}. {TITULOS[i][0]}</h1>\n<p>{RESUMEN[i]}</p>", antes, flags=re.S); assert k == 1
        cab = re.sub(r"<title>.*?</title>", f"<title>Material extra, clase {i} — Estadística No Paramétrica</title>", cab)
        otras = " · ".join(f"<b>Clase {j}</b>" if j == i else f'<a href="{arch[j]}">Clase {j}</a>' for j in arch)
        prep = html.escape(codigo["prep"] + "\n" + codigo[f"prep{i}"].rstrip())
        pag[arch[i]] = (cab + f'<p>Completa a la <a href="clase-{CLASES[i]}.html">clase {i}</a>. Material extra: {otras} · <a href="material-extra.html">portada</a></p>\n</header>\n'
                        + f'<details class="res"><summary><span>Paquetes, datos y funciones que usa esta página</span></summary>\n<p>El directorio de trabajo es la carpeta <code class="i">clases</code>.</p>\n<pre class="codigo"><code>{prep}</code></pre>\n</details>\n' + ver_python(pyt["prep"] + "\n\n" + pyt[f"prep{i}"], "").replace("Ver en Python", "Lo mismo, para Python") + "\n" + c + fin)
    lista = "<ul>\n" + "".join(f'<li><a href="{arch[i]}"><b>Clase {i}. {t}</b></a>, {p} de los libros. {RESUMEN[i]}</li>\n' for i, (t, p) in TITULOS.items()) + "</ul>"
    viejas = "{" + ",".join(f'"{a}":"{f}"' for a, f in donde.items() if a != "hoja") + "}"
    salto = "<script>(function(){var d=" + viejas + ",a=location.hash.slice(1);if(d[a])location.replace(d[a]+'#'+a)})();</script>\n"
    pag["material-extra.html"] = antes + "</header>\n" + hoja.replace("{{indice}}", lista) + fin.replace("</body>", salto + "</body>")
    for f in pag:
        propias = set(re.findall(r'\sid="([^"]+)"', pag[f]))
        pag[f] = re.sub(r'href="#([^"]+)"', lambda m: m[0] if m[1] in propias else f'href="{donde[m[1]]}#{m[1]}"', pag[f])
    return pag


def terminar(tpl, nombre, movil):
    tpl = tpl.replace("</head>", EXTRA_CSS + "</head>").replace("</body>", EXTRA_JS + "</body>")
    tpl = tpl.replace("/*KATEX_CSS*/", katex_css())
    tpl = movil.adaptar(movil.indice(tpl))
    p = subprocess.run(["node", os.path.join(H, "prerender.js")], input=tpl, capture_output=True, text=True, encoding="utf8")
    if p.returncode:
        sys.exit("KaTeX falló:\n" + p.stderr[-1500:])
    tpl = p.stdout
    destino = os.path.join(H, nombre)
    open(destino, "w", encoding="utf8").write(tpl)
    print(f"{destino}  {os.path.getsize(destino)//1024} KB")


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "1"
    main(a if a in ("extra", "masalla") else int(a))
