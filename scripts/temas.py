"""Mapa «del curso a todo lo que sigue» y sus tablas, desde el mismo temas.json de los KPIs.

Uso: python3 scripts/temas.py (lee scripts/temas.json)
Escribe assets/mapa.svg y su versión de celular. Si hay "temas_en": "pagina.md", rellena ahí
lo que esté entre <!-- temas --> y <!-- /temas -->. Si una unidad tiene "pagina", rellena ahí <!-- ahondar -->.

Campos que agrega a los de inventario.py (los del profesor solo necesitan "tema"):
 general  "marca": {"letra": "M", "emoji": "Ⓜ️", "significa": "suele necesitar MCMC"}      opcional
 unidad   "color": "#4ade80"                                                       opcional
          "ramas": {"Comparar grupos": {"sale": "3b 4a", "meta": "comparar...", "practica": "..."}}
 tema     "rama": "Comparar grupos", "pregunta": "¿...?", "corto": "Comparar|grupos",
          "fuentes": [["Corzo, 5.2, p. 80", "https://..."]], "marca": true
Códigos: 3b es el segundo tema del profesor en la unidad 3; 3.2 es el segundo tema extra.
"""
import json, os, re, sys
from pathlib import Path
from posixpath import dirname, relpath
from textwrap import wrap

RAIZ = Path(__file__).resolve().parent.parent
D = json.loads(Path(RAIZ / 'scripts/temas.json').read_text(encoding='utf-8'))
CARPETA, MARCA, MAPA = D.get('carpeta', 'assets'), D.get('marca'), D.get('mapa', 'mapa')
TXT, GRIS, FONDO, CAJA = '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
COLORES = ['#fb923c', '#facc15', '#4ade80', '#c084fc', '#f87171', '#22d3ee', '#f472b6', '#a3e635', '#2dd4bf', '#818cf8', '#94a3b8']
PASO, TOPE = 118, 8
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('"', '&quot;')
letra = lambda i: 'abcdefghijklmnopqrstuvwxyz'[i]
web = lambda u: bool(re.match('https?://', u))
corto = lambda x: x['corto'].split('|') if x.get('corto') else wrap(x['tema'], 15, break_long_words=False)

U, CODIGO, errores = [], {}, []
for k, u in enumerate(D['unidades'], 1):
    profe = [x for x in u['temas'] if x['estado'] == 'profesor']
    CODIGO.update({f'{k}{letra(i)}': (x['tema'], k) for i, x in enumerate(profe)})
    ramas = {}
    for x in u['temas']:
        if x['estado'] == 'profesor': continue
        for c in ('rama', 'pregunta', 'fuentes'):
            if not x.get(c): errores.append(f"{x['tema']}: falta «{c}»")
        ramas.setdefault(x.get('rama', ''), []).append(x)
    U.append({'k': k, 'nombre': u['nombre'], 'color': u.get('color', COLORES[(k - 1) % len(COLORES)]), 'profe': profe, 'ramas': ramas, 'info': u.get('ramas', {}), 'nueva': u.get('nueva')})
for u in U:
    for r in u['ramas']:
        sale = u['info'].get(r, {}).get('sale', '').split()
        if not sale: errores.append(f"rama «{r}»: falta de qué tema del curso «sale»")
        errores += [f"rama «{r}»: el código {c} no existe" for c in sale if c not in CODIGO]
if errores: sys.exit('Completa el inventario:\n  ' + '\n  '.join(errores))
VISTO, EXTRA = len(CODIGO), sum(len(v) for u in U for v in u['ramas'].values())
ALT = esc(f'{VISTO} temas vistos en el curso y {EXTRA} para seguir: ' + '; '.join(f"{u['nombre']}, " + ', '.join(u['ramas']) for u in U if u['ramas']))


def t(x, y, s, c=TXT, f=13, b=False, a='start', crudo=False):
    return f'<text x="{x:g}" y="{y:g}" fill="{c}" font-size="{f}" text-anchor="{a}"' + (' font-weight="700"' if b else '') + f'>{s if crudo else esc(s)}</text>'


