"""Ajustes para leer en el celular. Todo funciona sin JavaScript."""
import html, re

CSS = """<style>
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
.arbolm,.vi,#vi,.subir{display:none}
@media(max-width:600px){
.ancho{display:none}
.arbolm{display:block;margin:12px 0}
.arbolm p{margin:14px 0 4px;font-weight:700;color:#0f766e}
.arbolm ul{list-style:none;margin:0;padding:0 0 0 10px;border-left:2px solid #cbd5e1}
.arbolm li{margin:8px 0}
.arbolm li>p{margin:2px 0 4px;font-size:.92rem}
.arbolm i{display:block;font-size:.8rem;color:#475569;margin-bottom:2px}
.arbolm a{display:block;border:1px solid #7cc4b8;background:#effaf7;border-radius:8px;padding:8px 12px;text-decoration:none;color:#1f2937;line-height:1.35}
.arbolm a small{display:block;color:#64748b;font:.75rem ui-monospace,Menlo,monospace}
.vi{display:block;border:1px solid #0f766e;border-radius:8px;padding:11px 14px;font-weight:600;color:#0f766e;cursor:pointer}
.vi::after{content:" ▾"}
#vi:checked~a{display:block}
nav.toc a{display:none;padding:9px 10px}
nav.toc b{display:none}
.subir{display:block;position:fixed;left:12px;bottom:14px;z-index:9;border:1px solid #cbd5e1;background:#fff;color:#0f766e;border-radius:99px;padding:8px 14px;font:600 13px system-ui;text-decoration:none;box-shadow:0 2px 8px #0003}
main{padding-bottom:90px}
.katex-display>.katex{white-space:normal}
.katex-display .base{margin:3px 0}
.cinta>div{display:block}.cinta a.hito{margin:6px 0;padding:8px 12px}
pre.codigo{white-space:pre-wrap;overflow-wrap:anywhere;padding-top:30px}
pre{font-size:12px}
.prob{padding-left:10px!important;padding-right:10px!important}
.pasos>li{grid-template-columns:26px minmax(0,1fr);gap:0 8px}
.pasos>li::before{width:22px;height:22px;font-size:.75rem}
.pasos>li>*{min-width:0}
table{font-size:.85rem}th,td{padding:5px 6px}
table.fichas,table.fichas tbody,table.fichas tr,table.fichas td,table.fichas th{display:block;width:auto;text-align:left}
table.fichas{border:0;min-width:0}
.katex-display{font-size:.88em;overflow-x:auto;overflow-y:hidden;padding-bottom:4px}
table.fichas tr:first-child{display:none}
table.fichas tr{border:1px solid #cbd5e1;border-radius:8px;background:#fff;margin:0 0 10px;overflow:hidden}
table.fichas td,table.fichas th{border:0;border-top:1px solid #eef2f2}
table.fichas tr>:first-child{border-top:0;background:#eef7f5;font-weight:700}
table.fichas td[data-l]::before{content:attr(data-l);display:block;font-size:.68rem;letter-spacing:.06em;text-transform:uppercase;color:#0f766e;font-weight:700}
}
</style>"""


def fichas(tabla):
    """En el celular cada fila de una tabla ancha se muestra como una tarjeta."""
    filas = re.findall(r"<tr>.*?</tr>", tabla, re.S)
    cab = [html.escape(html.unescape(re.sub(r"<[^>]+>|\$", "", c)).replace("↓", "").strip())
           for c in re.findall(r"<th[^>]*>(.*?)</th>", filas[0], re.S)]
    for fila in filas[1:]:
        i = [-1]
        def etiqueta(m):
            i[0] += 1
            return m.group(0) if i[0] == 0 else f'<{m.group(1)} data-l="{cab[i[0]]}"{m.group(2)}>'
        tabla = tabla.replace(fila, re.sub(r"<(td|th)\b([^>]*)>", etiqueta, fila), 1)
    return re.sub(r"<table[^>]*>", '<table class="fichas">', tabla, count=1)


def adaptar(pagina):
    def tabla(m):
        primera = m.group(0).split("</tr>")[0]
        return fichas(m.group(0)) if primera.count("<th") >= 4 and "colspan" not in m.group(0) else m.group(0)
    pagina = re.sub(r"<table\b.*?</table>", tabla, pagina, flags=re.S)
    return pagina.replace("</head>", CSS + "</head>")


def indice(pagina):
    """Índice escrito en el HTML (antes lo armaba JavaScript)."""
    enlaces = []
    for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>|<div class="prob[^"]*" id="([^"]+)">\s*<h3>([^<]*)', pagina, re.S):
        if m.group(1):
            t = re.sub(r"<small>.*?</small>", "", m.group(2), flags=re.S).strip()
            enlaces.append(f'<a href="#{m.group(1)}">{t}</a>')
        else:
            enlaces.append(f'<a class="sub" href="#{m.group(3)}">{m.group(4).split("·")[0].strip()}</a>')
    pagina, k = re.subn(r'(<nav class="toc" id="toc">.*?)(</nav>)', lambda m: m.group(1) + '<input type="checkbox" id="vi"><label class="vi" for="vi">Índice</label>' + "".join(enlaces) + m.group(2) + '<a class="subir" href="#toc">↑ Índice</a>', pagina, count=1, flags=re.S)
    assert k and enlaces, "sin índice"
    return pagina
