# Scripts

Dibujan los gráficos de `assets/`. Para estudiar no hacen falta. Se ejecutan desde la raíz.

| Script | Qué hace |
|---|---|
| `uv run scripts/animaciones.py` | la portada y una animación por clase; compara sus cifras con la salida de R |
| `temas.json` | la lista de temas: de aquí salen los tres siguientes |
| `python3 scripts/inventario.py` | cuánto hay para estudiar, en la portada y en `guia/temas.md` |
| `python3 scripts/temas.py` | el mapa y la lista de `guia/temas.md` |
| `python3 scripts/proceso.py` | cómo se construyó; cuenta los archivos |
| `python3 scripts/mapa.py` | el mapa «¿Hasta dónde se puede llegar?» |

Al sumar material, actualiza `temas.json` y corre los cuatro de `python3`. Las páginas salen de [`html/`](../html), con `python3 html/construir.py`.
