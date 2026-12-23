## Clase 1 · Datos categóricos
## Cada bloque `#@ clave` ... `#@ fin` se ejecuta y se muestra en el HTML (código + salida real).
## Los bloques `#@fig clave` dibujan una figura SVG y no se muestran.
## Datos: clases/01_datos-categoricos/Caso 1.xlsx

#@ prep
library(readxl)
library(DescTools)
library(RVAideMemoire)
library(exact2x2)
library(vcd)
datos <- read_xlsx("Caso 1.xlsx")
table(datos$Ciudad)
#@ fin

## ---------------------------------------------------------------- P1 binomial
#@ p1
iqui <- subset(datos, Ciudad == "Iquitos")
table(iqui$Instagram)                       # no = 124, si = 100
n <- nrow(iqui); x <- sum(iqui$Instagram == "si")
c(x = x, n = n, p_hat = x / n)

# Exacta
binom.test(x = 100, n = 224, p = 0.45, alternative = "less")
pbinom(100, 224, 0.45)                      # = P(X <= 100): el mismo p-valor

# Aproximada (normal), sin y con corrección por continuidad
prop.test(x = 100, n = 224, p = 0.45, alternative = "less", correct = FALSE)
prop.test(x = 100, n = 224, p = 0.45, alternative = "less", correct = TRUE)
#@ fin

#@ p1_manual
# El estadístico Z "a mano": coincide con X-squared = Z^2 de prop.test
z <- (100/224 - 0.45) / sqrt(0.45 * 0.55 / 224)
c(Z = z, Z2 = z^2, p_valor = pnorm(z))
#@ fin

#@ p1_ic
# Intervalos de confianza al 95 % (bilaterales)
binom.test(100, 224, conf.level = 0.95)$conf.int            # Clopper-Pearson (exacto)
prop.test(100, 224, p = 0.45, conf.level = 0.95)$conf.int   # Wilson con corrección
BinomCI(100, 224, conf.level = 0.95, method = "wald")
BinomCI(100, 224, conf.level = 0.95, method = "agresti-coull")
#@ fin

## ---------------------------------------------------------------- P2 McNemar
#@ p2
ayac <- subset(datos, Ciudad == "Ayacucho")
med1 <- ifelse(ayac$Adición1 == "baja", 1, 0)
med2 <- ifelse(ayac$Adición2 == "baja", 1, 0)
table(med1, med2)                            # filas = antes, columnas = después

mcnemar.test(med1, med2, correct = TRUE)     # con corrección
mcnemar.test(med1, med2, correct = FALSE)    # sin corrección
mcnemar.exact(med1, med2)                    # exacta (binomial sobre las discordantes)
#@ fin

## ---------------------------------------------------------------- P3 frecuencias
#@ p3a
truji <- subset(datos, Ciudad == "Trujillo")
tabla1 <- table(truji$Película)
tabla1
proba <- c(0.2, 0.3, 0.4, 0.1)               # amor, humor, sexo, violencia
n1 <- sum(tabla1)
rbind(observado = as.vector(tabla1), esperado = n1 * proba)

chisq.test(x = tabla1, p = proba)
multinomial.test(as.vector(tabla1), p = proba)   # exacta
#@ fin

#@ p3b
puca <- subset(datos, Ciudad == "Pucallpa")
tabla2 <- table(puca$Película)
tabla2
rbind(observado = as.vector(tabla2), esperado = sum(tabla2) * proba)  # esperados < 5

chisq.test(x = tabla2, p = proba)            # aviso: aproximación dudosa
multinomial.test(as.vector(tabla2), p = proba)   # aquí manda la exacta
#@ fin

## ---------------------------------------------------------------- P4 Stuart-Maxwell
#@ p4
tum <- subset(datos, Ciudad == "Tumbes")
table(Antes = tum$Adición1, Después = tum$Adición2)
StuartMaxwellTest(tum$Adición1, tum$Adición2)
#@ fin

## ---------------------------------------------------------------- P5 homogeneidad
#@ p5
tabla3 <- table(datos$Ciudad, datos$Lectura)
tabla3
round(prop.table(tabla3, 1), 3)             # % de lectura por ciudad
res <- chisq.test(tabla3)
res
res$expected                                 # todos >= 5: la aproximación es válida
qchisq(0.05, df = 4, lower.tail = FALSE)     # valor crítico
pchisq(3.0179, df = 4, lower.tail = FALSE)   # p-valor
#@ fin

