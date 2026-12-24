"""KPIs de cuánto hay para estudiar: tarjetas y barras por unidad, y la sección de la portada.

Uso: python3 scripts/inventario.py (lee scripts/temas.json)
Escribe assets/inventario.svg y assets/inventario-celular.svg, y rellena lo que hay entre
<!-- inventario --> y <!-- /inventario --> en cada página de "paginas".

{
 "unidad": ["clase", "clases"],            cómo se llaman las partes del curso
 "carpeta": "assets",                      opcional: dónde van los gráficos
 "paginas": {"README.md": "mas-alla.html"},  página: a dónde lleva el clic
 "unidades": [
  {"nombre": "Datos categóricos", "nueva": false,
   "temas": [{"tema": "McNemar", "estado": "profesor"},
             {"tema": "Comparar modelos", "estado": "aqui", "enlace": "mas-alla.html#m2"},
             {"tema": "CUPED", "estado": "enlace", "enlace": "https://..."}],
   "material": [["ejercicios de libros", "https://..."]]}]
}
"papers": "guia/papers.md" (opcional) agrega una tarjeta que cuenta las filas «| año | ...» de esa página; no se suman a los temas.
"nueva": true si la unidad no está en el curso. Estados: profesor, aqui, ejercicios, enlace.
Las rutas van desde la raíz de la repo. Todo tema extra necesita su enlace: así el número se puede comprobar.
"""
import json, os, re, sys
from pathlib import Path
from posixpath import dirname, relpath

RAIZ = Path(__file__).resolve().parent.parent
D = json.loads(Path(RAIZ / 'scripts/temas.json').read_text(encoding='utf-8'))
UNA, VARIAS = D['unidad']; MASC = D.get('masculino', VARIAS[-2] == 'o'); CARPETA = D.get('carpeta', 'assets')
TXT, GRIS, FONDO, CAJA = '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
PROFE, AQUI, FUERA, PAPER = '#4ade80', '#60a5fa', '#8b949e', '#c084fc'
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('"', '&quot;')
web = lambda u: bool(re.match('https?://', u))

FILAS, SOLO_EJ, errores = [], 0, []
for i, u in enumerate(D['unidades'], 1):
    c = dict.fromkeys(('profesor', 'aqui', 'ejercicios', 'enlace'), 0); vistos = set()
    for x in u['temas']:
        e, v = x.get('estado'), x.get('enlace', '')
        if e not in c: errores.append(f"{x['tema']}: estado «{e}» no existe"); continue
        if x['tema'] in vistos: errores.append(f"{x['tema']}: repetido en {u['nombre']}")
        vistos.add(x['tema']); c[e] += 1
        if e == 'enlace' and not web(v): errores.append(f"{x['tema']}: es «enlace» y no lleva a una fuente en internet")
        if e in ('aqui', 'ejercicios') and not (web(v) or v and (RAIZ / v.split('#')[0]).exists()): errores.append(f"{x['tema']}: dice estar aquí, pero no existe «{v}»")
    if u.get('nueva') and c['profesor']: errores.append(f"{u['nombre']}: es nueva y tiene temas del profesor")
    SOLO_EJ += c['ejercicios']
    FILAS.append((i, u['nombre'], c['profesor'], c['aqui'] + c['ejercicios'], c['enlace'], u.get('material', []), bool(u.get('nueva'))))
if [f[6] for f in FILAS] != sorted(f[6] for f in FILAS): errores.append('las unidades nuevas van al final')
if errores: sys.exit('Corrige el inventario:\n  ' + '\n  '.join(errores))
VISTO, LEER, ENLACE = (sum(f[k] for f in FILAS) for k in (2, 3, 4))
TODO, NUEVAS = VISTO + LEER + ENLACE, sum(f[6] for f in FILAS)
ANIOS = [int(a) for a in re.findall(r'(?m)^\| (\d{4}) \|', (RAIZ / D['papers']).read_text(encoding='utf-8'))] if D.get('papers') else []
plural = lambda n, s: f'{n} {s}' + ('' if n == 1 else 's')
ALT = esc(f'{TODO} temas en {len(FILAS)} {VARIAS}: {VISTO} del profesor, {LEER} extra para leer aquí y {ENLACE} extra con enlace a su fuente. ' + '; '.join(f'{f[1]}: {f[2]}, {f[3]} y {f[4]}' for f in FILAS) + (f'. Aparte, {len(ANIOS)} papers de {min(ANIOS)} a {max(ANIOS)}' if ANIOS else ''))


def t(x, y, s, c=TXT, f=15, b=False, a='start'):
    return f'<text x="{x:g}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=" + chr(34) + "700" + chr(34) if b else ""}>{esc(s)}</text>'


def tramo(x, y, w, h, n, col):
    hueco = col == FUERA
    return (f'<rect x="{x+1:.1f}" y="{y+1}" width="{w-2:.1f}" height="{h-2}" rx="4" fill="{CAJA if hueco else col}"' + (f' stroke="{col}" stroke-width="1.5" stroke-dasharray="4 3"' if hueco else '') + '/>'
            + t(x + w / 2, y + h / 2 + 5, n, TXT if hueco else FONDO, 14, True, 'middle'))


parte = lambda n: f'{100 * n / TODO:.0f} % del total'
KPIS = [(len(FILAS), VARIAS, f'{len(FILAS)-NUEVAS} del curso, {plural(NUEVAS, "nuevo" if MASC else "nueva")}' if NUEVAS else 'del curso', TXT), (TODO, 'temas', 'para estudiar', TXT),
        (VISTO, 'del profesor', parte(VISTO), PROFE), (LEER, 'para leer aquí', parte(LEER), AQUI), (ENLACE, 'con enlace', parte(ENLACE), FUERA)]
