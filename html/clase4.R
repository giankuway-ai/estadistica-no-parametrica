## Clase 4 · Varias muestras independientes y relacionadas
## Datos: clases/04_varias-muestras-independientes/Caso 4.xlsx

#@ prep
library(readxl)
library(kSamples)        # Anderson-Darling k muestras
library(agricolae)       # mediana, Kruskal-Wallis, Van der Waerden, Friedman, Durbin
library(clinfun)         # Jonckheere-Terpstra
library(lawstat)         # Levene / Brown-Forsythe
library(coin)            # Klotz, Conover
library(RVAideMemoire)   # Q de Cochran
library(PMCMRplus)       # comparaciones de Quade
library(crank)           # Page
library(Skillings.Mack)
Caso4 <- as.data.frame(read_xlsx("Caso 4.xlsx"))
Caso4$Centro <- factor(Caso4$Centro)
table(Caso4$Centro)
A <- subset(Caso4, Centro == "A"); B <- subset(Caso4, Centro == "B"); C <- subset(Caso4, Centro == "C")

# Comparaciones múltiples de Conover (rangos al cuadrado)
compara_conover <- function(y, g, alfa){
  g <- factor(g); R <- rank((y - ave(y, g))^2); S <- R^2
  n <- length(y); k <- nlevels(g); ni <- table(g); Ti <- tapply(S, g, sum); Tb <- sum(S)/n
  V <- (sum(R^4) - n*Tb^2)/(n - 1); Tc <- (sum(Ti^2/ni) - n*Tb^2)/V
  for (p in combn(levels(g), 2, simplify = FALSE)) {
    dif <- abs(Ti[[p[1]]]/ni[[p[1]]] - Ti[[p[2]]]/ni[[p[2]]])
    crit <- qt(1 - alfa/2, n - k)*sqrt((1/ni[[p[1]]] + 1/ni[[p[2]]])*V*(n - 1 - Tc)/(n - k))
    cat(sprintf("%-22s diferencia %7.1f   crítico %7.1f   %s\n", paste(p, collapse = " - "), dif, crit,
                if (dif > crit) "DIFIEREN" else "no difieren"))
  }
}
#@ fin

## ------------ forma
#@ p1
tapply(Caso4$Peso1, Caso4$Centro, mean)
kSamples::ad.test(Peso1 ~ Centro, data = Caso4)
#@ fin

## ------------ posición
#@ p2
Median.test(Caso4$Peso1, Caso4$Centro, alpha = 0.03, console = TRUE, group = FALSE)
#@ fin

#@ e_kw
g <- rep(c("X", "Y", "Z"), each = 3); y <- c(2, 4, 5,  6, 7, 9,  8, 10, 11)
r <- rank(y); Rj <- tapply(r, g, sum); Rj
H <- 12/(9*10) * sum(Rj^2/3) - 3*10; H
kruskal.test(y, factor(g))$statistic
#@ fin

#@ p3
kruskal.test(Peso1 ~ Centro, data = Caso4)
agricolae::kruskal(Caso4$Peso1, Caso4$Centro, alpha = 0.03, group = FALSE, console = TRUE)
#@ fin

#@ p4
waerden.test(Caso4$Peso1, Caso4$Centro, alpha = 0.03, console = TRUE)
#@ fin

#@ p5
tapply(Caso4$Peso2, Caso4$Centro, median)
jonckheere.test(Caso4$Peso2, factor(Caso4$Centro, ordered = TRUE), alternative = "increasing")
#@ fin

## ------------ dispersión
#@ p6
tapply(Caso4$Peso1, Caso4$Centro, sd)
levene.test(Caso4$Peso1, group = Caso4$Centro)                      # Brown-Forsythe (mediana)
fligner.test(Caso4$Peso1, Caso4$Centro)
#@ fin

#@ p7
klotz_test(Peso1 ~ Centro, data = Caso4)
coin::conover_test(Peso1 ~ Centro, data = Caso4)
compara_conover(Caso4$Peso1, Caso4$Centro, alfa = 0.03)
#@ fin