#@ p5_aporte
# Dónde está (o no) la diferencia: residuos (O - E)/sqrt(E) de cada celda
round(res$residuals, 2)                      # |residuo| > 2 sería llamativo
#@ fin

## ---------------------------------------------------------------- P6 Fisher
#@ p6
table(datos$Instagram, datos$Ciudad)
# Ayacucho vs Iquitos: filas = (usa, no usa) Instagram; columnas = (Ayacucho, Iquitos)
tabla <- matrix(c(111, 87, 100, 124), 2, 2,
                dimnames = list(Instagram = c("si", "no"), Ciudad = c("Ayacucho", "Iquitos")))
tabla
prop.table(tabla, 2)                         # % por ciudad
fisher.test(tabla, alternative = "greater")  # H1: OR > 1
fisher.test(tabla)                           # bilateral, para comparar
#@ fin

## ---------------------------------------------------------------- P7 Mantel-Haenszel
#@ p7
tabla5 <- table(Género = datos$Género, Lectura = datos$Lectura, Ciudad = datos$Ciudad)
tabla5
mantelhaen.test(tabla5, correct = TRUE)
BreslowDayTest(tabla5)                       # ¿el OR es el mismo en todas las ciudades?
#@ fin

## ---------------------------------------------------------------- P8 independencia
#@ p8
tabla6 <- table(truji$Género, truji$Película)
tabla6
res <- chisq.test(tabla6)
res
round(res$expected, 2)                       # mínimo 6.9: la aproximación vale
qchisq(0.05, df = 3, lower.tail = FALSE)
pchisq(172.38, df = 3, lower.tail = FALSE)
#@ fin

## ---------------------------------------------------------------- P9 asociación
#@ p9
CramerV(tabla6)                              # V de Cramér
ContCoef(tabla6)                             # coeficiente de contingencia de Pearson
assocstats(tabla6)                           # los tres de golpe

# Phi, solo para tablas 2x2
tabla7 <- table(iqui$Género, iqui$Lectura)
tabla7
Phi(tabla7)
assocstats(tabla7)
#@ fin

## ---------------------------------------------------------------- P10 correlación
#@ p10
cor.test(tum$Facebook, tum$Tlectura, alternative = "two.sided", method = "spearman")
cor.test(tum$Facebook, tum$Tlectura, alternative = "two.sided", method = "kendall")
#@ fin

## ---------------------------------------------------------------- ejemplos chicos y cálculos a mano
#@ e_idea
# Moneda: 10 lanzamientos, 8 caras. Bajo H0 (moneda justa) esperaríamos 5 caras.
x <- 8; n <- 10
n * 0.5                                     # esperado bajo H0
dbinom(0:10, size = 10, prob = 0.5)         # la distribución de referencia: P(X = 0), ..., P(X = 10)
sum(dbinom(8:10, 10, 0.5))                  # p-valor: P(X >= 8), "qué tan raro es ver 8 o más"
#@ fin

#@ e_binom
# El p-valor exacto del problema 1 es esa misma suma, pero hacia la cola izquierda:
sum(dbinom(0:100, size = 224, prob = 0.45))   # P(X <= 100)
#@ fin

#@ e_mcnemar
# Dos mediciones a 100 personas: 15 pasaron de "no" a "sí" (b) y 5 de "sí" a "no" (c).
b1 <- 15; c1 <- 5
(b1 - c1)^2 / (b1 + c1)                      # chi-cuadrado de McNemar
pchisq((b1 - c1)^2 / (b1 + c1), df = 1, lower.tail = FALSE)
binom.test(b1, b1 + c1, p = 0.5)$p.value       # versión exacta: b ~ Bin(b + c, 0.5)
#@ fin

#@ e_gof
# Un dado, 60 lanzamientos. Si es justo se espera 10 de cada cara.
obs <- c(5, 8, 9, 8, 10, 20); esp <- rep(10, 6)
contrib <- (obs - esp)^2 / esp
rbind(observado = obs, esperado = esp, aporte = contrib)
sum(contrib)                                # chi-cuadrado
pchisq(sum(contrib), df = 5, lower.tail = FALSE)
#@ fin

