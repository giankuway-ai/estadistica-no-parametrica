## Clase 3 · Muestras pareadas y dos muestras independientes
## Datos: clases/03_pareadas-y-dos-independientes/Caso 3.xlsx

#@ prep
library(readxl)
library(BSDA)            # signos
library(lawstat)         # simetría
library(exactRankTests)  # Wilcoxon, Ansari-Bradley exactas
library(PairedData)      # Grambsch, McCulloch
library(DescTools)       # rachas WW, Siegel-Tukey, Moses
library(RVAideMemoire)   # Fligner-Policello
library(coin)            # Conover
library(nonpar)          # Miller
Caso3 <- read_xlsx("Caso 3.xlsx")
mas <- subset(Caso3, Género == "Masculino")
fem <- subset(Caso3, Género == "Femenino")
c(hombres = nrow(mas), mujeres = nrow(fem))
#@ fin

## ------------ pareadas
#@ p1
d <- mas$WebD - mas$WebA
table(sign(d))                                   # -1 empeora, 0 igual, 1 mejora
SIGN.test(x = mas$WebD, y = mas$WebA, alternative = "greater")$p.value
binom.test(13, 20, 0.5, alternative = "greater")$p.value     # es la misma prueba
pnorm((13 - 0.5 - 10)/(sqrt(20)/2), lower.tail = FALSE)      # normal con corrección
#@ fin

#@ p2
symmetry.test(d, boot = FALSE)                   # supuesto de Wilcoxon
wilcox.exact(mas$WebD, mas$WebA, paired = TRUE, alternative = "greater")
wilcox.exact(mas$WebD, mas$WebA, paired = TRUE, conf.int = TRUE, conf.level = 0.96)$conf.int
#@ fin

#@ p3
c(var_antes = var(mas$WebA), var_despues = var(mas$WebD))
grambsch.Var.test(x = mas$WebA, y = mas$WebD, alternative = "greater")
#@ fin

#@ p4
mcculloch.Var.test(x = mas$WebA, y = mas$WebD, alternative = "greater")
#@ fin

## ------------ independientes: forma
#@ p5
ks.test(mas$Ingresos, fem$Ingresos)
#@ fin

#@ p6
RunsTest(mas$Ingresos, fem$Ingresos)
#@ fin

## ------------ posición
#@ e_mw
A <- c(3, 5, 8); B <- c(6, 9, 10, 12)
r <- rank(c(A, B)); rbind(dato = c(A, B), rango = r, grupo_A = rep(1:0, c(3, 4)))
W <- sum(r[1:3]); c(suma_rangos_A = W, U_A = W - 3*4/2)
wilcox.test(A, B)$p.value
#@ fin

#@ p7
c(mediana_F = median(fem$Ingresos), mediana_M = median(mas$Ingresos))
wilcox.exact(fem$Ingresos, mas$Ingresos, mu = 10, alternative = "greater")
wilcox.exact(fem$Ingresos, mas$Ingresos, conf.int = TRUE, conf.level = 0.96)$conf.int
#@ fin

#@ p8
symmetry.test(fem$Familiaridad, boot = FALSE)$p.value
symmetry.test(mas$Familiaridad, boot = FALSE)$p.value
c(sd_F = sd(fem$Familiaridad), sd_M = sd(mas$Familiaridad))
fp.test(fem$Familiaridad, mas$Familiaridad, delta = 0, alternative = "two.sided")
symmetry.test(mas$Ingresos, boot = FALSE)$p.value     # aquí FP no sería válida
#@ fin

#@ p8_pot
potencia <- function(n, mu1, mu2, des, r, alfa){
  t_ <- mw <- fp <- numeric(r)
  for (i in 1:r){
    a <- rnorm(n, mu1, des); b <- rnorm(n, mu2, des)
    t_[i] <- t.test(a, b, var.equal = TRUE)$p.value
    mw[i] <- wilcox.exact(a, b)$p.value
    fp[i] <- fp.test(a, b)$p.value
  }
  c(t_student = mean(t_ < alfa), mann_whitney = mean(mw < alfa), fligner = mean(fp < alfa))*100
}
set.seed(1)
potencia(n = 20, mu1 = 10, mu2 = 12, des = 2, r = 1000, alfa = 0.05)
#@ fin

## ------------ dispersión y extremos
#@ p9
conover_test(Horas ~ factor(Género), data = Caso3)
#@ fin

#@ p10
MosesTest(mas$Horas, fem$Horas, extreme = 0)
MosesTest(fem$Horas, mas$Horas, extreme = 0)
MosesTest(fem$Horas, mas$Horas, extreme = 3)
#@ fin

#@ p11
mood.test(mas$Ingresos, fem$Ingresos, alternative = "greater")
ansari.exact(mas$Ingresos, fem$Ingresos, alternative = "greater")
SiegelTukeyTest(mas$Ingresos, fem$Ingresos, alternative = "greater")
miller.jack(mas$Ingresos, fem$Ingresos, alpha = 0.04, alternative = "g")
c(sd_M = sd(mas$Ingresos), sd_F = sd(fem$Ingresos))
#@ fin

## ------------ PC3 (alfa = 0.04)
#@ pc30
int <- read_xlsx("../../practicas-calificadas/PC3/PC3.xlsx", sheet = 1)
con <- read_xlsx("../../practicas-calificadas/PC3/PC3.xlsx", sheet = 2)
c(intervencion = nrow(int), control = nrow(con))
#@ fin