## ------------ muestras relacionadas
#@ p8
res <- c(C$Colesterol1, C$Colesterol2, C$Colesterol3)
tra <- factor(rep(1:3, each = 40)); blo <- factor(rep(1:40, 3))
cochran.qtest(res ~ tra | blo, p.method = "fdr")
#@ fin

#@ e_friedman
m <- rbind(p1 = c(5, 7, 9), p2 = c(6, 5, 8), p3 = c(4, 6, 7), p4 = c(5, 8, 9))
colnames(m) <- c("A", "B", "C")
r <- t(apply(m, 1, rank)); r                       # rangos DENTRO de cada persona
R <- colSums(r); R
12/(4*3*4) * sum(R^2) - 3*4*4                      # chi-cuadrado de Friedman
friedman.test(m)$statistic
#@ fin

#@ p9
peso <- c(A$Peso1, A$Peso2, A$Peso3); metodo <- factor(rep(1:3, each = 33)); paciente <- factor(rep(1:33, 3))
agricolae::friedman(paciente, metodo, peso, alpha = 0.03, group = TRUE, console = TRUE)
#@ fin

#@ p10
quade.test(peso, metodo, paciente)
quadeAllPairsTest(y = peso, groups = metodo, blocks = paciente)
#@ fin

#@ p11
sapply(B[, c("Peso1", "Peso2", "Peso3")], median)
page.trend.test(x = B[, c("Peso1", "Peso2", "Peso3")], ranks = FALSE)
#@ fin

#@ p12
estudiantes <- gl(14, 4)
definicion <- c(1,3,4,6, 2,3,5,6, 1,2,6,7, 4,5,6,7, 2,5,7,8, 1,4,7,8, 3,4,5,8,
                1,2,3,8, 3,6,7,8, 1,5,6,8, 2,4,6,8, 1,2,4,5, 2,3,4,7, 1,3,5,7)
puntajes <- c(3,1,4,2, 4,1,3,2, 2,4,1,3, 2,4,1,3, 4,3,2,1, 1,2,4,3, 1,3,4,2,
              2,4,1,3, 1,2,3,4, 1,4,2,3, 4,2,1,3, 1,3,2,4, 4,2,1,3, 2,1,4,3)
durbin.test(estudiantes, definicion, puntajes, alpha = 0.05, group = TRUE, console = TRUE)
#@ fin

#@ p13
res <- c(C$Peso1, C$Peso2, C$Peso3); tra <- rep(1:3, each = 40); blo <- rep(1:40, 3)
sm <- capture.output(s <- Ski.Mack(y = res, groups = tra, blocks = blo))
cat(head(sm, 3), sep = "\n")
#@ fin

## ------------ PC4 (alfa = 0.05)
#@ pc40
PC4 <- as.data.frame(read_xlsx("../../practicas-calificadas/PC4/PC4.xlsx"))
table(PC4$Raza)
#@ fin

#@ pc4_1
kSamples::ad.test(PC4$Globulos_Blancos10mg ~ factor(PC4$Raza))$ad     # misma forma
kruskal.test(Globulos_Blancos10mg ~ factor(Raza), data = PC4)
#@ fin

#@ pc4_2
tres <- subset(PC4, Raza %in% c("Beagle", "Labrador", "Gran Danes"))
table(tres$Raza)
coin::conover_test(Peso20mg ~ factor(Raza), data = tres)
tapply(tres$Peso20mg, tres$Raza, sd)
compara_conover(tres$Peso20mg, tres$Raza, alfa = 0.05)
#@ fin

#@ pc4_2mal
mal <- subset(PC4, Raza == c("Beagle", "Labrador", "Gran Danes"))     # como en el archivo del profesor
table(mal$Raza)
coin::conover_test(Peso20mg ~ factor(Raza), data = mal)
#@ fin

#@ pc4_3
raza <- factor(PC4$Raza, levels = c("Gran Danes", "Pastor Aleman", "Labrador", "Beagle", "Chihuahua"), ordered = TRUE)
tapply(PC4$Anticuerpos40mg, raza, median)
jonckheere.test(PC4$Anticuerpos40mg, raza, alternative = "decreasing")
#@ fin