#@ p3_aporte
# En qué categorías está la diferencia (Trujillo): aporte de cada una al chi-cuadrado
o <- as.vector(tabla1); e <- sum(o) * proba
data.frame(pelicula = names(tabla1), observado = o, esperado = e,
           aporte = round((o - e)^2 / e, 1), residuo = round((o - e) / sqrt(e), 1))
#@ fin

#@ e_homog
# Dos ciudades, 100 personas cada una: 60 lectores en A, 40 en B.
tab <- matrix(c(60, 40, 40, 60), 2, 2, dimnames = list(c("A", "B"), c("lee", "no lee")))
tab
esp <- outer(rowSums(tab), colSums(tab)) / sum(tab)   # esperado = fila x columna / n
esp                                          # si H0 fuera cierta: 50 y 50 en cada ciudad
sum((tab - esp)^2 / esp)                     # chi-cuadrado a mano
chisq.test(tab, correct = FALSE)$statistic   # R da lo mismo
#@ fin


#@ e_fisher
# La degustación del té: 8 tazas, 4 con leche primero. Ella acierta 3 de las 4.
te <- matrix(c(3, 1, 1, 3), 2, 2, dimnames = list(Dijo = c("leche primero", "té primero"),
                                                   Real = c("leche primero", "té primero")))
te
# Con los márgenes fijos (4 y 4) el número de aciertos "a" es hipergeométrico:
dhyper(0:4, m = 4, n = 4, k = 4)             # P(a = 0), ..., P(a = 4)
sum(dhyper(3:4, 4, 4, 4))                    # p-valor unilateral = P(a >= 3)
fisher.test(te, alternative = "greater")$p.value
#@ fin

#@ e_simpson
# Dos ciudades; éxito = lee. En cada ciudad X lee más que Y, pero al juntarlas parece al revés.
ciudad1 <- matrix(c(80, 20, 70, 30), 2, 2, byrow = TRUE, dimnames = list(c("X", "Y"), c("lee", "no")))
ciudad2 <- matrix(c(30, 70, 2, 8),  2, 2, byrow = TRUE, dimnames = list(c("X", "Y"), c("lee", "no")))
ciudad1 ; ciudad2
juntas <- ciudad1 + ciudad2
prop.table(juntas, 1)[, "lee"]               # juntas: X 55.0 %, Y 65.5 %  (¡al revés!)
cuatro <- array(c(ciudad1, ciudad2), c(2, 2, 2))
(OR_juntas <- (juntas[1,1] * juntas[2,2]) / (juntas[1,2] * juntas[2,1]))
mantelhaen.test(cuatro)$estimate             # OR común controlando la ciudad: > 1
#@ fin

#@ p7_estratos
# Odds ratio dentro de cada ciudad (¿se parecen? eso es lo que verifica Breslow-Day)
round(apply(tabla5, 3, function(m) (m[1,1] * m[2,2]) / (m[1,2] * m[2,1])), 2)
#@ fin

#@ e_v
# El mismo patrón con 10 veces más gente: chi-cuadrado se multiplica por 10, V no cambia
t1 <- matrix(c(30, 20, 20, 30), 2, 2); t10 <- t1 * 10
c(chi2_n100 = unname(chisq.test(t1, correct = FALSE)$statistic),
  chi2_n1000 = unname(chisq.test(t10, correct = FALSE)$statistic))
c(V_n100 = CramerV(t1), V_n1000 = CramerV(t10))
#@ fin

#@ e_spear
# Cinco jóvenes: rangos de Facebook (x) y de lectura (y)
x <- c(1, 2, 3, 4, 5); y <- c(2, 1, 4, 3, 5)
d <- x - y; d
1 - 6 * sum(d^2) / (5 * (5^2 - 1))           # fórmula de Spearman
cor(x, y)                                    # Pearson sobre los rangos: lo mismo
#@ fin

## ---------------------------------------------------------------- PC1 (alfa = 0.04)
#@ pc0
# ruta relativa a la carpeta de la clase 1; en RStudio basta "PC1.xlsx" dentro de su carpeta
PC1 <- read_xlsx("../../practicas-calificadas/PC1/PC1.xlsx")
table(PC1$sede)
#@ fin

