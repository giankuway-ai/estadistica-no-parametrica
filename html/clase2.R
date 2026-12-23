## Clase 2 · Una muestra: aleatoriedad, bondad de ajuste, simetría, posición y atípicos
## Datos: clases/02_bondad-de-ajuste-y-aleatoriedad/Caso 2.xlsx

#@ prep
library(readxl)
library(nortest)    # Pearson, Lilliefors, AD, CvM, Shapiro-Francia
library(goftest)    # CvM y AD con parámetros fijos
library(fBasics)    # D'Agostino
library(moments)    # Jarque-Bera
library(tseries)    # rachas
library(DescTools)  # Bartels
library(lawstat)    # simetría
library(BSDA)       # signos
library(exactRankTests)  # Wilcoxon exacta
library(outliers)   # Grubbs, Dixon
library(EnvStats)   # Rosner
Caso2 <- read_xlsx("Caso 2.xlsx")
monto <- Caso2$Monto
conc <- Caso2$Concurrencia
summary(monto)
#@ fin

## ---------------- aleatoriedad
#@ e_rachas
s <- c("+","+","+","-","-","+","-","-","-","-")    # 10 observaciones sobre/bajo la mediana
rle(s)$values                                      # cada tramo igual es una racha
R <- length(rle(s)$values); n1 <- sum(s == "+"); n2 <- sum(s == "-")
c(R = R, n1 = n1, n2 = n2)
c(esperado = 1 + 2*n1*n2/(n1+n2))
#@ fin

#@ p1
med <- median(conc); med
signo <- factor(conc > med)
table(signo)
length(rle(as.vector(signo))$values)     # número de rachas observado
tseries::runs.test(signo)
#@ fin

#@ p2
BartelsRankTest(conc)
#@ fin

## ---------------- bondad de ajuste
#@ e_ks
x <- c(2, 4, 5, 7, 9)                               # 5 datos; H0: uniforme(0, 10)
F0 <- x / 10
rbind(x = x, F_antes = (0:4)/5, F_despues = (1:5)/5, F0 = F0)
D <- max(pmax(abs((1:5)/5 - F0), abs((0:4)/5 - F0))); D
ks.test(x, "punif", 0, 10)$statistic
#@ fin

#@ p3
# Pesos simulados (n = 200): sabemos que vienen de una N(78, 3)
set.seed(2)
pesos <- round(rnorm(200, 78, 3), 1)
ks.test(pesos, "pnorm", 78, 3)     # H0 totalmente especificada: válido
ks.test(pesos, "pexp")             # contra una exponencial(1): se rechaza, como debe
#@ fin

#@ p4
lillie.test(monto)                                  # parámetros estimados: correcto
ks.test(monto, "pnorm", mean(monto), sd(monto))     # mismo D, p-valor inválido
ks.test(monto, "pnorm")                             # contra N(0,1): sin sentido
#@ fin

#@ p5
nortest::ad.test(monto)                             # ajusta por estimar media y sd
nortest::cvm.test(monto)
goftest::ad.test(monto, "pnorm", mean(monto), sd(monto))$p.value    # asume parámetros fijos: inflado
goftest::cvm.test(monto, "pnorm", mean(monto), sd(monto))$p.value
#@ fin

## chi-cuadrado
#@ p6
set.seed(12)
respu <- sample(0:5, 80, TRUE)
tabla <- table(respu); tabla
p <- mean(respu)/5; p                    # un parámetro estimado
prob <- dbinom(0:5, 5, p)
round(80*prob, 2)                        # esperados: hay uno menor que 5 en los extremos
tabla2 <- c(sum(tabla[1:2]), tabla[[3]], tabla[[4]], sum(tabla[5:6]))
prob2  <- c(sum(prob[1:2]), prob[3], prob[4], sum(prob[5:6]))
rbind(clase = c(1,2,3,4), observado = tabla2, esperado = round(80*prob2, 2))
res <- chisq.test(tabla2, p = prob2)
res$statistic
pchisq(res$statistic, df = 4 - 1 - 1, lower.tail = FALSE)   # gl = k - 1 - parámetros estimados
#@ fin

## normalidad
#@ p7
shapiro.test(monto)
nortest::sf.test(monto)
dagoTest(monto)
moments::jarque.test(monto)
pearson.test(monto)
c(asimetria = moments::skewness(monto), curtosis = moments::kurtosis(monto))
#@ fin