def placa(x, y, col, cod):
    a = 24 + 6 * len(cod)
    return f'<rect x="{x-a/2:g}" y="{y-12}" width="{a}" height="24" rx="6" fill="{col}"/>' + t(x, y + 5, cod, FONDO, 13.5, True, 'middle')


def eme(x, y): return f'<circle cx="{x}" cy="{y}" r="8" fill="{TXT}" stroke="{CAJA}" stroke-width="2"/>' + t(x, y + 4, MARCA['letra'], FONDO, 11, True, 'middle')


def punto(x, y, n, col, tema):
    aqui = tema['estado'] != 'enlace'
    return (f'<circle cx="{x}" cy="{y}" r="12" fill="{col if aqui else FONDO}" stroke="{col}" stroke-width="2.5"/>' + t(x, y + 4.5, n, FONDO if aqui else TXT, 12.5, True, 'middle')
            + (eme(x + 17, y - 12) if MARCA and tema.get('marca') else ''))


def titulo_rama(x, y, u, r, f=13.5):
    de = ' '.join(f'<tspan fill="{U[CODIGO[c][1]-1]["color"]}">{c}</tspan>' for c in u['info'][r]['sale'].split())
    return t(x, y, f'{esc(r)} <tspan fill="{TXT}">←</tspan> {de}', GRIS, f, True, crudo=True)


def leyenda(x, y, cel):
    s = placa(x + 15, y - 5, TXT, '2a') + t(x + 38, y, 'lo enseña el profesor', GRIS, 14)
    x2, y2 = (x, y + 28) if cel else (x + 200, y)
    s += f'<circle cx="{x2+9}" cy="{y2-5}" r="8" fill="{GRIS}"/>' + t(x2 + 25, y2, 'extra, para leer aquí', GRIS, 14)
    x3, y3 = (x, y + 56) if cel else (x + 380, y)
    s += f'<circle cx="{x3+9}" cy="{y3-5}" r="8" fill="{FONDO}" stroke="{GRIS}" stroke-width="2"/>' + t(x3 + 25, y3, 'extra, con enlace a su fuente', GRIS, 14)
    x4, y4 = (x, y + 84) if cel else (x + 615, y)
    s += t(x4, y4, f'<tspan fill="{TXT}" font-weight="700">← 2a</tspan>  sale de ese tema', GRIS, 14, crudo=True)
    if MARCA: xx, yy = (x, y + 112) if cel else (x, y + 27); s += eme(xx + 9, yy - 5) + t(xx + 25, yy, MARCA['significa'], GRIS, 14)
    return s


def guarda(archivo, w, h, s):
    (RAIZ / CARPETA).mkdir(exist_ok=True)
    (RAIZ / CARPETA / archivo).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:g}" font-family="system-ui,sans-serif">\n<title>{ALT}</title>\n<rect width="{w}" height="{h:g}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(s) + '\n</svg>\n', encoding='utf-8')


def caja(x, y, w, h, col): return f'<rect x="{x}" y="{y:g}" width="{w}" height="{h:g}" rx="14" fill="{CAJA}" stroke="{col}" stroke-opacity=".45"/>'