#@ pc1
orden <- c("Muy insatisfecho", "Insatisfecho", "Neutral", "Satisfecho", "Muy satisfecho")
sur <- subset(PC1, sede == "Sur")
s1 <- as.numeric(factor(sur$satisfacción1, levels = orden))   # 1 = peor ... 5 = mejor
s2 <- as.numeric(factor(sur$satisfacción2, levels = orden))
cor.test(s1, s2, alternative = "greater", method = "spearman", exact = FALSE)
#@ fin

#@ pc1_mal
# Sin 'levels', R ordena las categorías alfabéticamente y los números no significan nada
levels(factor(sur$satisfacción1))
cor.test(as.numeric(factor(sur$satisfacción1)), as.numeric(factor(sur$satisfacción2)),
         alternative = "greater", method = "spearman", exact = FALSE)
#@ fin

#@ pc2
este <- subset(PC1, sede == "Este")
table(llegar = este$consulta1, salir = este$consulta2)
StuartMaxwellTest(este$consulta1, este$consulta2)
#@ fin

#@ pc3
centro <- subset(PC1, sede == "Centro")
tc <- table(centro$contacto); tc                      # orden: Email, Llamada, WhatsApp
pc <- c(0.30, 0.20, 0.50)                             # en ese mismo orden
res <- chisq.test(tc, p = pc); res
res$expected
multinomial.test(as.vector(tc), p = pc)
#@ fin

#@ pc4
norte <- subset(PC1, sede == "Norte")
table(norte$pago)
binom.test(46, 134, p = 0.35, alternative = "less")
binom.test(134 - 46, 134, conf.level = 0.96)$conf.int   # proporción que NO paga en efectivo
#@ fin

#@ pc5
h <- subset(PC1, sede != "Este" & género == "Masculino")
th <- table(h$sede, ifelse(h$actividad == "Yoga", "Yoga", "Otra")); th
prop.table(th, 1)
res <- chisq.test(th); res
res$expected
#@ fin

#@ pc5_mal
todos <- subset(PC1, sede != "Este")      # lo que hace la solución del profesor
mantelhaen.test(ifelse(todos$actividad == "Yoga", 1, 0), todos$género, todos$sede)
#@ fin

#@ pc6
table(PC1$sede, PC1$nivel == "Principiante")
m <- matrix(c(30, 77, 34, 100), 2, 2,
            dimnames = list(c("Principiante", "Otro"), c("Sur", "Norte")))
m
fisher.test(m, alternative = "less")
#@ fin

## ---------------------------------------------------------------- figuras
#@fig fig_binom
svg("figs/fig_binom.svg", width = 7.2, height = 3.1, bg = "transparent")
par(mar = c(4, 4, 1.2, 1), family = "sans", cex = .9)
x <- 70:130; px <- dbinom(x, 224, 0.45)
barplot(px, names.arg = x, col = ifelse(x <= 100, "#e07a5f", "#c7d2e0"), border = NA,
        xlab = "X = jóvenes de Iquitos que usan Instagram (n = 224, π0 = 0.45)", ylab = "P(X = x)",
        space = 0.15, cex.names = .7)
legend("topright", bty = "n", fill = c("#e07a5f"), border = NA,
       legend = "P(X ≤ 100) = 0.4848 → p-valor")
dev.off()
#@ fin

#@fig fig_chisq
svg("figs/fig_chisq.svg", width = 7.2, height = 3.1, bg = "transparent")
par(mar = c(4, 4, 1.2, 1), family = "sans", cex = .9)
xx <- seq(0, 16, length.out = 400)
plot(xx, dchisq(xx, 4), type = "l", lwd = 2, col = "#334155", xlab = expression(chi^2~~"(4 gl)"), ylab = "densidad")
crit <- qchisq(.95, 4)
xr <- seq(crit, 16, length.out = 100)
polygon(c(crit, xr, 16), c(0, dchisq(xr, 4), 0), col = "#e07a5f", border = NA)
abline(v = 3.0179, lwd = 2, col = "#2a9d8f")
text(3.0179, .17, "observado = 3.02", pos = 4, col = "#2a9d8f", cex = .9)
text(crit, .06, "crítico = 9.49\n(zona de rechazo, 5 %)", pos = 4, col = "#c2410c", cex = .85)
dev.off()
#@ fin

