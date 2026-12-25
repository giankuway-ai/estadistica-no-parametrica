# Cómo se construyó este repositorio

<picture>
<source media="(max-width: 600px)" srcset="../assets/proceso-celular.svg">
<img src="../assets/proceso.svg" width="100%" alt="Árbol de entradas, proceso y salidas en siete etapas, del 21 al 24 de diciembre de 2026: corregir, explicar y resolver, conectar y animar, armar y comprobar, ampliar, ir más allá y mapear. Al final, lo que falta: videos, clips cortos, un sistema de estudio y más temas">
</picture>

## De dónde salió

| Fuente | Qué aportó |
|---|---|
| 12 scripts en R del profesor y 13 Excel | las pruebas de cada clase, el código y los datos |
| 4 enunciados de prácticas calificadas | 21 de los problemas resueltos |
| [Corzo (2005)](https://repositorio.unal.edu.co/handle/unal/53385) y [Rincón](https://bookdown.org/cjrinconr/no_parametrica/no_parametrica.html) | el [material extra](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra.html), citado con página o capítulo |
| [Ayuda de DescTools, dos artículos, un preprint y un capítulo](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra.html#fuentes) | cuatro temas del sílabo que no están en los scripts |
| [Papers](papers.md) | de dónde salen las pruebas y qué se investiga hoy |
| Siete artículos y tres guías de paquetes de R | [Más allá del curso](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#fuentes) |

La teoría y los ejemplos a mano de las clases no son del profesor: se escribieron para este material. Los libros no están en el repositorio, solo sus enlaces.

## Etapa por etapa

| Etapa | Entra | Cómo se procesó | Con qué | Sale |
|---|---|---|---|---|
| 1. Corregir<br>21 dic | 12 scripts y 13 Excel | que cada clase corra completa; las correcciones se anotan al final de cada página | R; `html/claseN.R` | código que corre; los originales siguen en [`clases/`](../clases/README.md) |
| 2. Explicar y resolver<br>21 al 23 dic | código y 4 enunciados | teoría, ejemplos a mano y problemas: hipótesis, alfa, p-valor, conclusión y código | Claude y R; `html/claseN.tpl.html` | [4 clases](../README.md#clases) con 66 problemas; 21 son de las calificadas |
| 3. Conectar y animar<br>21 al 23 dic | las clases | un árbol de decisión por clase, el mapa que las une y una animación con un ejemplo de cada una | Python; [`mapas.py`](../html/mapas.py), [`animaciones.py`](../scripts/animaciones.py) | [mapa general](https://giankuway-ai.github.io/estadistica-no-parametrica/mapa-general.html) y 5 animaciones |
| 4. Armar y comprobar<br>21 al 24 dic | clases y material extra | pegar la salida real de R, sumar el mismo código en Python, dibujar las fórmulas de antemano, adaptar al celular y probar | R, Python y node; [`construir.py`](../html/construir.py), [`movil.py`](../html/movil.py), [`prerender.js`](../html/prerender.js) | [página web](https://giankuway-ai.github.io/estadistica-no-parametrica/) y [descargas](https://github.com/giankuway-ai/estadistica-no-parametrica/releases/tag/material) que funcionan sin internet |
| 5. Ampliar<br>23 y 24 dic | dos libros, sílabo, papers y ayudas de R | citar la página, recalcular en R y anotar las erratas | Claude y R; `html/extra.R` | [material extra](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra.html): 35 problemas, y los temas del sílabo que no tienen script |
| 6. Ir más allá<br>23 y 24 dic | papers y guías de R | llevar las pruebas del curso a modelos y pruebas A/B | Claude y R; `html/masalla.R` | [12 ejemplos en R](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html) |
| 7. Mapear<br>23 y 24 dic | todo lo anterior | decir de qué tema del curso sale cada uno y comprobar cada paper | Python; [`temas.py`](../scripts/temas.py), [`papers.py`](../scripts/papers.py) | [todos los temas](temas.md) y [los papers](papers.md) |

Las fechas salen del historial de cambios.

Las clases, el material extra y «Más allá del curso» se ejecutan igual: el programa corre el código en R, pega la salida real y se detiene si una cifra marcada del texto no aparece en ella. Debajo va el mismo código en [Python](../html/correr_python.py), también ejecutado: si a un bloque le falta su versión, se detiene, y si un número no coincide con el de R, avisa.

## Lo que falta

- **Videos:** cada clase, en YouTube.
- **Clips cortos:** una idea por video, para TikTok.
- **Sistema de estudio:** todo el material, para practicar.
- **Más temas:** los 24 que hoy solo tienen enlace a su fuente. Están en [la lista de temas](temas.md#la-lista), sin 📗.

Los gráficos salen de [`scripts/`](../scripts/README.md).

[Inicio](../README.md) · [Todos los temas](temas.md) · [Cómo leer](como-leer.md)
