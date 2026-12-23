"""Genera proceso.svg (zigzag) y proceso-celular.svg (vertical): cómo se construyó el repositorio.
Uso: python3 assets/proceso.py. Las cifras se cuentan de los archivos del repositorio."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MAT, CON, PUB = '#fb923c', '#58a6ff', '#c084fc'        # material · contenido · publicación
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
DUR = 14

cuenta = lambda patron: len(list(RAIZ.glob(patron)))
leer = lambda patron: ''.join(p.read_text(encoding='utf-8') for p in sorted(RAIZ.glob(patron)))
scripts = cuenta('clases/*/*.R') + cuenta('practicas-*/*/*.R')
excel, enunciados = cuenta('clases/*/*.xlsx') + cuenta('practicas-*/*/*.xlsx'), cuenta('practicas-*/*/*.pdf')
tpl = leer('html/clase?.tpl.html')
problemas, de_pc = tpl.count('<div class="prob"'), len(re.findall(r'<div class="prob" id="pc', tpl))
bloques, cifras = len(re.findall(r'^#@ fin$', leer('html/clase?.R'), re.M)), tpl.count('{{check:')
print(dict(scripts=scripts, excel=excel, enunciados=enunciados, problemas=problemas, de_pc=de_pc, bloques=bloques, cifras=cifras))

# (color, título, línea 1, línea 2, icono en 36 x 30); {c} es el color
PASOS = [
    (MAT, 'Reunir', f'{scripts} scripts del profesor,', f'{excel} Excel y {enunciados} enunciados',
     '<rect class="cae a" x="1" y="10" width="17" height="19" rx="2"/><rect class="cae b" x="8" y="5" width="17" height="19" rx="2"/>'
     '<g class="cae d"><rect x="15" y="0" width="19" height="20" rx="2"/><path d="M19,6H30M19,10H30M19,14H26"/></g>'),
    (MAT, 'Ordenar', 'Cuatro clases, cada una con', 'su práctica y su calificada',
     '<path d="M2,12V28H34V12H19L16,8H2Z"/>' + ''.join(
         f'<rect class="entra {r}" x="{x}" y="16" width="5" height="8" fill="{{c}}"/>' for x, r in ((6, 'a'), (15.5, 'b'), (25, 'd')))),
    (MAT, 'Corregir código', 'Una versión que corre', 'completa en cada clase',
     '<path d="M9,5L2,14L9,23M27,5L34,14L27,23"/><path class="raya a" pathLength="1" stroke-width="2.6" d="M12,15l4,5l8,-12"/>'),
    (CON, 'Explicar', 'Teoría y ejemplos chicos', 'que se siguen a mano',
     '<path d="M2,28H34"/>' + ''.join(f'<rect class="sube {r}" x="{x}" y="{28-h}" width="6" height="{h}" fill="{{c}}"/>'
                                      for x, h, r in ((4, 8, 'a'), (12, 18, 'b'), (20, 25, 'b'), (28, 12, 'd')))),
    (CON, 'Resolver', f'{problemas} problemas en 5 pasos;', f'{de_pc} son de las calificadas',
     ''.join(f'<circle cx="5" cy="{y}" r="2.6" fill="{{c}}"/><path class="raya {r}" pathLength="1" d="M13,{y}H{x}"/>'
             for y, x, r in ((4, 33, 'a'), (14, 27, 'b'), (24, 31, 'd')))),
    (CON, 'Ejecutar en R', f'{bloques} bloques de código y', f'{cifras} cifras comprobadas',
     '<rect x="1" y="1" width="34" height="27" rx="3"/><path d="M1,8H35M6,13l4,4l-4,4"/><path class="cursor" stroke-width="2.6" d="M14,22H24"/>'),
    (CON, 'Conectar', 'Un árbol de decisión por', 'clase y un mapa del curso',
     '<circle cx="5" cy="15" r="4" fill="{c}"/>' + ''.join(
         f'<path class="raya {r}" pathLength="1" d="M9,15C18,15 16,{y} 26,{y}"/><circle class="brota {r}" cx="30" cy="{y}" r="4"/>'
         for y, r in ((4, 'a'), (15, 'b'), (26, 'd')))),
    (PUB, 'Llevar al celular', 'Fórmulas ya dibujadas y', 'tablas como tarjetas',
     '<rect x="8" y="0" width="20" height="29" rx="3"/>' + ''.join(
         f'<rect class="entra {r}" x="12" y="{y}" width="12" height="5" rx="1" fill="{{c}}"/>' for y, r in ((5, 'a'), (12, 'b'), (19, 'd')))),
    (PUB, 'Publicar', 'Página web y un archivo', 'por clase para descargar',
     '<path d="M4,20V28H32V20"/><path class="vuela" d="M18,22V4M11,11L18,4L25,11"/>'),
]
MINI = {
    'cae': '0%,8%{opacity:0;transform:translateY(-8px)}22%,92%{opacity:1;transform:none}100%{opacity:0}',
    'entra': '0%,8%{opacity:0;transform:translateY(-10px)}28%,92%{opacity:1;transform:none}100%{opacity:0}',
    'raya': '0%,8%{stroke-dashoffset:1}35%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:1}',
    'sube': '0%,8%{transform:scaleY(0)}28%,92%{transform:none}100%{transform:scaleY(0)}',
    'brota': '0%,22%{transform:scale(0)}40%,92%{transform:none}100%{transform:scale(0)}',
    'cursor': '0%,45%{opacity:1}50%,95%{opacity:0}100%{opacity:1}',
    'vuela': '0%,100%{transform:translateY(3px)}50%{transform:translateY(-3px)}',
}
TIEMPO = {'vuela': 2.4, 'cursor': 1.2}


def genera(archivo, w, cols, cw, ch, gx, gy, x0, y0):
    filas = -(-len(PASOS) // cols)
    h = y0 + filas * ch + (filas - 1) * gy + 24
    css, cajas, flechas, xy = [], [], [], []
    for i in range(len(PASOS)):
        f, c = divmod(i, cols)
        xy.append((x0 + (c if f % 2 == 0 else cols - 1 - c) * (cw + gx), y0 + f * (ch + gy)))   # zigzag
    for i, (col, titulo, a, b, icono) in enumerate(PASOS):
        x, y = xy[i]
        t = 3 + 8 * i
        css.append(f'@keyframes p{i}{{0%,{t}%{{opacity:0}}{t+3}%,96%{{opacity:1}}99%,100%{{opacity:0}}}}')
        cajas.append(
            f'<g class="tarjeta"><rect class="marco" x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{CAJA}" stroke="{EJE}"/>'
            f'<circle cx="{x+30}" cy="{y+31}" r="15" fill="{EJE}"/>'
            f'<g class="p{i}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-width="2"/>'
            f'<circle cx="{x+30}" cy="{y+31}" r="15" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="1.5"/></g>'
            f'<text x="{x+30}" y="{y+36.5}" fill="{TXT}" font-size="15" font-weight="700" text-anchor="middle">{i+1}</text>'
            f'<text x="{x+54}" y="{y+37}" fill="{TXT}" font-size="17" font-weight="700">{titulo}</text>'
            f'<text x="{x+18}" y="{y+68}" fill="{GRIS}" font-size="15">{a}</text>'
            f'<text x="{x+18}" y="{y+88}" fill="{GRIS}" font-size="15">{b}</text>'
            f'<g class="ico" transform="translate({x+cw-46},{y+15}) scale(.95)" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            f'{icono.replace("{c}", col)}</g></g>')
        if i:
            px, py = xy[i - 1]
            if py == y:
                s = 1 if x > px else -1
                ini, fin = (px + cw + 5, x - 5) if s > 0 else (px - 5, x + cw + 5)
                cy = y + ch / 2
                d = f'M{ini},{cy}H{fin}M{fin-6*s},{cy-5}L{fin},{cy}L{fin-6*s},{cy+5}'
            else:
                cx, fin = x + cw / 2, y - 5
                d = f'M{cx},{py+ch+5}V{fin}M{cx-5},{fin-6}L{cx},{fin}L{cx+5},{fin-6}'
            linea = f'<path d="{d}" fill="none" stroke-width="2.2" stroke-linecap="round" stroke="'
            flechas.append(f'{linea}{EJE}"/><g class="p{i}">{linea}{col}"/></g>')
    # arranca con todo encendido y luego recorre los pasos
    usos = ''.join(f'.p{i}{{animation:p{i} {DUR}s linear -{DUR*.84:.1f}s infinite}}' for i in range(len(PASOS)))
    css += [f'@keyframes {n}{{{k}}}' for n, k in MINI.items()]
    usos += ''.join(f'.{n}{{animation:{n} {TIEMPO.get(n, 4.2)}s ease-in-out infinite}}' for n in MINI)
    usos += '.b{animation-delay:.35s}.d{animation-delay:.7s}'
    fijo = ('.raya{stroke-dasharray:1}.sube,.brota{transform-box:fill-box}.sube{transform-origin:bottom}.brota{transform-origin:center}'
            '.sube,.entra{fill-opacity:.45}.cae{fill:#161b22}')
    Path(__file__).with_name(archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Cómo se construyó este repositorio, en nueve pasos</title>\n'
        f'<style>{fijo}{"".join(css)}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n'
        f'<text x="{x0}" y="42" fill="{TXT}" font-size="22" font-weight="700">De los scripts de clase a esta página</text>\n'
        + '\n'.join(flechas + cajas) + '\n</svg>\n', encoding='utf-8')


genera('proceso.svg', 900, 3, 256, 108, 30, 34, 36, 66)
genera('proceso-celular.svg', 440, 1, 392, 104, 0, 26, 24, 66)
