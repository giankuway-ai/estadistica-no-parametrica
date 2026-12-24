"""Genera proceso.svg y proceso-celular.svg: entradas, proceso y salidas, en siete etapas. Uso: python3 scripts/proceso.py

Las cifras se cuentan de los archivos; las fechas salen del historial de git. La forma es la del repositorio de Bayesiana.
"""
import json, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
FUTURO = '#f472b6'
CICLO, PASO = 18, 2.1       # segundos: la luz recorre una etapa tras otra

cuenta = lambda patron: len(list(RAIZ.glob(patron)))
leer = lambda patron: ''.join(p.read_text(encoding='utf-8') for p in sorted(RAIZ.glob(patron)))
scripts = cuenta('clases/*/*.R') + cuenta('practicas-*/*/*.R')
excel, enunciados = cuenta('clases/*/*.xlsx') + cuenta('practicas-*/*/*.xlsx'), cuenta('practicas-*/*/*.pdf')
prob = lambda patron: leer(patron).count('<div class="prob"')
clases, extra, ejemplos = prob('html/clase?.tpl.html'), prob('html/extra.tpl.html'), prob('html/masalla.tpl.html')
de_pc = len(re.findall(r'<div class="prob" id="pc', leer('html/clase?.tpl.html')))
estados = [x['estado'] for u in json.loads(leer('scripts/temas.json'))['unidades'] for x in u['temas']]
temas, faltan = len(estados), estados.count('enlace')
papers = len(re.findall(r'(?m)^\| \d{4} \|', leer('guia/papers.md')))
print(dict(scripts=scripts, excel=excel, enunciados=enunciados, clases=clases, de_pc=de_pc, extra=extra, ejemplos=ejemplos, temas=temas, faltan=faltan, papers=papers))

# lo que vino de fuera: color, nombre, dos líneas
FUENTES = {'cod': ('#fb923c', 'Scripts en R', f'{scripts} del profesor,', 'clases y prácticas'), 'dat': ('#facc15', 'Datos', f'{excel} archivos', 'de Excel'),
           'enu': ('#4ade80', 'Enunciados', f'{enunciados} prácticas', 'calificadas'), 'lib': ('#c084fc', 'Corzo y Rincón', '2 libros', 'gratuitos'),
           'sil': ('#a3acb7', 'Sílabo', 'qué entra en', 'el curso'), 'pap': ('#a3e635', 'Papers y guías', f'{papers} papers, y', 'guías de R')}
# número, color, fecha, proceso, dos líneas, con qué, salida, dos líneas, entradas
E = {'cor': (1, '#fb923c', '21 dic', 'Corregir', 'Que cada script corra', 'completo, anotando cambios', 'R', 'Código que corre', 'Una versión por clase;', 'el original se conserva', ['cod', 'dat']),
     'res': (2, '#22d3ee', '21 al 23 dic', 'Explicar y resolver', 'Teoría, ejemplos a mano', 'y problemas en 5 pasos', 'Claude y R', '4 clases completas', f'{clases} problemas; {de_pc} son', 'de las calificadas', ['cor', 'enu']),
     'con': (3, '#60a5fa', '21 al 23 dic', 'Conectar y animar', 'Un árbol por clase, el mapa', 'general y los dibujos', 'Python', 'Mapa y animaciones', 'Qué prueba usar, y una', 'animación por clase', ['res']),
     'arm': (4, '#facc15', '21 al 24 dic', 'Armar y comprobar', 'Pegar la salida real de R', 'y probar en PC y celular', 'R, Python y node', 'Web y descargas', 'Páginas que funcionan', 'sin internet', ['res', 'amp']),
     'amp': (5, '#c084fc', '23 y 24 dic', 'Ampliar', 'Citar la página, recalcular', 'y anotar las erratas', 'Claude y R', 'Material extra', f'{extra} problemas y temas', 'del sílabo sin script', ['lib', 'sil', 'pap']),
     'mas': (6, '#f87171', '23 y 24 dic', 'Ir más allá', 'Llevar las pruebas a', 'modelos y pruebas A/B', 'Claude y R', 'Modelos y A/B', f'{ejemplos} ejemplos', 'resueltos en R', ['pap']),
     'map': (7, '#2dd4bf', '23 y 24 dic', 'Mapear', 'Ubicar cada tema y paper', 'y decir de dónde sale', 'Python', 'Temas y papers', f'{temas} temas y {papers} papers,', 'con su enlace', ['amp', 'mas'])}
