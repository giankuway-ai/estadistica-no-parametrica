"""Genera banner.svg: de observaciones a rangos (Wilcoxon / Mann-Whitney). Uso: python3 banner.py"""
from pathlib import Path

A = [1.2, 1.9, 2.3, 3.1, 6.8]
B = [2.8, 4.0, 4.4, 5.2, 9.5]
COLOR = {"A": "#58a6ff", "B": "#f0883e"}
obs = sorted([(v, "A") for v in A] + [(v, "B") for v in B])
ANIM = 'dur="10s" repeatCount="indefinite"'
T = "0;0.25;0.45;0.85;1"


def animar(attr, valores, tiempos=T):
    return f'<animate attributeName="{attr}" values="{valores}" keyTimes="{tiempos}" {ANIM}/>'


s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" font-family="system-ui,sans-serif">',
     '<rect width="900" height="300" rx="14" fill="#0d1117"/>',
     '<text x="60" y="44" fill="#e6edf3" font-size="24" font-weight="700">Estadística No Paramétrica</text>',
     '<text x="60" y="68" fill="#8b949e" font-size="15">de los datos a los rangos · suma de rangos de Wilcoxon</text>',
     '<text x="840" y="44" text-anchor="end" font-size="15" fill="#58a6ff">● grupo A</text>',
     '<text x="840" y="68" text-anchor="end" font-size="15" fill="#f0883e">● grupo B</text>',
     '<line x1="60" y1="170" x2="840" y2="170" stroke="#30363d"/>']
for rango, (v, g) in enumerate(obs, 1):
    x_dato, x_rango = 60 + 780 * (v - 1) / 8.7, 80 + 740 * (rango - 1) / 9
    x = f"{x_dato:.1f};{x_dato:.1f};{x_rango:.1f};{x_rango:.1f};{x_dato:.1f}"
    s.append(f'<circle cx="{x_dato:.1f}" cy="170" r="11" fill="{COLOR[g]}">{animar("cx", x)}</circle>')
    s.append(f'<text x="{x_rango:.1f}" y="210" text-anchor="middle" font-size="18" fill="{COLOR[g]}" opacity="0">'
             f'{rango}{animar("opacity", "0;0;1;1;0;0", "0;0.4;0.5;0.85;0.92;1")}</text>')
for x, g, datos in ((250, "A", A), (650, "B", B)):
    w = sum(r for r, (_, grupo) in enumerate(obs, 1) if grupo == g)
    s.append(f'<text x="{x}" y="260" text-anchor="middle" font-size="20" fill="{COLOR[g]}" opacity="0">'
             f'suma de rangos {g} = {w}{animar("opacity", "0;0;1;1;0;0", "0;0.55;0.62;0.85;0.92;1")}</text>')
s.append("</svg>")
Path(__file__).with_name("banner.svg").write_text("\n".join(s), encoding="utf-8")