#@ pc4_4
beagle <- subset(PC4, Raza == "Beagle")
temp <- beagle[, c("Temperatura80mg", "Temperatura40mg", "Temperatura20mg", "Temperatura10mg")]
sapply(temp, median)                       # de dosis alta a baja: ¿sube la temperatura?
page.trend.test(temp, ranks = FALSE)       # H1: crece de izquierda a derecha
#@ fin

#@ pc4_5
gd <- subset(PC4, Raza == "Gran Danes")
M <- as.matrix(gd[, c("Anticuerpos10mg", "Anticuerpos20mg", "Anticuerpos40mg", "Anticuerpos80mg")])
entre <- (M >= 10 & M <= 20) * 1           # "inclusive"
colMeans(entre)
dosis <- factor(rep(c(10, 20, 40, 80), each = 15)); perro <- factor(rep(1:15, 4))
cochran.qtest(as.vector(entre) ~ dosis | perro, p.method = "fdr")
#@ fin

## ---------------- figuras
#@fig p1_fig
svg("figs/p1_fig.svg", width = 7.2, height = 2.9, bg = "transparent")
par(mar = c(3, 4, 1, 1), cex = .85)
boxplot(Peso1 ~ Centro, data = Caso4, col = c("#c7d2e0", "#c7d2e0", "#c7d2e0", "#f6b8a8"), ylab = "Peso1", xlab = "")
abline(h = median(Caso4$Peso1), lty = 2); text(3.5, 9.15, "línea punteada: mediana global", cex = .8)
dev.off()
#@ fin

#@fig t_tendencia
svg("figs/t_tendencia.svg", width = 7.2, height = 2.4, bg = "transparent")
par(mfrow = c(1, 2), mar = c(3, 3, 2, 1), cex = .85)
plot(1:4, c(5, 8, 4, 7), type = "b", pch = 19, lwd = 2, xaxt = "n", ylab = "", xlab = "", bty = "l", main = "«alguno difiere» (Kruskal-Wallis)"); axis(1, 1:4)
plot(1:4, c(4, 5, 6.5, 8), type = "b", pch = 19, lwd = 2, col = "#0f766e", xaxt = "n", ylab = "", xlab = "", bty = "l", main = "«van en orden» (Jonckheere)"); axis(1, 1:4)
dev.off()
#@ fin

#@fig t_bloques
svg("figs/t_bloques.svg", width = 7.2, height = 2.7, bg = "transparent")
par(mfrow = c(1, 3), mar = c(2, 3, 2.4, .5), cex = .8)
dib <- function(M, titulo) { plot(NA, xlim = c(.5, ncol(M) + .5), ylim = c(nrow(M) + .5, .5), xaxt = "n", yaxt = "n", xlab = "", ylab = "persona", main = titulo, bty = "n")
  axis(1, 1:ncol(M), paste0("T", 1:ncol(M)), tick = FALSE)
  for (i in 1:nrow(M)) for (j in 1:ncol(M)) rect(j - .42, i - .42, j + .42, i + .42, col = if (M[i, j]) "#0f766e" else "#eeeae0", border = NA) }
dib(matrix(1, 6, 4), "completo\nFriedman, Quade, Page")
b <- matrix(0, 6, 4); pares <- list(c(1,2), c(3,4), c(1,3), c(2,4), c(1,4), c(2,3)); for (i in 1:6) b[i, pares[[i]]] <- 1
dib(b, "incompleto balanceado\nDurbin")
m <- matrix(1, 6, 4); m[2, 3] <- m[4, 1] <- m[5, 4] <- 0
dib(m, "faltantes sueltos\nSkillings-Mack")
dev.off()
#@ fin

#@fig p9_fig
svg("figs/p9_fig.svg", width = 7.2, height = 2.8, bg = "transparent")
par(mar = c(3, 4, 1, 1), cex = .85)
matplot(1:3, t(as.matrix(A[, c("Peso1", "Peso2", "Peso3")])), type = "l", lty = 1, col = rgb(15, 118, 110, 70, maxColorValue = 255), xaxt = "n", xlab = "", ylab = "peso", bty = "l")
axis(1, 1:3, c("método 1", "método 2", "método 3"))
lines(1:3, sapply(A[, c("Peso1", "Peso2", "Peso3")], median), lwd = 4, col = "#c2410c")
dev.off()
#@ fin