HOY = [('#60a5fa', 'Para ver', '5', 'animaciones', 'La portada y una', 'por clase'), ('#60a5fa', 'Para elegir', '1', 'mapa general', 'Qué prueba usar', 'según tus datos'),
       ('#facc15', 'Para estudiar', '4', 'clases', f'{clases} problemas,', 'paso a paso'), ('#facc15', 'Para ampliar', '4', 'HTML extra', f'{extra} problemas, con', 'libro y página'),
       ('#2dd4bf', 'Para explorar', str(temas), 'temas', 'De dónde sale', 'cada uno'), ('#2dd4bf', 'Para explorar', str(papers), 'papers', 'De 1904 a 2026,', 'con su enlace'),
       ('#f87171', 'Para aplicar', str(ejemplos), 'ejemplos en R', 'Evaluar modelos', 'y pruebas A/B')]
PROXIMOS = [('Videos', 'Cada clase,', 'en YouTube'), ('Clips cortos', 'Una idea por video,', 'para TikTok'), ('Sistema de estudio', 'Todo el material', 'para practicar'),
            ('Más temas', f'{faltan} que hoy solo tienen', 'el enlace a su fuente')]


def t(x, y, s, c=TXT, f=14, b=False, medio=True):
    return f'<text x="{x:.1f}" y="{y}" fill="{c}" font-size="{f}"{" font-weight=\"700\"" if b else ""}{" text-anchor=\"middle\"" if medio else ""}>{s}</text>'


def linea(d, col, s, fuerte=.65):
    return (f'<path class="une" d="{d}" fill="none" stroke="{col}" stroke-width="2.4" opacity="{fuerte}"/>'
            f'<path class="sav" style="animation-delay:{s:.2f}s" pathLength="100" d="{d}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>')


def numero(x, y, n, col, s, r=17):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle class="aro" style="animation-delay:{s:.2f}s" cx="{x}" cy="{y}" r="{r+5}" fill="none" stroke="{col}" stroke-width="2.5"/>'
            + t(x, y + 6, n, FONDO, 18, True))


