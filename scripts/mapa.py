"""Genera mapa.svg y mapa-celular.svg: qué temas siguen al curso y dónde empezar. Uso: python3 scripts/mapa.py"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
N, C, V, M = '#e6edf3', '#22d3ee', '#4ade80', '#c084fc'     # curso y «resuelto» (el naranja es H₀ en las animaciones), nivel 1, nivel 2, nivel 3
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
DUR = 12
CAPS = ['1. Categóricos', '2. Una muestra', '3. Dos muestras', '4. Tres o más grupos']
# título, dos líneas, dónde seguir, de dónde viene, ¿resuelto en mas-alla.html?
NIVELES = [
    (C, 'Nivel 1 · Se abre desde el curso', [
        ('AUC y KS de un modelo', '¿Ordena bien los casos?', 'El AUC es Mann-Whitney', 'Ejemplo M1', 'clase 3', 1),
        ('Permutar y remuestrear', 'Prueba e intervalo para', 'casi cualquier métrica', 'Ejemplos A2 y A3', 'clase 3', 1),
        ('Mann-Whitney en A/B', 'No compara promedios:', '¿cuándo usarla?', 'Ejemplo A1', 'clase 3', 1),
        ('Comparar modelos', '¿Cuál acierta más? McNemar,', 'Wilcoxon y Friedman', 'Ejemplos M2, M3 y M4', 'clases 1, 3 y 4', 1)]),
    (V, 'Nivel 2 · En la práctica', [
        ('Vigilar los datos', '¿Los datos de hoy son como', 'los de entrenamiento?', 'Ejemplo M6', 'AUC y KS', 1),
        ('Qué variables pesan', '¿Cuánto empeora el modelo', 'si desordeno un dato?', 'Ejemplo M5', 'AUC y permutar', 1),
        ('Intervalos conformales', 'Predecir con margen, sin', 'suponer normalidad', 'Ejemplo M7', 'rangos y permutar', 1),
        ('Errores típicos en A/B', 'Mirar antes de tiempo y', 'contar sesiones de más', 'Ejemplos A4 y A5', 'permutar y A1', 1)]),
    (M, 'Nivel 3 · Ramas: elige según tu interés', [
        ('Muchas variables', '¿Cambió todo el conjunto,', 'no cada columna? (MMD)', 'Gretton (2012), p. 723', 'vigilar los datos', 0),
        ('Curvas sin fórmula', 'La relación no es recta:', '¿qué forma tiene?', 'Guía del paquete np', 'Spearman', 0),
        ('Supervivencia', '¿Cuánto tarda en ocurrir', 'algo? Datos censurados', 'Therneau, cap. 2, p. 10', 'Mantel-Haenszel', 0),
        ('Pruebas secuenciales', 'Mirar cuando quieras sin', 'inflar el error', 'Johari (2015), p. 1', 'errores típicos en A/B', 0),
        ('Muchas pruebas a la vez', 'Controlar los falsos', 'descubrimientos', 'Benjamini (1995), p. 293', 'Holm y Bonferroni', 0),
        ('Efecto en cuantiles', '¿Mejoró el usuario típico', 'o solo los de arriba?', 'Deng (2018), p. 5', 'prueba de la mediana', 0),
        ('A/B por estratos', 'Comparar dentro de cada', 'segmento y combinar', 'Guía de coin, p. 6', 'Mantel-Haenszel', 0),
        ('CUPED', 'Usar datos previos para', 'ganar precisión', 'Deng (2013), p. 3', 'correlación', 0)]),
]


def caja(x, y, w, h, col, t, celular):
    titulo, a, b, libro, viene, hecho = t
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="{CAJA}" stroke="{col}" stroke-opacity=".55" stroke-width="1.5"/>'
         f'<text x="{x+13}" y="{y+26}" fill="{TXT}" font-size="{18 if celular else 15.5}" font-weight="700">{titulo}</text>')
    if hecho:
        s += f'<circle cx="{x+w-16}" cy="{y+h-(17 if celular else 38)}" r="5.5" fill="{N}"/>'
    if celular:
        l = [(f'{a} {b}', GRIS, 14.5), (libro, col, 15), (f'Viene de: {viene}', GRIS, 14)]
    else:
        l = [(a, GRIS, 13.5), (b, GRIS, 13.5), (libro, col, 14), (f'Desde: {viene}', GRIS, 12.5)]
    yy = y + 26
    for i, (txt, c, f) in enumerate(l):
        yy += 21 if celular or i < 2 else 24 if i == 2 else 20
        s += f'<text x="{x+13}" y="{yy}" fill="{c}" font-size="{f}"{" font-weight=\"600\"" if c == col else ""}>{txt}</text>'
    return s


def flecha(d, x, y, col, lado=0):
    punta = f'M{x-6},{y-5}L{x},{y}L{x-6},{y+5}' if lado else f'M{x-5},{y-6}L{x},{y}L{x+5},{y-6}'
    return f'<path d="{d}{punta}" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'


def guarda(archivo, w, h, x0, capas):
    """capas: una lista de SVG por nivel; se encienden en orden."""
    css = usos = ''
    for i in range(1, len(capas)):
        t = 4 + 17 * (i - 1)
        css += f'@keyframes n{i}{{0%,{t}%{{opacity:.22}}{t+7}%,95%{{opacity:1}}100%{{opacity:.22}}}}'
        usos += f'.n{i}{{animation:n{i} {DUR}s ease-in-out infinite}}'
    (RAIZ / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Del curso a los modelos y al A/B testing: dieciséis temas en tres niveles</title>\n'
        f'<style>{css}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n'
        f'<text x="{x0}" y="40" fill="{TXT}" font-size="22" font-weight="700">¿Hasta dónde se puede llegar?</text>\n'
        + '\n'.join(f'<g class="n{i}">{"".join(c)}</g>' for i, c in enumerate(capas)) + '\n</svg>\n', encoding='utf-8')


def rotulo(x, y, txt, col):
    return f'<text x="{x}" y="{y}" fill="{col}" font-size="15.5" font-weight="700">{txt}</text>'


def leyenda(x, y):
    return f'<circle cx="{x+6}" cy="{y-5}" r="5.5" fill="{N}"/><text x="{x+18}" y="{y}" fill="{GRIS}" font-size="14">resuelto con código en R</text>'


def escritorio():
    w, x0, cw, ch, g = 960, 28, 208, 122, 24
    col = lambda i: x0 + i * (cw + g)
    baja = lambda i: col(i) + (18 if i == 0 else cw - 40)      # la primera columna deja libre el rótulo
    capas = [[rotulo(x0, 72, 'El curso', N), leyenda(w - 215, 40)], [], [], []]
    k = (w - 2 * x0 - 3 * 10) / 4
    for i, c in enumerate(CAPS):
        x = x0 + i * (k + 10)
        capas[0].append(f'<rect x="{x:.1f}" y="82" width="{k:.1f}" height="38" rx="9" fill="{N}" fill-opacity=".12" stroke="{N}" stroke-width="1.5"/>'
                        f'<text x="{x+k/2:.1f}" y="106" fill="{TXT}" font-size="14.5" font-weight="600" text-anchor="middle">{c}</text>')
    y1, y2, y3 = 210, 408, 606
    for n, y in ((0, y1), (1, y2), (2, y3)):
        c, titulo, temas = NIVELES[n]
        capas[n + 1].append(rotulo(x0 + 66, y - 14, titulo, c))
        for i, t in enumerate(temas):
            capas[n + 1].append(caja(col(i % 4), y + (i // 4) * (ch + 16), cw, ch, c, t, False))
    # curso -> nivel 1
    for de, a in ((2, 0), (2, 1), (2, 2), (2, 3), (3, 3)):
        x = x0 + de * (k + 10) + k / 2 + (a - 2) * 22 * (de == 2)
        fin = baja(a) + 24 * (de == 3)
        capas[1].append(flecha(f'M{x:.1f},124C{x:.1f},142 {fin},137 {fin},{y1-5}', fin, y1 - 5, C))
    # nivel 1 -> nivel 2
    b = y1 + ch
    for de, a in ((0, 0), (0, 1), (1, 1), (1, 2), (2, 3)):
        x, fin = col(de) + cw / 2 + (a - de) * 40 - 20, col(1) + (110 if de else 40) if a == 1 else baja(a)
        capas[2].append(flecha(f'M{x},{b+4}C{x},{b+44} {fin},{b+30} {fin},{y2-5}', fin, y2 - 5, V))
    # nivel 2 -> nivel 3: solo dos salen de ahí; las demás ramas dicen de qué prueba vienen
    b = y2 + ch
    for i in (0, 3):
        capas[3].append(flecha(f'M{baja(i)},{b+4}V{y3-5}', baja(i), y3 - 5, M))
    guarda('mapa.svg', w, y3 + 2 * ch + 16 + 24, x0, capas)


def celular():
    w, x0, cw, ch = 440, 20, 400, 102
    capas = [[leyenda(x0, 66), rotulo(x0, 100, 'El curso', N)]]
    for i, c in enumerate(CAPS):
        x, y = x0 + (i % 2) * 204, 112 + (i // 2) * 44
        capas[0].append(f'<rect x="{x}" y="{y}" width="196" height="36" rx="9" fill="{N}" fill-opacity=".12" stroke="{N}" stroke-width="1.5"/>'
                        f'<text x="{x+98}" y="{y+23.5}" fill="{TXT}" font-size="15" font-weight="600" text-anchor="middle">{c}</text>')
    y = 206
    for c, titulo, temas in NIVELES:
        capa = [flecha(f'M{w/2},{y}V{y+24}', w / 2, y + 24, c), rotulo(x0, y + 50, titulo, c)]
        y += 64
        for t in temas:
            capa.append(caja(x0, y, cw, ch, c, t, True))
            y += ch + 12
        capas.append(capa)
    guarda('mapa-celular.svg', w, y + 12, x0, capas)


escritorio()
celular()