def escritorio():
    w, x0, y = 1000, 28, 150 + (27 if MARCA else 0)
    s = [t(x0, 42, D.get('titulo', 'Del curso a todo lo que sigue'), TXT, 24, True), t(x0, 70, f'{VISTO} temas que enseña el profesor y {EXTRA} para seguir', GRIS, 15), leyenda(x0, 106, False)]
    alto = lambda grupo: 50 + 16 * max(len(corto(x)) for x in grupo)
    for u in U:
        col, c, y0 = u['color'], [], y
        c.append(t(x0 + 4, y + 12, f"{u['k']}. {u['nombre']}", col, 18, True))
        if u['nueva']: c.append(t(w - x0 - 4, y + 12, 'no está en el curso', GRIS, 14, a='end'))
        y += 26
        for i in range(0, len(u['profe']), TOPE):
            g = u['profe'][i:i + TOPE]; yl = y + 36; a = x0 + 59; h = alto(g) + 6
            c += [f'<rect x="{x0-4}" y="{y-3}" width="{w-2*x0+8}" height="{h}" rx="10" fill="{col}" fill-opacity=".1"/>', t(a - 52, y + 13, 'Del profesor', col, 13.5, True) if not i else '',
                  f'<path d="M{a},{yl}H{a+PASO*(len(g)-1)}" stroke="{col}" stroke-width="4"/>']
            for j, x in enumerate(g):
                c.append(placa(a + PASO * j, yl, col, f"{u['k']}{letra(i+j)}")); c += [t(a + PASO * j, yl + 29 + 16 * q, l, a='middle') for q, l in enumerate(corto(x))]
            y += h + 8
        # tramos de rama: cada uno ocupa sus temas, o más si el título es largo
        tramos = []
        n = 0
        for r, ts in u['ramas'].items():
            for i in range(0, len(ts), TOPE):
                g = ts[i:i + TOPE]; largo = len(r) + 3 + len(u['info'][r]['sale'])
                tramos.append((r, g, n, min(TOPE, max(len(g), -(-(largo * 8 + 14) // PASO))))); n += len(g)
        filas = []
        for tr in tramos:
            if not filas or sum(q[3] for q in filas[-1]) + tr[3] > TOPE: filas.append([])
            filas[-1].append(tr)
        for f in filas:
            cc, yl = 0, y + 36
            for r, g, n0, cols in f:
                a = x0 + PASO * cc + 59
                c += [titulo_rama(a - 52, y + 13, u, r), f'<path d="M{a},{yl}H{a+PASO*(len(g)-1)}" stroke="{col}" stroke-width="4" opacity=".7"/>']
                for j, x in enumerate(g):
                    c.append(punto(a + PASO * j, yl, n0 + j + 1, col, x)); c += [t(a + PASO * j, yl + 29 + 16 * q, l, a='middle') for q, l in enumerate(corto(x))]
                cc += cols
            y += max(alto(g) for _, g, _, _ in f) + 14
        s += [caja(x0 - 12, y0 - 14, w - 2 * x0 + 24, y - y0 + 8, col)] + c
        y += 22
    guarda(MAPA + '.svg', w, y - 6, s)


def celular():
    w, x0, y = 440, 20, 200 + (28 if MARCA else 0)
    s = [t(x0, 38, D.get('titulo', 'Del curso a todo lo que sigue'), TXT, 21, True), t(x0, 62, f'{VISTO} temas del profesor y {EXTRA} para seguir', GRIS, 15), leyenda(x0, 94, True)]

    def columnas(c, ts, y, col, dibujar, op):
        m = -(-len(ts) // 2); hh = 46 if max(len(corto(x)) for x in ts) < 3 else 58
        for xs, q in ((x0 + 16, m), (x0 + 216, len(ts) - m)):
            if q > 1: c.append(f'<path d="M{xs},{y}V{y+(q-1)*hh}" stroke="{col}" stroke-width="4" opacity="{op}"/>')
        for i, x in enumerate(ts):
            xs, ys, ls = x0 + 16 + 200 * (i // m), y + hh * (i % m), corto(x)
            c.append(dibujar(xs, ys, i, x)); c += [t(xs + 27, ys + 5 + 17 * (q - (len(ls) - 1) / 2), l, TXT, 14.5) for q, l in enumerate(ls)]
        return y + (m - 1) * hh + (26 if hh == 46 else 34)
    for u in U:
        col, c, y0, n = u['color'], [], y, 0
        ls = wrap(f"{u['k']}. {u['nombre']}", 38)
        c += [t(x0 + 2, y + 26 + 22 * q, l, col, 18, True) for q, l in enumerate(ls)]; y += 26 + 22 * (len(ls) - 1)
        if u['nueva']: c.append(t(x0 + 2, y + 20, 'no está en el curso', GRIS, 14)); y += 20
        if u['profe']:
            c.append(t(x0 + 2, y + 28, 'Del profesor', col, 14, True)); y = columnas(c, u['profe'], y + 58, col, lambda a, b, i, x: placa(a, b, col, f"{u['k']}{letra(i)}"), 1)
        for r, ts in u['ramas'].items():
            c.append(titulo_rama(x0 + 2, y + 22, u, r, 14 if len(r) < 40 else 12.5)); y = columnas(c, ts, y + 52, col, lambda a, b, i, x, n=n: punto(a, b, n + i + 1, col, x), .7); n += len(ts)
        s += [caja(8, y0, w - 16, y - y0 + 6, col)] + c
        y += 20
    guarda(MAPA + '-celular.svg', w, y, s)


def tablas(pag):
    va = lambda r: r if web(r) or r.startswith('#') else relpath(r, dirname(pag) or '.')
    s = ''
    for u in U:
        if not u['ramas']: continue
        ts = [x for v in u['ramas'].values() for x in v]; aqui = sum(x['estado'] != 'enlace' for x in ts); n = 0
        s += f"<details>\n<summary><b>{u['k']}. {esc(u['nombre'])}</b>: {len(ts)} tema{'s' * (len(ts) != 1)}" + (f', {aqui} con 📗' if aqui else '') + '</summary>\n\n'
        if u['profe']: s += '**Lo enseña el profesor:** ' + ' · '.join(f"**{u['k']}{letra(i)}** " + (f"[{x['tema']}]({va(x['enlace'])})" if x.get('enlace') else x['tema']) for i, x in enumerate(u['profe'])) + '.\n\n'
        for r, v in u['ramas'].items():
            i = u['info'][r]
            s += f"**{r}.** Sale de " + ' y '.join(', '.join(f'{c} ({CODIGO[c][0]})' for c in i['sale'].split()).rsplit(', ', 1)) + '.' + (f" Al terminar puedes {i['meta']}." if i.get('meta') else '') + '\n\n| | Tema | Qué responde | Empieza por | Además |\n|---|---|---|---|---|\n'
            for x in v:
                n += 1; f = [f'[{a}]({va(b)})' for a, b in x['fuentes']]
                if x['estado'] != 'enlace': f.insert(1, f"**[{'ejercicios' if x['estado'] == 'ejercicios' else 'leer aquí'}]({va(x['enlace'])})**")
                s += f"| {u['k']}.{n} | {'📗 ' if x['estado'] != 'enlace' else ''}**{x['tema']}**" + (f" {MARCA.get('emoji', MARCA['letra'])}" if MARCA and x.get('marca') else '') + f" | {x['pregunta']} | {f[0]} | {' · '.join(f[1:]) or '-'} |\n"
            s += '\n' + (f"*Para practicar al terminar:* {i['practica']}.\n\n" if i.get('practica') else '')
        s += '</details>\n\n'
    p = RAIZ / pag
    doc, k = re.subn(r'(<!-- temas -->\n).*?(<!-- /temas -->)', lambda m: m[1] + '\n' + s + m[2], p.read_text(encoding='utf-8'), flags=re.S)
    if k != 1: sys.exit(f'{pag}: faltan las marcas <!-- temas --> y <!-- /temas -->')
    p.write_text(doc, encoding='utf-8')


def ahondar(u):
    # en la página de cada clase: sus temas extra que solo tienen enlace
    filas = ''.join(f"| **{x['tema']}** | {x['pregunta']} | {' · '.join(f'[{a}]({b})' for a, b in x['fuentes'])} |\n" for x in u['temas'] if x['estado'] == 'enlace')
    p = RAIZ / u['pagina']
    doc, k = re.subn(r'(<!-- ahondar -->\n).*?(<!-- /ahondar -->)', lambda m: m[1] + '\n| Prueba | Qué responde | Dónde estudiarla |\n|---|---|---|\n' + filas + '\n' + m[2], p.read_text(encoding='utf-8'), flags=re.S)
    if k != 1: sys.exit(f"{u['pagina']}: faltan las marcas <!-- ahondar --> y <!-- /ahondar -->")
    p.write_text(doc, encoding='utf-8')


escritorio(); celular()
for u in D['unidades']:
    if u.get('pagina'): ahondar(u)
if D.get('temas_en'): tablas(D['temas_en'])
print(ALT)