#@fig fig_mosaico
svg("figs/fig_mosaico.svg", width = 7.2, height = 3.2, bg = "transparent")
par(mar = c(3, 4, 1.2, 1), family = "sans", cex = .9)
tt <- table(Género = truji$Género, Película = truji$Película)
pct <- prop.table(tt, 1) * 100              # % de cada género que prefiere cada película
b <- barplot(pct, beside = TRUE, col = c("#e9a6a6", "#7fa6cc"), border = NA, ylim = c(0, 85),
             ylab = "% dentro de cada género")
text(b, pct, sprintf("%.0f%%", pct), pos = 3, cex = .8)
legend("top", fill = c("#e9a6a6", "#7fa6cc"), border = NA, bty = "n", legend = rownames(tt))
dev.off()
#@ fin

## ---------------------------------------------------------------- figuras de teoría
#@fig t_pvalor
svg("figs/t_pvalor.svg", width = 7.2, height = 3, bg = "transparent")
par(mar = c(4, 4, 2, 1), cex = .9)
px <- dbinom(0:10, 10, .5)
b <- barplot(px, names.arg = 0:10, col = ifelse(0:10 >= 8, "#e07a5f", "#c7d2e0"), border = NA,
             ylim = c(0, .31), xlab = "caras en 10 lanzamientos de una moneda justa", ylab = "probabilidad")
text(b, px, sprintf("%.3f", px), pos = 3, cex = .72)
text(b[6], .298, "lo esperado: 5", col = "#334155", cex = .85)
text(b[10], .12, "p-valor = 0.055\n(8, 9 o 10 caras)", col = "#c2410c", cex = .85)
dev.off()
#@ fin

#@fig t_normal
svg("figs/t_normal.svg", width = 7.2, height = 2.6, bg = "transparent")
par(mfrow = c(1, 3), mar = c(3, 2, 2.2, .5), cex = .8)
for (n in c(8, 30, 200)) {
  p <- .1; m <- n * p; s <- sqrt(n * p * (1 - p)); k <- 0:ceiling(m + 4 * s)
  plot(k, dbinom(k, n, p), type = "h", lwd = if (n > 100) 2.5 else 5, lend = 1, col = "#9bb0c9",
       main = sprintf("n = %d,  n·π0 = %g", n, m), xlab = "", ylab = "", bty = "l", ylim = c(0, dbinom(floor(m), n, p) * 1.15))
  curve(dnorm(x, m, s), from = -1, to = max(k), add = TRUE, col = "#c2410c", lwd = 2)
}
dev.off()
#@ fin

#@fig t_dado
svg("figs/t_dado.svg", width = 7.2, height = 2.9, bg = "transparent")
par(mar = c(3, 4, 1.5, 1), cex = .9)
obs <- c(5, 8, 9, 8, 10, 20)
b <- barplot(obs, names.arg = paste("cara", 1:6), col = ifelse(obs == 20, "#e07a5f", "#c7d2e0"), border = NA,
             ylim = c(0, 24), ylab = "conteo")
abline(h = 10, lty = 2, lwd = 2, col = "#334155")
text(b, ifelse(obs > 10, obs + 1.5, obs - 1.5), sprintf("aporta %.1f", (obs - 10)^2 / 10), cex = .8)
text(b[1], 11.6, "esperado = 10", cex = .8)
dev.off()
#@ fin

#@fig t_chi
svg("figs/t_chi.svg", width = 7.2, height = 3, bg = "transparent")
par(mar = c(4, 4, 1, 1), cex = .9)
gl <- c(1, 3, 6); col <- c("#c2410c", "#0f766e", "#334155")
x <- seq(.15, 18, length.out = 500)
plot(x, dchisq(x, 1), type = "n", ylim = c(0, .45), xlab = "valor del estadístico χ²", ylab = "densidad", bty = "l")
for (i in 1:3) {
  lines(x, dchisq(x, gl[i]), col = col[i], lwd = 2)
  crit <- qchisq(.95, gl[i]); segments(crit, 0, crit, .22, col = col[i], lwd = 2, lty = 2)
  text(crit, .22, sprintf("%.2f", crit), pos = 3, col = col[i], cex = .85)
}
legend("topright", bty = "n", lwd = 2, col = col, legend = paste(gl, "gl"), title = "línea punteada: crítico al 5 %")
dev.off()
#@ fin