## ---------------- simetría
#@ p8
c(media = mean(monto), mediana = median(monto))
symmetry.test(monto, option = "CM", boot = FALSE)
symmetry.test(monto, option = "MGG", boot = FALSE)
#@ fin

#@ p8_triadas
# Cada trío de datos vota: +1 si el del medio está más cerca del menor (cola a la derecha), -1 si más cerca del mayor
triadas <- function(x){
  n <- length(x); i <- slice.index(array(0, c(n, n, n)), 1); j <- aperm(i, c(2, 1, 3)); k <- aperm(i, c(3, 2, 1))
  a <- x[i]; b <- x[j]; d <- x[k]
  voto <- array(sign(a + b - 2*d) + sign(a + d - 2*b) + sign(b + d - 2*a), c(n, n, n))
  voto[i == j | i == k | j == k] <- 0                       # solo tríos de datos distintos
  T <- sum(voto)/6; Bi <- apply(voto, 1, sum)/2; Bij <- apply(voto, c(1, 2), sum)
  N <- n*(n - 1)*(n - 2)
  v <- (n-3)*(n-4)/((n-1)*(n-2))*sum(Bi^2) + (n-3)/(n-4)*sum(Bij^2)/2 + N/6 - (1 - (n-3)*(n-4)*(n-5)/N)*T^2
  z <- T/sqrt(v)
  c(trios = choose(n, 3), derecha = sum(voto > 0)/6, izquierda = sum(voto < 0)/6, T = T, Z = z, p = 2*pnorm(-abs(z)))
}
triadas(c(1, 2, 3, 4, 20))[1:4]                            # ejemplo chico: 5 datos, 10 tríos
round(triadas(monto), 4)
#@ fin

## ---------------- posición
#@ e_signos
d <- c(3, -1, 4, 2, -2, 5, 1, 6, -0.5, 7)   # diferencias con la mediana propuesta
c(positivos = sum(d > 0), negativos = sum(d < 0))
binom.test(sum(d < 0), 10, 0.5, alternative = "less")$p.value
r <- rank(abs(d))
rbind(d = d, rango = r, rango_con_signo = sign(d)*r)
c(Vmas = sum(r[d > 0]), Vmenos = sum(r[d < 0]))
wilcox.test(d, alternative = "greater")$p.value
#@ fin

#@ p9
table(sign(monto - 29))                    # -1: bajo 29, 0: empates con 29, 1: sobre 29
SIGN.test(monto, md = 29, alternative = "less")
pbinom(20, 48, 0.5)                        # el mismo p-valor: binomial
pnorm((20 - 0.5*48)/(sqrt(48)/2))          # aproximación normal sin corrección
SIGN.test(monto, md = 29, conf.level = 0.97)$conf.int
#@ fin

#@ p10
wilcox.exact(monto, mu = 29, alternative = "less")
wilcox.test(monto, mu = 29, alternative = "less", exact = FALSE)
wilcox.exact(monto, mu = 29, conf.int = TRUE, conf.level = 0.97)$conf.int
#@ fin

#@ p10_pot
potencia <- function(n, mu0, mu, des, r, alfa){
  s <- w <- numeric(r)
  for (i in 1:r){
    datos <- rnorm(n, mu, des)
    s[i] <- SIGN.test(datos, md = mu0)$p.value
    w[i] <- wilcox.exact(datos, mu = mu0)$p.value
  }
  c(signos = mean(s < alfa)*100, wilcoxon = mean(w < alfa)*100)
}
set.seed(1)
potencia(n = 45, mu0 = 10, mu = 10.5, des = 1, r = 200, alfa = 0.05)   # % de rechazos
potencia(n = 500, mu0 = 10, mu = 10.5, des = 1, r = 200, alfa = 0.05)
#@ fin

## ---------------- atípicos
#@ e_grubbs
x <- c(10, 11, 9, 10, 12, 25)
c(media = mean(x), sd = sd(x))
(max(x) - mean(x)) / sd(x)                  # G: a cuántas desviaciones está el más lejano
(25 - 12) / (25 - 9)                        # Q de Dixon: brecha / rango
#@ fin

#@ p11
grubbs.test(monto, two.sided = TRUE)
dixon.test(monto[1:25], two.sided = TRUE, type = 22)   # Dixon solo admite n <= 30
rosnerTest(monto, k = 4, alpha = 0.05)
#@ fin

## ---------------- PC2 (alfa = 0.06)
#@ pc20
PC2 <- read_xlsx("../../practicas-calificadas/PC2/PC2.xlsx")
dim(PC2)
#@ fin