#@ pc3_1
symmetry.test(int$Energia_despues - int$Energia_antes, boot = FALSE)$p.value
wilcox.exact(int$Energia_despues, int$Energia_antes, paired = TRUE, alternative = "greater")
wilcox.exact(int$Energia_despues, int$Energia_antes, paired = TRUE, conf.int = TRUE, conf.level = 0.96)$conf.int
#@ fin

#@ pc3_2
grambsch.Var.test(int$IMC_despues, int$IMC_antes, alternative = "less")
c(var_antes = var(int$IMC_antes), var_despues = var(int$IMC_despues))
#@ fin

#@ pc3_3
RunsTest(int$Edad, con$Edad)                      # misma forma
wilcox.exact(int$Edad, con$Edad)
wilcox.exact(int$Edad, con$Edad, conf.int = TRUE, conf.level = 0.96)$conf.int
#@ fin

#@ pc3_4
wilcox.exact(int$Actividad, con$Actividad)$p.value        # medianas iguales
ansari.exact(int$Actividad, con$Actividad, alternative = "greater")
#@ fin

#@ pc3_5
c(mediana_int = median(int$IMC_antes), mediana_con = median(con$IMC))
imc <- c(int$IMC_antes, con$IMC); grupo <- factor(rep(c("intervención", "control"), c(40, 40)))
conover_test(imc ~ grupo)
#@ fin

## ---------------- figuras
#@fig t_pares
svg("figs/t_pares.svg", width = 7.2, height = 2.8, bg = "transparent")
par(mfrow = c(1, 2), mar = c(3, 4, 2, 1), cex = .85)
a <- c(4, 5, 3, 6, 5, 7, 4, 6); dd <- c(6, 7, 3, 7, 4, 9, 6, 7)
plot(NA, xlim = c(.8, 2.2), ylim = c(2, 10), xaxt = "n", xlab = "", ylab = "puntaje", bty = "l", main = "pareadas: cada persona consigo")
axis(1, 1:2, c("antes", "después")); segments(1, a, 2, dd, col = ifelse(dd > a, "#0f766e", ifelse(dd < a, "#c2410c", "#9ca3af")), lwd = 2); points(rep(1:2, each = 8), c(a, dd), pch = 19)
stripchart(list(grupo1 = a, grupo2 = dd), vertical = TRUE, method = "jitter", pch = 19, col = c("#0f766e", "#c2410c"), main = "independientes: personas distintas", ylim = c(2, 10))
dev.off()
#@ fin

#@fig t_formas
svg("figs/t_formas.svg", width = 7.2, height = 2.4, bg = "transparent")
par(mfrow = c(1, 3), mar = c(1.5, 1, 2, 1), cex = .8)
x <- seq(-6, 10, .05)
g <- function(a, b, t) { plot(x, a, type = "l", lwd = 2, col = "#0f766e", main = t, axes = FALSE, xlab = "", ylab = "", ylim = c(0, max(a, b))); lines(x, b, lwd = 2, col = "#c2410c") }
g(dnorm(x, 0, 1.3), dnorm(x, 4, 1.3), "cambia la posición")
g(dnorm(x, 2, 1), dnorm(x, 2, 3), "cambia la dispersión")
g(dnorm(x, 2, 1.5), dexp(pmax(x, 0), .5) * (x >= 0), "cambia la forma")
dev.off()
#@ fin

#@fig p5_fig
svg("figs/p5_fig.svg", width = 7.2, height = 3, bg = "transparent")
par(mar = c(4, 4, 1, 1), cex = .85)
plot(ecdf(mas$Ingresos), col = "#0f766e", main = "", xlab = "ingresos", ylab = "proporción acumulada", pch = 20, verticals = TRUE)
lines(ecdf(fem$Ingresos), col = "#c2410c", pch = 20, verticals = TRUE)
legend("bottomright", bty = "n", lwd = 2, col = c("#0f766e", "#c2410c"), legend = c("hombres", "mujeres"))
dev.off()
#@ fin

#@fig t_rangos
svg("figs/t_rangos.svg", width = 7.2, height = 3, bg = "transparent")
par(mar = c(.5, .5, .5, .5), cex = .85)
plot(NA, xlim = c(-3.2, 10.5), ylim = c(0, 5.6), axes = FALSE, xlab = "", ylab = "")
filas <- list("Mann-Whitney (orden)" = 1:10, "Ansari-Bradley" = c(1:5, 5:1),
              "Siegel-Tukey" = c(1, 4, 5, 8, 9, 10, 7, 6, 3, 2), "Mood (dist. al centro)²" = (1:10 - 5.5)^2)
text(1:10, 5.2, paste0("x(", 1:10, ")"), col = "#6b7280")
for (i in seq_along(filas)) { y <- 5.2 - i * 1.15; text(-.2, y, names(filas)[i], adj = 1); v <- filas[[i]]
  rect(1:10 - .42, y - .38, 1:10 + .42, y + .38, col = rgb(15, 118, 110, alpha = 25 + 110 * v / max(v), maxColorValue = 255), border = NA); text(1:10, y, v) }
dev.off()
#@ fin
