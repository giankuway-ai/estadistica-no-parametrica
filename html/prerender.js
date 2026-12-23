// Convierte $...$ y $$...$$ a HTML de KaTeX al construir (el visor del celular no ejecuta JS).
const fs = require("fs"), path = require("path");
const katex = require(path.join(__dirname, "vendor/katex.min.js"));
const unesc = s => s.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
const partes = fs.readFileSync(0, "utf8").split(/(<(?:script|style|pre|code|svg)\b[\s\S]*?<\/(?:script|style|pre|code|svg)>|<[^>]*>)/);
process.stdout.write(partes.map((t, i) => i % 2 ? t : t.replace(/\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g,
  (_, bloque, linea) => katex.renderToString(unesc(bloque || linea), { displayMode: !!bloque, throwOnError: true }))).join(""));
