# Cómo se construyó este repositorio

<picture>
<source media="(max-width: 600px)" srcset="../assets/proceso-celular.svg">
<img src="../assets/proceso.svg" width="100%" alt="Once pasos: reunir, ordenar, corregir el código, explicar, resolver, ejecutar en R, conectar, ampliar con libros, ir más allá, llevar al celular y publicar. Al final, lo que falta">
</picture>

## De dónde salió

| Fuente | Qué aportó |
|---|---|
| 12 scripts en R del profesor y 13 Excel | las pruebas de cada clase, el código y los datos |
| 4 enunciados de prácticas calificadas | 21 de los problemas resueltos |
| [Corzo (2005)](https://repositorio.unal.edu.co/handle/unal/53385) y [Rincón](https://bookdown.org/cjrinconr/no_parametrica/no_parametrica.html) | el [material extra](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra.html), citado con página o capítulo |
| [Ayuda de DescTools, dos artículos, un preprint y un capítulo](https://giankuway-ai.github.io/estadistica-no-parametrica/material-extra.html#fuentes) | cuatro temas del sílabo que no están en los scripts |
| Siete artículos y tres guías de paquetes de R | [Más allá del curso](https://giankuway-ai.github.io/estadistica-no-parametrica/mas-alla.html#fuentes) |

La teoría y los ejemplos a mano de las clases no son del profesor: se escribieron para este material. Los libros no están en el repositorio, solo sus enlaces.

## Paso por paso

| Paso | Qué se hizo | Con qué |
|---|---|---|
| 1. Reunir | 12 scripts del profesor, 13 Excel y 4 enunciados de prácticas calificadas | material del curso |
| 2. Ordenar | una carpeta por clase, con su práctica dirigida y su calificada | [`clases/`](../clases), [`practicas-dirigidas/`](../practicas-dirigidas), [`practicas-calificadas/`](../practicas-calificadas) |
| 3. Corregir el código | una versión que corre completa; las correcciones se anotan al final de cada clase y los scripts originales quedan en `clases/` | `html/claseN.R` |
| 4. Explicar | teoría y ejemplos chicos, con figuras hechas en R | `html/claseN.tpl.html` |
| 5. Resolver | 66 problemas: hipótesis, alfa, p-valor, conclusión y código; 21 son de las calificadas | `html/claseN.tpl.html` |
| 6. Ejecutar en R | correr 131 bloques, pegar la salida real y comprobar 135 cifras del texto contra ella | [`construir.py`](../html/construir.py): `python3 html/construir.py N` (necesita R y node) |
| 7. Conectar | un árbol de decisión por clase y el mapa general | [`mapas.py`](../html/mapas.py) |
| 8. Ampliar | dos libros junto a cada clase: qué agregan, en qué página, y 35 problemas resueltos; las erratas de los libros se anotan | `html/extra.R`, `html/extra.tpl.html` |
| 9. Ir más allá | 12 ejemplos en R para modelos y pruebas A/B, y 8 temas con su fuente para empezar | `html/masalla.R`, `html/masalla.tpl.html` |
| 10. Llevar al celular | fórmulas dibujadas de antemano, tablas como tarjetas e índice plegable | [`prerender.js`](../html/prerender.js), [`movil.py`](../html/movil.py) |
| 11. Publicar | página web y archivos HTML que funcionan sin internet | GitHub Pages y Releases |

Las clases, el material extra y «Más allá del curso» se ejecutan igual: el programa corre el código en R, pega la salida real y se detiene si una cifra marcada del texto no aparece en ella.

**Por hacer:** los 8 temas que hoy solo tienen enlace a su fuente. Están en [la lista de temas](temas.md#la-lista), sin 📗.

Los gráficos salen de [`scripts/`](../scripts/README.md).

[Inicio](../README.md) · [Todos los temas](temas.md) · [Cómo leer](como-leer.md)