#@fig t_mcnemar
svg("figs/t_mcnemar.svg", width = 7.2, height = 2.6, bg = "transparent")
par(mar = c(.5, .5, .5, .5), cex = .9)
plot(NA, xlim = c(0, 10), ylim = c(0, 4), axes = FALSE, xlab = "", ylab = "")
caja <- function(x, y, col, t) { rect(x, y, x + 2.3, y + 1.4, col = col, border = NA); text(x + 1.15, y + .7, t) }
text(c(2.95, 5.35), 3.6, c("después: no", "después: sí"), font = 2)
text(.8, c(2.4, .9), c("antes: no", "antes: sí"), font = 2)
caja(1.8, 1.7, "#e5e7eb", "a\nno cambian"); caja(4.2, 1.7, "#f6b8a8", "b\nno → sí")
caja(1.8, .2, "#a7d8cf", "c\nsí → no");     caja(4.2, .2, "#e5e7eb", "d\nno cambian")
text(8.3, 2.3, "Solo b y c informan:\n¿se reparten 50 / 50?", cex = 1)
text(8.3, 1, "gris: se ignoran", col = "#6b7280")
dev.off()
#@ fin

#@fig t_fisher
svg("figs/t_fisher.svg", width = 7.2, height = 2.9, bg = "transparent")
par(mar = c(4, 4, 1, 1), cex = .9)
pa <- dhyper(0:4, 4, 4, 4)
b <- barplot(pa, names.arg = 0:4, col = ifelse(0:4 >= 3, "#e07a5f", "#c7d2e0"), border = NA, ylim = c(0, .6),
             xlab = "aciertos posibles (a) si solo adivina", ylab = "P(a)")
text(b, pa, sprintf("%.3f", pa), pos = 3, cex = .85)
text(b[5], .26, "p-valor = 0.243\n(3 o 4 aciertos)", col = "#c2410c", cex = .85)
dev.off()
#@ fin

#@fig t_simpson
svg("figs/t_simpson.svg", width = 7.2, height = 2.9, bg = "transparent")
par(mar = c(3, 4, 2, 1), cex = .9)
m <- cbind("ciudad 1" = c(80, 70), "ciudad 2" = c(30, 20), "las dos juntas" = c(55, 65.5))
b <- barplot(m, beside = TRUE, col = c("#0f766e", "#e9a15f"), border = NA, ylim = c(0, 100), ylab = "% que lee")
text(b, m, paste0(m, "%"), pos = 3, cex = .8)
abline(v = mean(c(b[2, 2], b[1, 3])), lty = 3)
legend("topright", fill = c("#0f766e", "#e9a15f"), border = NA, bty = "n", legend = c("X", "Y"), horiz = TRUE)
dev.off()
#@ fin

#@fig t_v
svg("figs/t_v.svg", width = 7.2, height = 2.5, bg = "transparent")
par(mfrow = c(1, 3), mar = c(2.2, 2.5, 2.2, .5), cex = .8)
for (a in list(c(50, "V = 0: nada"), c(60, "V = 0.2: débil"), c(95, "V = 0.9: fuerte"))) {
  p <- as.numeric(a[1])
  barplot(matrix(c(p, 100 - p, 100 - p, p), 2), names.arg = c("grupo A", "grupo B"),
          col = c("#7fa6cc", "#e9e3d5"), border = NA, main = a[2])
}
dev.off()
#@ fin

#@fig t_spear
svg("figs/t_spear.svg", width = 7.2, height = 2.9, bg = "transparent")
par(mfrow = c(1, 2), mar = c(4, 4, 2.2, 1), cex = .85)
x <- 1:12; y <- exp(x / 2.2)
plot(x, y, pch = 19, col = "#c2410c", bty = "l", xlab = "x", ylab = "y",
     main = sprintf("valores: Pearson = %.2f", cor(x, y)))
plot(rank(x), rank(y), pch = 19, col = "#0f766e", bty = "l", xlab = "rango de x", ylab = "rango de y",
     main = sprintf("rangos: Spearman = %.2f", cor(rank(x), rank(y))))
dev.off()
#@ fin