if ANIOS: KPIS.append((len(ANIOS), 'papers', f'de {min(ANIOS)} a {max(ANIOS)}', PAPER))
largo = max(len(f'{f[0]}. {f[1]}') for f in FILAS)


def dibuja(archivo, w, cel):
    s = []
    for i, (n, a, b, col) in enumerate(KPIS):
        if cel: cw = 195 if i < 2 else 126; x, y = (20 + i * 205, 20) if i < 2 else (20 + (i - 2) * 137, 132)
        elif ANIOS: cw = 160 if i == 0 else 132; x, y = 20 if i == 0 else 188 + (i - 1) * 140, 20
        else: cw = 164; x, y = 20 + i * 174, 20
        if cel and i == 5:      # en el celular, los papers van en una franja propia
            s.append(f'<rect x="20" y="244" width="400" height="62" rx="12" fill="{CAJA}"/>' + t(34, 287, n, col, 36, True) + t(92, 271, a, TXT, 14, True) + t(92, 291, b, GRIS, 13)); continue
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="102" rx="12" fill="{CAJA}"' + (f' stroke="{col}" stroke-width="1.5" stroke-dasharray="4 3"' if col == FUERA else '') + '/>'
                 + t(x + 14, y + 44, n, TXT if col == FUERA else col, 36, True) + t(x + 14, y + 69, a, TXT, 14, True) + t(x + 14, y + 89, b, GRIS, 13))
    y = (268 + 74 * bool(ANIOS)) if cel else 156
    x0 = 20 if cel else max(150, min(400, 40 + int(largo * 8.2)))
    k = (w - x0 - (20 if cel else 70)) / max(1, max(sum(f[2:5]) for f in FILAS))
    grupo = None
    for i, nom, *ns, _, nueva in FILAS:
        if nueva != grupo:
            if grupo is not None: y += 16
            grupo = nueva
            s.append(t(20, y, f'{VARIAS.capitalize()} nuev{"o" if MASC else "a"}s, que el curso no tiene' if nueva else f'{VARIAS.capitalize()} del curso', GRIS, 14, True)); y += 14
        if cel: s.append(t(20, y + 14, f'{i}. {nom}') + t(w - 20, y + 14, plural(sum(ns), 'tema'), GRIS, 14, a='end')); y += 22
        else: s.append(t(20, y + 19, f'{i}. {nom}') + t(w - 20, y + 19, sum(ns), GRIS, 15, True, 'end'))
        x = x0
        for n, col in zip(ns, (PROFE, AQUI, FUERA)):
            if n: s.append(tramo(x, y, n * k, 26, n, col)); x += n * k
        y += 40 if cel else 34
    (RAIZ / CARPETA).mkdir(exist_ok=True)
    (RAIZ / CARPETA / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {y+8}" font-family="system-ui,sans-serif">\n<title>{ALT}</title>\n'
        f'<rect width="{w}" height="{y+8}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(s) + '\n</svg>\n', encoding='utf-8')


dibuja('inventario.svg', 900, False); dibuja('inventario-celular.svg', 440, True)
for pag, destino in D['paginas'].items():
    desde = lambda r: r if web(r) or r.startswith('#') else relpath(r, dirname(pag) or '.')
    img = desde(f'{CARPETA}/inventario')
    txt = f'<a href="{desde(destino)}">\n<picture>\n<source media="(max-width: 600px)" srcset="{img}-celular.svg">\n<img src="{img}.svg" width="100%" alt="{ALT}">\n</picture>\n</a>\n\n'
    txt += f'- **Del profesor ({VISTO}):** lo que enseña el curso. Es lo primero.\n'
    if LEER: txt += f'- **Extra, para leer aquí ({LEER}):** ' + (f'{LEER - SOLO_EJ} con explicación o casos resueltos y {SOLO_EJ} solo con ejercicios resueltos.\n' if SOLO_EJ else 'con explicación o casos resueltos.\n')
    if ENLACE: txt += f'- **Extra, con enlace a su fuente ({ENLACE}):** aquí está la pregunta que responde y dónde estudiarla.\n'
    if ANIOS: txt += f'- **[Papers]({desde(D["papers"])}) ({len(ANIOS)}):** de dónde salen las pruebas y qué se investiga hoy. Van aparte: no se suman a los {TODO} temas.\n'
    if any(f[5] for f in FILAS):
        txt += f'\n<details>\n<summary><b>Qué material extra hay en cada {UNA}</b></summary>\n\n| {UNA.capitalize()} | Material extra para leer aquí |\n|---|---|\n'
        txt += '\n'.join(f'| {f[0]}. {f[1]} | ' + (' · '.join(f'[{a}]({desde(b)})' for a, b in f[5]) or 'todavía nada') + ' |' for f in FILAS) + '\n\n</details>\n'
    p = RAIZ / pag
    doc, n = re.subn(r'(<!-- inventario -->\n).*?(<!-- /inventario -->)', lambda m: m[1] + txt + m[2], p.read_text(encoding='utf-8'), flags=re.S)
    if n != 1: sys.exit(f'{pag}: faltan las marcas <!-- inventario --> y <!-- /inventario -->')
    p.write_text(doc, encoding='utf-8')
print(ALT)