def guarda(archivo, w, h, cuerpo):
    a = 100 * 1.5 / CICLO
    css = (f'.sav{{stroke-dasharray:6 200;stroke-dashoffset:7;opacity:0}}.aro{{opacity:0}}'
           f'@keyframes sav{{0%{{stroke-dashoffset:7;opacity:0}}1%{{opacity:1}}{a-1:.1f}%{{opacity:1}}{a:.1f}%,100%{{stroke-dashoffset:-100;opacity:0}}}}'
           f'@keyframes aro{{0%,{a+6:.1f}%,100%{{opacity:0}}2%,{a+2:.1f}%{{opacity:1}}}}'
           f'@media (prefers-reduced-motion:no-preference){{.sav{{animation:sav {CICLO}s linear infinite}}.aro{{animation:aro {CICLO}s linear infinite}}}}')
    (RAIZ / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Siete etapas, del 21 al 24 de diciembre de 2026: qué entró, cómo se procesó y qué salió en cada una, y lo que falta</title>\n<style>{css}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


def escritorio():
    w, x0, P = 1120, 58, 120
    fin = w - 20
    caj, lin, num = [], [], []
    Y = dict(ent=92, cor=214, cod=372, pro=500, sal=660, arm=790, repo=966, falta=1250)
    seg = lambda n, mas=0: (n - 1) * PASO + mas
    fw = (fin - x0 - 50) / 6
    cx = {f: x0 + k * (fw + 10) + fw / 2 for k, f in enumerate(FUENTES)}

    def franja(y1, y2, txt, col):
        caj.append(f'<rect x="12" y="{y1}" width="32" height="{y2-y1}" rx="8" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-opacity=".6"/>'
                   f'<text transform="translate(33,{(y1+y2)/2}) rotate(-90)" text-anchor="middle" fill="{col}" font-size="15" font-weight="700">{txt}</text>')

    def une(x1, y1, x2, y2, col, s, recto=0):
        a = y1 + recto          # baja recto un tramo, para no pasar por detrás de otra caja
        lin.append(linea(f'M{x1:.1f},{y1}V{a}C{x1:.1f},{a+(y2-a)*.55:.0f} {x2:.1f},{y2-(y2-a)*.55:.0f} {x2:.1f},{y2}', col, s))

    def proceso(c, m, y, a):
        n, col, f, nom, l1, l2, con = E[c][:7]
        x = m - a / 2
        cx[c] = m
        caj.extend([f'<rect class="cj" x="{x:.1f}" y="{y}" width="{a}" height="{P}" rx="26" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(m, y + 27, nom, col, 16, True),
                    t(m, y + 48, l1), t(m, y + 65, l2), t(m, y + 85, f'con {con}', GRIS, 13.5), t(m, y + 106, f, col, 14, True)])
        num.append(numero(round(x + 8, 1), y + 8, n, col, seg(n)))

    def salida(c, y, a, alto=78):
        n, col = E[c][:2]
        x, m = cx[c] - a / 2, cx[c]
        caj.extend([f'<rect class="cj" x="{x:.1f}" y="{y}" width="{a}" height="{alto}" rx="10" fill="{col}"/>', t(m, y + 25, E[c][7], FONDO, 16, True), t(m, y + 46, E[c][8], FONDO), t(m, y + 64, E[c][9], FONDO)])

    for f, (col, nom, a, b) in FUENTES.items():
        caj += [f'<rect class="cj" x="{cx[f]-fw/2:.1f}" y="{Y["ent"]}" width="{fw:.1f}" height="80" rx="12" fill="{CAJA}" stroke="{col}" stroke-width="1.8"/>',
                t(cx[f], Y['ent'] + 26, nom, TXT, 15, True), t(cx[f], Y['ent'] + 48, a, GRIS, 13.5), t(cx[f], Y['ent'] + 66, b, GRIS, 13.5)]
    e2, s2 = Y['ent'] + 80, Y['sal'] + 78
    color = lambda f: FUENTES[f][0]
    proceso('cor', (cx['cod'] + cx['dat']) / 2, Y['cor'], 220); salida('cor', Y['cod'], 206)
    une(cx['cod'], e2, cx['cor'] - 45, Y['cor'], color('cod'), seg(1)); une(cx['dat'], e2, cx['cor'] + 45, Y['cor'], color('dat'), seg(1))
    une(cx['cor'], Y['cor'] + P, cx['cor'], Y['cod'], E['cor'][1], seg(1, .6))
    proceso('res', 330, Y['pro'], 230); proceso('amp', 680, Y['pro'], 230); proceso('mas', 990, Y['pro'], 200)
    for c, a in (('res', 220), ('amp', 220), ('mas', 200)):
        salida(c, Y['sal'], a); une(cx[c], Y['pro'] + P, cx[c], Y['sal'], E[c][1], seg(E[c][0], .6))
    une(cx['cor'], Y['cod'] + 78, cx['res'] - 45, Y['pro'], E['cor'][1], seg(2)); une(cx['enu'], e2, cx['res'] + 50, Y['pro'], color('enu'), seg(2), 200)
    une(cx['lib'], e2, 635, Y['pro'], color('lib'), seg(5), 60); une(cx['sil'], e2, 680, Y['pro'], color('sil'), seg(5), 60)
    une(cx['pap'] - 22, e2, 725, Y['pro'], color('pap'), seg(5), 60); une(cx['pap'] + 18, e2, cx['mas'], Y['pro'], color('pap'), seg(6), 60)
    proceso('con', 178, Y['arm'], 220); proceso('arm', 476, Y['arm'], 230); proceso('map', 790, Y['arm'], 220)
    une(cx['res'] - 45, s2, cx['con'], Y['arm'], E['res'][1], seg(3)); une(cx['res'] + 45, s2, cx['arm'] - 45, Y['arm'], E['res'][1], seg(4))
    une(cx['amp'] - 45, s2, cx['arm'] + 45, Y['arm'], E['amp'][1], seg(5, 1.2)); une(cx['amp'] + 45, s2, cx['map'] - 45, Y['arm'], E['amp'][1], seg(7)); une(cx['mas'] - 45, s2, cx['map'] + 45, Y['arm'], E['mas'][1], seg(7))
    alto, ancho = 218, (fin - x0 - 28 - 6 * 12) / 7
    caj.append(f'<rect class="panel" x="{x0}" y="{Y["repo"]}" width="{fin-x0}" height="{alto}" rx="16" fill="{CAJA}" stroke="{TXT}" stroke-width="2.4"/>')
    yh = Y['repo'] + 14
    for k, (col, para, cant, que, l1, l2) in enumerate(HOY):
        x = x0 + 14 + k * (ancho + 12)
        m = x + ancho / 2
        caj += [f'<rect class="cj" x="{x:.1f}" y="{yh}" width="{ancho:.1f}" height="142" rx="10" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(m, yh + 22, para, col, 13.5, True),
                t(m, yh + 60, cant, col, 34, True), t(m, yh + 84, que, TXT, 14, True), t(m, yh + 106, l1, GRIS, 13), t(m, yh + 124, l2, GRIS, 13)]
        c, dx = (('con', -30), ('con', 30), ('arm', -30), ('arm', 30), ('map', -30), ('map', 30), ('mas', 30))[k]
        une(cx[c] + dx, s2 if c == 'mas' else Y['arm'] + P, m, yh, E[c][1], seg(E[c][0], .7), Y['arm'] + P - s2 if c == 'mas' else 0)
    med = (x0 + fin) / 2
    caj += [t(med, Y['repo'] + 181, 'Este repositorio, hoy', TXT, 19, True), t(med, Y['repo'] + 204, 'Datos categóricos · Una muestra · Pareadas y dos independientes · Varias muestras', GRIS, 14.5)]
    pw = 242
    for k, (nom, a, b) in enumerate(PROXIMOS):
        x = x0 + k * (fin - x0 - pw) / 3
        x1, m, y1, y2 = med + (k - 1.5) * 90, x + pw / 2, Y['repo'] + alto, Y['falta']
        lin.append(f'<path class="une" d="M{x1},{y1}C{x1},{y1+30} {m:.1f},{y2-30} {m:.1f},{y2}" fill="none" stroke="{FUTURO}" stroke-width="2.4" stroke-dasharray="7 6" opacity=".8"/>')
        caj += [f'<rect class="cj" x="{x:.1f}" y="{y2}" width="{pw}" height="80" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>',
                t(m, y2 + 26, nom, TXT, 16, True), t(m, y2 + 48, a, GRIS), t(m, y2 + 66, b, GRIS)]
    franja(Y['ent'], e2, 'Entradas', '#fb923c'); franja(Y['cor'], Y['cor'] + P, 'Proceso', TXT); franja(Y['cod'], Y['cod'] + 78, 'Salida', '#4ade80')
    franja(Y['pro'], Y['pro'] + P, 'Proceso', TXT); franja(Y['sal'], s2, 'Salidas', '#4ade80'); franja(Y['arm'], Y['arm'] + P, 'Proceso', TXT)
    franja(Y['repo'], Y['repo'] + alto, 'Salidas finales', '#4ade80'); franja(Y['falta'], Y['falta'] + 80, 'Falta', FUTURO)
    guarda('proceso.svg', w, Y['falta'] + 100, [t(x0, 38, 'Qué entró, cómo se procesó y qué salió', TXT, 23, True, False),
           t(x0, 66, 'Los números, del 1 al 7, dan el orden. Diciembre de 2026.', GRIS, 15, False, False)] + lin + caj + num)


def celular():
    w, tx, x0, cw, y = 440, 26, 56, 370, 130
    der = lambda s: s.replace('<text', '<text text-anchor="end"')
    s, lin, ini = [t(16, 40, 'Siete etapas, de los scripts', TXT, 23, True, False), t(16, 68, 'a este repositorio', TXT, 23, True, False), t(16, 94, 'Diciembre de 2026', GRIS, 15, False, False)], [], y
    for n, col, f, nom, a, b, con, sal, c, d, ent in E.values():
        s += [numero(tx, y + 6, n, col, (n - 1) * PASO, 15), t(x0, y + 12, nom, TXT, 19, True, False), der(t(x0 + cw, y + 12, f, GRIS, 15, False, False))]
        y += 30
        yp = y + 40 + 31 * len(ent)
        h = yp + 148 - y
        s += [f'<rect x="{x0}" y="{y}" width="{cw}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-width="1.8"/>', t(x0 + 14, y + 23, 'ENTRA', GRIS, 13, True, False)]
        for i, e in enumerate(ent):
            propia, yy = e in E, y + 32 + 31 * i
            ce, txt = (E[e][1], f'{E[e][7]} (etapa {E[e][0]})') if propia else FUENTES[e][:2]
            s.append(f'<rect class="ent" x="{x0+12}" y="{yy}" width="250" height="26" rx="13" fill="{ce}" fill-opacity="{1 if propia else .14}" stroke="{ce}" stroke-width="1.5"/>' + t(x0 + 137, yy + 18, txt, FONDO if propia else TXT, 14.5, propia))
        s += [t(x0 + 14, yp + 14, 'PROCESO', GRIS, 13, True, False), t(x0 + 92, yp + 14, f'con {con}', col, 15.5, True, False), t(x0 + 14, yp + 36, a, TXT, 15, False, False), t(x0 + 14, yp + 55, b, TXT, 15, False, False),
              t(x0 + 14, yp + 78, 'SALE', GRIS, 13, True, False), f'<rect x="{x0+12}" y="{yp+86}" width="{cw-24}" height="52" rx="9" fill="{col}"/>', t(x0 + 26, yp + 108, sal, FONDO, 16.5, True, False), t(x0 + 26, yp + 128, f'{c} {d}', FONDO, 14.5, False, False)]
        y += h + 28
    lin.append(f'<path d="M{tx},{ini}V{y}" stroke="{EJE}" stroke-width="5"/>')
    alto = 44 + 70 * len(HOY)
    s += [f'<rect x="12" y="{y}" width="{w-24}" height="{alto}" rx="14" fill="{CAJA}" stroke="{TXT}" stroke-width="2.4"/>', t(w / 2, y + 28, 'Este repositorio, hoy', TXT, 19, True)]
    for k, (col, para, cant, que, l1, l2) in enumerate(HOY):
        yy = y + 42 + 70 * k
        s += [f'<rect x="22" y="{yy}" width="{w-44}" height="62" rx="10" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(52, yy + 41, cant, col, 28, True), t(84, yy + 25, que, TXT, 16, True, False),
              der(t(w - 32, yy + 25, para, col, 13, True, False)), t(84, yy + 47, f'{l1} {l2}', GRIS, 13.5, False, False)]
    y += alto
    lin.append(f'<path d="M{w/2},{y}V{y+30}" stroke="{FUTURO}" stroke-width="2.6" stroke-dasharray="7 6"/>')
    s.append(t(w / 2, y + 52, 'Falta', FUTURO, 19, True))
    y += 66
    for nom, a, b in PROXIMOS:
        s += [f'<rect x="{x0-20}" y="{y}" width="{cw}" height="62" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>', t(x0 - 6, y + 26, nom, TXT, 17, True, False), t(x0 - 6, y + 48, f'{a} {b}', GRIS, 15, False, False)]
        y += 74
    guarda('proceso-celular.svg', w, y + 4, lin + s)


escritorio()
celular()