#@ pc2_1
tseries::runs.test(factor(PC2$Genero))     # 21 rachas
#@ fin

#@ pc2_2
oferta <- 3100 * (1 + 0.12/12) + 100; oferta        # 12 % anual = 1 % mensual, más 100
symmetry.test(PC2$Sueldo, boot = FALSE)$p.value     # supuesto para Wilcoxon
wilcox.exact(PC2$Sueldo, mu = oferta, alternative = "less")
wilcox.exact(PC2$Sueldo, mu = oferta, conf.int = TRUE, conf.level = 0.94)$conf.int
#@ fin

#@ pc2_3
lam <- mean(PC2$Capacitaciones); lam
obs <- tabulate(PC2$Capacitaciones + 1, nbins = 10)               # valores 0 a 9
pr <- c(dpois(0:8, lam), 1 - ppois(8, lam))                       # la última es "9 o más"
grupos <- c(1,1,1,2,3,4,5,6,6,6)                                  # junta clases con pocos esperados
o <- tapply(obs, grupos, sum); p <- tapply(pr, grupos, sum)
rbind(observado = o, esperado = round(50 * p, 2))                 # clases: 0-2, 3, 4, 5, 6, 7+
est <- chisq.test(o, p = p)$statistic; est
pchisq(est, df = 6 - 1 - 1, lower.tail = FALSE)                   # -1 más por estimar lambda
#@ fin

#@ pc2_4
tasa <- 1/mean(PC2$Puntaje); tasa
goftest::cvm.test(PC2$Puntaje, "pexp", tasa)               # p-valor asume tasa conocida
W <- function(z){ z <- sort(z); n <- length(z); u <- pexp(z, 1/mean(z))
  1/(12*n) + sum((u - (2*(1:n) - 1)/(2*n))^2) }
set.seed(1)
sim <- replicate(10000, W(rexp(50, tasa)))                  # p-valor correcto: simulación
mean(sim >= W(PC2$Puntaje))
#@ fin

#@ pc2_5
moments::jarque.test(PC2$Edad)
#@ fin

## ---------------- figuras
#@fig t_cadena
svg("figs/t_cadena.svg", width = 7.2, height = 2.4, bg = "transparent")
par(mfrow = c(1, 3), mar = c(2.5, 2.5, 2, .5), cex = .75)
set.seed(3)
a <- rnorm(30); b <- sort(rnorm(30)) + rnorm(30, 0, .25); c_ <- rep(c(1,-1), 15) + rnorm(30, 0, .2)
for (z in list(list(a, "aleatoria: rachas normales"), list(b, "tendencia: pocas rachas"), list(c_, "alterna: demasiadas rachas"))) {
  y <- z[[1]]; plot(y, type = "b", pch = 19, col = ifelse(y > median(y), "#c2410c", "#0f766e"), main = z[[2]], xlab = "", ylab = "", bty = "l")
  abline(h = median(y), lty = 2)
}
dev.off()
#@ fin

#@fig p1_fig
svg("figs/p1_fig.svg", width = 7.2, height = 2.8, bg = "transparent")
par(mar = c(4, 4, 1, 1), cex = .85)
m <- median(conc)
plot(conc, type = "b", pch = 19, col = ifelse(conc > m, "#c2410c", "#0f766e"), xlab = "orden de la observación", ylab = "concurrencia", bty = "l")
abline(h = m, lty = 2); text(48, m + 1.2, paste("mediana =", m), cex = .85)
dev.off()
#@ fin

#@fig t_ks
svg("figs/t_ks.svg", width = 7.2, height = 3.2, bg = "transparent")
par(mar = c(4, 4, 1, 1), cex = .9)
x <- c(2, 4, 5, 7, 9)
plot(ecdf(x), xlim = c(0, 10), main = "", xlab = "x", ylab = "proporción acumulada", col = "#0f766e", lwd = 2, pch = 19, verticals = TRUE)
abline(0, .1, col = "#c2410c", lwd = 2)
i <- which.max(pmax(abs((1:5)/5 - x/10), abs((0:4)/5 - x/10)))
ya <- if (abs(i/5 - x[i]/10) >= abs((i-1)/5 - x[i]/10)) i/5 else (i-1)/5
arrows(x[i], x[i]/10, x[i], ya, code = 3, length = .06, lwd = 2)
text(x[i] + .1, (ya + x[i]/10)/2, sprintf("D = %.1f", abs(ya - x[i]/10)), pos = 4)
legend("topleft", bty = "n", lwd = 2, col = c("#0f766e", "#c2410c"), legend = c("datos: F_n (escalera)", "modelo: F_0"))
dev.off()
#@ fin

