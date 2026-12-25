# /// script
# dependencies = ["numpy>=2", "scipy>=1.17", "pandas>=3", "statsmodels>=0.14.5", "scikit-learn>=1.5", "openpyxl"]
# ///
"""Ejecuta los bloques #@ clave ... #@ fin de un .py y escribe en JSON {clave: salida}. Lo llama construir.py.

Uso: uv run html/correr_python.py clase1        (clase1..4, extra, masalla; se corre dentro de la carpeta de los datos)
En extra cada clase corre por separado, solo con su prep: así se comprueba que ninguna página use funciones de otra.
"""
import contextlib, io, json, os, sys, warnings
from concurrent.futures import ProcessPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import construir as c


def correr(trabajo):
    warnings.simplefilter("ignore")
    ns, sal = {"__name__": "pagina"}, {}
    for clave, codigo in trabajo:
        s = io.StringIO()
        try:
            with contextlib.redirect_stdout(s): exec(compile(codigo, clave, "exec"), ns)
        except Exception as e:
            sys.exit(f"Python falló en {clave}: {type(e).__name__}: {e}")
        sal[clave] = "\n".join(l.rstrip() for l in s.getvalue().strip("\n").split("\n"))
    return sal


if __name__ == "__main__":
    pag = sys.argv[1]
    bl = [(k, cod) for _, k, cod in c.bloques(open(os.path.join(H, pag + ".py"), encoding="utf8").read())]
    trabajos = [bl]
    if pag == "extra":
        tpl = open(os.path.join(H, "extra.tpl.html"), encoding="utf8").read()
        trabajos = [[b for b in bl if b[0] in ("prep", f"prep{i}") or f"{{{{code:{b[0]}}}}}" in trozo] for i, trozo in enumerate(c.trozos_extra(tpl), 1)]
    with ProcessPoolExecutor(4) as ex:
        print(json.dumps({k: v for r in ex.map(correr, trabajos) for k, v in r.items()}, ensure_ascii=False))
