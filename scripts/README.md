# Scripts

Dibujan los gráficos de `assets/`. Para estudiar no hacen falta. Se ejecutan desde la raíz.

| Script | Qué hace |
|---|---|
| `uv run scripts/animaciones.py` | la portada y una animación por clase; compara sus cifras con la salida de R |
| `temas.json` | la lista de temas: de aquí salen los dos siguientes |
| `python3 scripts/inventario.py` | cuánto hay para estudiar, en la portada y en `guia/temas.md` |
| `python3 scripts/temas.py` | el mapa de la portada y la lista de `guia/temas.md` |
| `python3 scripts/proceso.py` | cómo se construyó; cuenta los archivos: va al final |
| `python3 scripts/papers.py` | la línea de tiempo y las tablas de `guia/papers.md` |

Al sumar material, actualiza `temas.json` y corre los cuatro de `python3`. Las páginas salen de [`html/`](../html), con `python3 html/construir.py`, que corre R y Python (necesita [uv](https://docs.astral.sh/uv/)).