#@fig t_peso
svg("figs/t_peso.svg", width = 7.2, height = 2.5, bg = "transparent")
par(mar = c(4, 4, 1, 1), cex = .85)
u <- seq(.01, .99, .005)
plot(u, 1/(u*(1-u)), type = "l", lwd = 2, col = "#c2410c", xlab = "F0(x): posición en la distribución (0 = cola izquierda, 1 = cola derecha)", ylab = "peso", bty = "l", ylim = c(0, 60))
abline(h = 1, lwd = 2, col = "#0f766e")
legend("top", bty = "n", lwd = 2, col = c("#c2410c", "#0f766e"), legend = c("Anderson-Darling: pesa las colas", "Cramér-von Mises: pesa todo igual"))
dev.off()
#@ fin

#@fig p4_fig
svg("figs/p4_fig.svg", width = 7.2, height = 3, bg = "transparent")
par(mfrow = c(1, 2), mar = c(4, 4, 2, 1), cex = .85)
hist(monto, freq = FALSE, col = "#c7d2e0", border = "white", main = "Monto y normal ajustada", xlab = "monto", ylab = "densidad")
curve(dnorm(x, mean(monto), sd(monto)), add = TRUE, col = "#c2410c", lwd = 2)
qqnorm(monto, pch = 19, col = "#0f766e", main = "Gráfico Q-Q", xlab = "cuantil normal", ylab = "cuantil de los datos", bty = "l"); qqline(monto, lwd = 2, col = "#c2410c")
dev.off()
#@ fin

#@fig t_forma
svg("figs/t_forma.svg", width = 7.2, height = 2.5, bg = "transparent")
par(mfrow = c(1, 3), mar = c(1.5, 1, 2, 1), cex = .8)
x <- seq(0, 1, .002)
for (z in list(list(dbeta(x, 2, 6), 2/8, qbeta(.5, 2, 6), "cola derecha: media > mediana"),
               list(dbeta(x, 4, 4), .5, .5, "simétrica: media = mediana"),
               list(dbeta(x, 6, 2), 6/8, qbeta(.5, 6, 2), "cola izquierda: media < mediana"))) {
  plot(x, z[[1]], type = "l", lwd = 2, main = z[[4]], xlab = "", ylab = "", axes = FALSE)
  abline(v = z[[2]], col = "#c2410c", lwd = 2); abline(v = z[[3]], col = "#0f766e", lwd = 2, lty = 2)
}
legend("topleft", bty = "n", lty = c(1, 2), col = c("#c2410c", "#0f766e"), legend = c("media", "mediana"))
dev.off()
#@ fin

#@fig t_signos
svg("figs/t_signos.svg", width = 7.2, height = 2.8, bg = "transparent")
par(mfrow = c(1, 2), mar = c(3, 3, 2, 1), cex = .85)
d <- c(3, -1, 4, 2, -2, 5, 1, 6, -0.5, 7); o <- order(abs(d))
barplot(sign(d[o]), col = ifelse(d[o] > 0, "#0f766e", "#c2410c"), border = NA, main = "Signos: solo el lado", ylim = c(-1.2, 1.2))
barplot(sign(d[o]) * seq_along(o), col = ifelse(d[o] > 0, "#0f766e", "#c2410c"), border = NA, main = "Wilcoxon: lado y cuán lejos (rango)")
abline(h = 0)
dev.off()
#@ fin

#@fig p10_fig
svg("figs/p10_fig.svg", width = 7.2, height = 1.9, bg = "transparent")
par(mar = c(4, 1, 1, 1), cex = .85)
y <- ave(monto, monto, FUN = seq_along)     # apila los valores repetidos
plot(monto, y, pch = 19, col = ifelse(monto < 29, "#c2410c", ifelse(monto > 29, "#0f766e", "#6b7280")),
     ylim = c(.5, max(y) + .5), yaxt = "n", ylab = "", xlab = "monto (línea: 29)", bty = "n")
abline(v = 29, lty = 2)
dev.off()
#@ fin

#@fig p11_fig
svg("figs/p11_fig.svg", width = 7.2, height = 2, bg = "transparent")
par(mar = c(4, 1, 1, 1), cex = .85)
boxplot(monto, horizontal = TRUE, col = "#c7d2e0", xlab = "monto")
points(range(monto), c(1, 1), pch = 19, col = "#c2410c")
dev.off()
#@ fin
