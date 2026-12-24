## Material extra · lo que agregan Corzo (2005) y Rincón a las cuatro clases
## Datos: los mismos Caso 1 a Caso 4 de clases/

#@ prep
library(readxl)
library(exactRankTests)   # Wilcoxon exacta con empates
library(PMCMRplus)        # Dunn y Nemenyi

permutaciones <- function(v){            # todas las ordenaciones de v, una por fila
  if (length(v) == 1) return(matrix(v))
  do.call(rbind, lapply(seq_along(v), function(i) cbind(v[i], permutaciones(v[-i]))))
}
#@ fin

#@ prep1
Caso1 <- as.data.frame(read_xlsx("01_datos-categoricos/Caso 1.xlsx"))
tum <- subset(Caso1, Ciudad == "Tumbes")
tru <- subset(Caso1, Ciudad == "Trujillo")
#@ fin

#@ prep2
Caso2 <- as.data.frame(read_xlsx("02_bondad-de-ajuste-y-aleatoriedad/Caso 2.xlsx"))
#@ fin

#@ prep3
Caso3 <- as.data.frame(read_xlsx("03_pareadas-y-dos-independientes/Caso 3.xlsx"))

# funciones explicadas en el material extra de la clase 2
P_rachas <- function(r, m, n){               # m signos de un tipo y n del otro
  k <- r %/% 2
  if (r %% 2 == 0) 2*choose(m-1, k-1)*choose(n-1, k-1) / choose(m+n, m)
  else (choose(m-1, k)*choose(n-1, k-1) + choose(m-1, k-1)*choose(n-1, k)) / choose(m+n, m)
}
walsh <- function(x){ m <- outer(x, x, "+")/2; sort(m[lower.tri(m, diag = TRUE)]) }
#@ fin

#@ prep4
Caso4 <- as.data.frame(read_xlsx("04_varias-muestras-independientes/Caso 4.xlsx"))
Caso4$Centro <- factor(Caso4$Centro)

# datos de los problemas E6 y E8
horas <- c(0.5, 0.7, 1.0, 1.2, 1.7, 2.3, 2.4, 3.1,     1.1, 1.6, 3.7, 4.3, 4.7, 5.6, 6.6, 8.8,
           0.4, 1.9, 2.4, 2.8, 3.9, 5.4, 11.4, 20.4,   0.9, 2.1, 3.0, 4.7, 6.4, 6.6, 8.5, 10)
grupo <- rep(c("materno", "antes", "despues", "salina"), each = 8)
olvido <- matrix(c(3,3,4, 5,1,3, 3,0,3, 2,4,5, 1,0,1, 1,4,3, 2,2,3, 3,1,5, 1,4,1, 1,5,4, 3,3,4, 2,1,3, 0,3,2, 1,1,2, 1,3,0),
                 ncol = 3, byrow = TRUE, dimnames = list(NULL, c("positivo", "neutro", "negativo")))

# comparaciones por pares de Dunn
dunn <- function(y, g, alfa){
  g <- factor(g); r <- rank(y); N <- length(y); n <- table(g); Rm <- tapply(r, g, mean)
  t <- table(y); V <- N*(N + 1)/12 - sum(t^3 - t)/(12*(N - 1))        # con corrección por empates
  q <- combn(levels(g), 2); m <- ncol(q)
  dif <- abs(Rm[q[1, ]] - Rm[q[2, ]]); ee <- sqrt(V*(1/n[q[1, ]] + 1/n[q[2, ]]))
  p <- 2*pnorm(-dif/ee)
  data.frame(par = paste(q[1, ], q[2, ], sep = "-"), dif = round(as.vector(dif), 2), critico = round(as.vector(qnorm(1 - alfa/(2*m))*ee), 2),
             p = signif(as.vector(p), 3), Bonferroni = signif(p.adjust(as.vector(p), "bonferroni"), 3), Holm = signif(p.adjust(as.vector(p), "holm"), 3))
}
#@ fin

## ---------------- clase 1
#@ e_spear3
P <- permutaciones(1:3)
rs <- apply(P, 1, function(s) cor(1:3, s))
cbind(P, sum_d2 = apply(P, 1, function(s) sum((1:3 - s)^2)), rs = rs)
table(rs) / nrow(P)
#@ fin

#@ e_spear5
y  <- c(2, 1, 4, 3, 5)                       # los cinco jóvenes de la clase 1
rs <- apply(permutaciones(1:5), 1, function(s) cor(1:5, s))
c(ordenaciones = length(rs), observado = cor(1:5, y), tan_extremas = sum(abs(rs) >= 0.8 - 1e-9))
mean(abs(rs) >= 0.8 - 1e-9)                  # p-valor exacto, bilateral
cor.test(1:5, y, method = "spearman")$p.value
#@ fin

#@ p_spear
obs <- cor(tum$Facebook, tum$Tlectura, method = "spearman"); obs
set.seed(1)
sim <- replicate(20000, cor(tum$Facebook, sample(tum$Tlectura), method = "spearman"))
mean(abs(sim) >= abs(obs) - 1e-9)            # p-valor por permutación, con los empates incluidos
#@ fin

## ---------------- clase 2
#@ e_rach
P_rachas <- function(r, m, n){               # m signos de un tipo y n del otro
  k <- r %/% 2
  if (r %% 2 == 0) 2*choose(m-1, k-1)*choose(n-1, k-1) / choose(m+n, m)
  else (choose(m-1, k)*choose(n-1, k-1) + choose(m-1, k-1)*choose(n-1, k)) / choose(m+n, m)
}
p <- sapply(2:9, P_rachas, m = 4, n = 6); names(p) <- 2:9; round(p, 4)
c(suma = sum(p), esperado = sum(2:9 * p), P_4_o_menos = sum(p[1:3]))
#@ fin

#@ p_rach
r <- 2:39                                    # con 19 y 31 puede haber de 2 a 39 rachas
p <- sapply(r, P_rachas, m = 19, n = 31)
c(suma = sum(p), P_28_o_mas = sum(p[r >= 28]))
c(exacto = min(1, 2*min(sum(p[r <= 28]), sum(p[r >= 28]))))
z <- (28 - 24.56)/sqrt(sum((r - 24.56)^2 * p))
c(normal = 2*pnorm(-z), normal_corregida = 2*pnorm(-(28 - 0.5 - 24.56)/sqrt(sum((r - 24.56)^2 * p))))
#@ fin

#@ e_t4
S <- expand.grid(r1 = 0:1, r2 = 0:1, r3 = 0:1, r4 = 0:1)   # 1: ese rango es positivo
V <- as.vector(as.matrix(S) %*% 1:4)                       # suma de rangos positivos
table(V)
rbind(contado = table(V)/16, R = dsignrank(0:10, 4))
c(P_V_10 = mean(V == 10))
#@ fin

#@ pot
pot_signos <- function(n, p, alfa = 0.05){       # p = P(dato > mediana propuesta)
  k <- qbinom(alfa/2, n, 0.5) - 1                # mayor k con P(S <= k) <= alfa/2
  c(k = k, alfa_real = 2*pbinom(k, n, 0.5),
    potencia = pbinom(k, n, p) + 1 - pbinom(n - k - 1, n, p))
}
p <- pnorm(0.5); p                               # mediana real 10.5, propuesta 10, desviación 1
pot_signos(45, p)
n <- 10:200
pots <- sapply(n, function(m) pot_signos(m, p)["potencia"])
c(n_para_80 = n[max(which(pots < 0.80)) + 1])    # desde aquí ya no baja de 80 %
#@ fin

#@fig x_pot
svg("figs/x_pot.svg", width = 7.6, height = 3.4); par(mar = c(4, 4, 1, 1), las = 1, family = "sans")
d <- seq(-1, 1, 0.01)
f <- function(n) sapply(d, function(z) pot_signos(n, pnorm(z))["potencia"])
plot(d, f(100), type = "l", lwd = 2.5, col = "#0f766e", ylim = c(0, 1), xlab = "mediana real − mediana propuesta (en desviaciones)", ylab = "potencia", bty = "l")
lines(d, f(45), lwd = 2.5, col = "#e07a5f"); lines(d, f(20), lwd = 2.5, col = "#64748b")
abline(h = 0.05, lty = 3, col = "#94a3b8"); points(0.5, pot_signos(45, pnorm(.5))["potencia"], pch = 19, col = "#e07a5f", cex = 1.3)
legend("bottomright", c("n = 100", "n = 45", "n = 20"), lwd = 2.5, col = c("#0f766e", "#e07a5f", "#64748b"), bty = "n")
dev.off()
#@ fin

#@ e_walsh
x <- c(-1, 2, 3, 5, 8)
walsh <- function(x){ m <- outer(x, x, "+")/2; sort(m[lower.tri(m, diag = TRUE)]) }
w <- walsh(x); w
c(promedios = length(w), positivos = sum(w > 0), V = sum(rank(abs(x))[x > 0]))
c(HL = median(w), mediana = median(x), media = mean(x))
wilcox.test(x, conf.int = TRUE, conf.level = 0.90)[c("estimate", "conf.int")]
#@ fin

#@fig x_walsh
svg("figs/x_walsh.svg", width = 7.6, height = 3.4); par(mar = c(4, 4, 1, 1), las = 1, family = "sans")
th <- seq(-2, 9, 0.01); V <- sapply(th, function(t) sum(w > t))
plot(th, V, type = "s", lwd = 2.5, col = "#0f766e", xlab = expression("mediana propuesta " * theta), ylab = "promedios de Walsh sobre θ", bty = "l")
abline(h = 7.5, lty = 2, col = "#e07a5f"); segments(median(w), 0, median(w), 7.5, col = "#e07a5f", lwd = 2)
text(median(w) + 0.15, 0.7, paste("HL =", median(w)), adj = 0, col = "#b4532f"); text(8.9, 8.2, "centro: 7.5", adj = 1, col = "#b4532f")
rug(w, col = "#64748b", lwd = 1.5); dev.off()
#@ fin

#@ p_walsh
w <- walsh(Caso2$Monto)
c(promedios = length(w), HL = median(w), mediana = median(Caso2$Monto), media = mean(Caso2$Monto))
r <- wilcox.exact(Caso2$Monto, mu = 29, conf.int = TRUE, conf.level = 0.97)
r$estimate; r$conf.int
sucio <- c(Caso2$Monto, 400)                      # un cliente con el monto mal digitado
rbind(limpio = c(HL = median(w), media = mean(Caso2$Monto)), con_error = c(median(walsh(sucio)), mean(sucio)))
#@ fin

## ---------------- clase 3
#@ e_u
pos <- combn(5, 2)                                # dónde caen los 2 datos de Y entre los 5 puestos
suma <- colSums(pos); U <- suma - 2*3/2           # U = pares en que gana Y
rbind(pos, suma = suma, U = U)
rbind(contado = table(U)/ncol(pos), R = dwilcox(0:6, 2, 3))
#@ fin

#@ e_hl2
A <- c(3, 5, 8); B <- c(6, 9, 10, 12)             # el ejemplo de Mann-Whitney de la clase 3
D <- outer(B, A, "-"); dimnames(D) <- list(paste0("B=", B), paste0("A=", A)); D
c(pares = length(D), gana_B = sum(D > 0), U_R = unname(wilcox.test(B, A)$statistic))
c(HL = median(D), dif_medianas = median(B) - median(A))
#@ fin

#@ p_hl2
fem <- subset(Caso3, Género == "Femenino")$Ingresos; mas <- subset(Caso3, Género == "Masculino")$Ingresos
D <- outer(fem, mas, "-")
c(pares = length(D), HL = median(D), dif_medianas = median(fem) - median(mas))
c(gana_mujer = mean(D > 0) + mean(D == 0)/2)      # U / (n1 n2)
r <- wilcox.exact(fem, mas, conf.int = TRUE, conf.level = 0.96); r$estimate; r$conf.int
#@ fin

## ---------------- clase 4
#@ e_falsas
m <- c(3, 6, 10); names(m) <- paste(c(3, 4, 5), "grupos")
round(1 - 0.95^m, 3)                              # si las comparaciones fueran independientes
#@ fin


#@ p_dunn
kruskal.test(Peso1 ~ Centro, data = Caso4)$p.value
dunn(Caso4$Peso1, Caso4$Centro, alfa = 0.03)
kwAllPairsDunnTest(Caso4$Peso1, Caso4$Centro, p.adjust.method = "bonferroni")$p.value
#@ fin

#@ p_ratas
kruskal.test(horas, factor(grupo))
dunn(horas, grupo, alfa = 0.05)
#@ fin

#@ p_fri
A <- as.matrix(subset(Caso4, Centro == "A")[, c("Peso1", "Peso2", "Peso3")]); n <- nrow(A); k <- 3
Rj <- colSums(t(apply(A, 1, rank))); Rj
friedman.test(A)$p.value
alfa <- 0.03; m <- k*(k - 1)/2
c(critico = qnorm(1 - alfa/(2*m)) * sqrt(n*k*(k + 1)/6))
c(d12 = abs(Rj[[1]] - Rj[[2]]), d13 = abs(Rj[[1]] - Rj[[3]]), d23 = abs(Rj[[2]] - Rj[[3]]))
frdAllPairsNemenyiTest(A)$p.value
#@ fin

#@ p_mem
colSums(t(apply(olvido, 1, rank)))
friedman.test(olvido)
qchisq(0.95, 2)
#@ fin

## >>> complemento 1
#@ l1_multi
o <- c(5, 1, 0); n <- sum(o); p <- rep(1/3, 3)
R <- as.matrix(expand.grid(0:n, 0:n, 0:n)); R <- R[rowSums(R) == n, ]      # todos los resultados posibles
pr <- apply(R, 1, dmultinom, prob = p)
x2 <- function(v) sum((v - n*p)^2/(n*p))
c(resultados = nrow(R), suma = sum(pr), X2 = x2(o))
c(exacto = sum(pr[apply(R, 1, x2) >= x2(o) - 1e-9]), aproximado = 1 - pchisq(x2(o), 2))
#@ fin

#@ l1_empates
x <- tum$Facebook; y <- tum$Tlectura; n <- length(x)
d2 <- sum((rank(x) - rank(y))^2)
b <- function(v){ t <- table(v); sum(t^3 - t)/12 }                         # corrección por empates
M <- n*(n^2 - 1)
c(pearson_en_rangos = cor(rank(x), rank(y)), corta = 1 - 6*d2/M,
  corregida = (M - 6*d2 - 6*(b(x) + b(y)))/sqrt((M - 12*b(x))*(M - 12*b(y))))
b2 <- function(v){ t <- table(v); sum((t - 1)^2*t)/12 }                    # como está impresa en Corzo
c(impresa = (M - 6*d2 - 6*(b2(x) - b2(y)))/sqrt((M - 12*b2(x))*(M - 12*b2(y))))
#@ fin

#@ l1_mcnemar
antes   <- c(1,1,1,1,0,0,1,0,1,0,1,0,0,1,1,0,1,0,0,1)     # 1 = dolor alto
despues <- c(1,0,1,0,0,0,1,0,0,1,1,0,0,0,0,1,1,1,0,0)
table(antes, despues)
c(baja_el_dolor = pbinom(3, 9, 0.5), bilateral = binom.test(3, 9)$p.value)
mcnemar.test(antes, despues)$p.value                      # chi-cuadrado con corrección
#@ fin

#@ l1_indep
alcohol <- matrix(c(7,1,33,1, 10,12,55,2, 2,1,9,0, 1,1,6,0), 4, byrow = TRUE,
  dimnames = list(c("primaria", "secundaria", "tecnica", "universitaria"), c("riesgo", "exceso", "ninguno", "dependencia")))
r <- suppressWarnings(chisq.test(alcohol))
c(X2 = unname(r$statistic), gl = unname(r$parameter), p = r$p.value, esperados_bajo_5 = sum(r$expected < 5))
fisher.test(alcohol)$p.value
c(V = sqrt(unname(r$statistic)/(sum(alcohol)*3)))
junta <- cbind(algun_problema = rowSums(alcohol[, -3]), ninguno = alcohol[, 3])
junta <- rbind(junta[1:2, ], superior = junta[3, ] + junta[4, ]); junta
chisq.test(junta)
min(chisq.test(junta)$expected)
#@ fin

#@ l1_homog
audit <- matrix(c(13,13,9, 9,10,10, 76,75,80, 2,2,1), 4, byrow = TRUE,
  dimnames = list(c("riesgo", "exceso", "ninguno", "dependencia"), c("afro", "blancos", "indigenas")))
r <- suppressWarnings(chisq.test(audit))
c(X2 = unname(r$statistic), p = r$p.value, esperados_bajo_5 = sum(r$expected < 5), celdas = length(audit))
junta <- rbind(riesgo_o_dep = audit[1, ] + audit[4, ], audit[2:3, ])
c(X2 = unname(chisq.test(junta)$statistic), p = chisq.test(junta)$p.value)
fisher.test(audit)$p.value
#@ fin

#@ l1_kendall
e1 <- c(83,78,79,81,68,79,89,90,83,91,86,89,77)
e2 <- c(85,76,89,78,90,77,69,77,85,89,82,78,77)
s <- sign(outer(e1, e1, "-")) * sign(outer(e2, e2, "-")); s <- s[lower.tri(s)]
c(pares = length(s), concordantes = sum(s > 0), discordantes = sum(s < 0), empatados = sum(s == 0))
emp <- function(v) sum(choose(table(v), 2))
c(tau_b = sum(s)/sqrt((78 - emp(e1))*(78 - emp(e2))), R = cor(e1, e2, method = "kendall"))
cor.test(e1, e2, method = "kendall", exact = FALSE, continuity = TRUE)$p.value
#@ fin

#@ l1_spear
IME <- c(0.893,0.904,0.884,0.912,0.897,0.904,0.937,0.918,0.906,0.945,0.916,0.916,0.870,0.911,0.914,0.887,0.907,0.890,0.877,0.854,0.859,0.866,0.882)
NBI <- c(18.2,17.5,7.7,32.7,26.7,16.0,26.9,24.9,34.0,71.3,43.0,20.1,22.2,32.9,36.9,22.8,27.4,17.0,17.8,12.7,37.6,22.5,12.7)
cor.test(IME, NBI, method = "spearman", exact = FALSE)
ext <- which.max(NBI)                                    # la ciudad con NBI = 71.3
round(rbind(todas = c(Spearman = cor(IME, NBI, method = "s"), Pearson = cor(IME, NBI)),
            sin_extrema = c(cor(IME[-ext], NBI[-ext], method = "s"), cor(IME[-ext], NBI[-ext]))), 3)
cor.test(IME[-ext], NBI[-ext], method = "spearman", exact = FALSE)$p.value
#@ fin
## <<< complemento 1

## >>> complemento 2
#@ l2_updown
set.seed(1)
una <- function(n = 51){                     # serie totalmente al azar, dicotomizada con "bajó / no bajó"
  s <- as.integer(diff(runif(n)) < 0); n1 <- sum(s); n2 <- length(s) - n1
  R <- 1 + sum(diff(s) != 0)
  E <- 1 + 2*n1*n2/(n1 + n2); V <- 2*n1*n2*(2*n1*n2 - n1 - n2)/((n1 + n2)^2*(n1 + n2 - 1))
  c(R = R, mal = abs(R - E)/sqrt(V) > 1.96, bien = abs(R - (2*n - 1)/3)/sqrt((16*n - 29)/90) > 1.96)
}
rowMeans(replicate(10000, una()))            # rachas medias y proporción de rechazos con alfa = 0.05
#@ fin

#@ l2_tend
P <- permutaciones(1:4)
D <- apply(P, 1, function(r) sum((r - 1:4)^2))
rbind(casos = table(D), acumulado = round(cumsum(table(D))/24, 3))
x <- Caso2$Concurrencia; n <- length(x)
D <- sum((rank(x) - 1:n)^2)
c(D = D, esperado = (n^3 - n)/6, rs = cor(rank(x), 1:n))
cor.test(1:n, x, method = "spearman", exact = FALSE)$p.value
#@ fin

#@ l2_empates
d <- c(-2.1, -1.2, -0.5, 1.2, 2.2); r <- rank(abs(d)); r
V <- as.vector(as.matrix(expand.grid(rep(list(0:1), 5))) %*% r)        # cada rango es + o -: 2^5 casos
c(V = sum(r[d > 0]), casos = length(V), P_7.5_o_mas = mean(V >= 7.5))
wilcox.exact(d, alternative = "greater")$p.value
mean(colSums(combn(r, 2)) >= 7.5)                                      # lo que calcula el libro: siempre 2 positivos
#@ fin

#@ l2_lillie
set.seed(1)
D <- replicate(4000, { z <- sort(as.vector(scale(rnorm(206)))); F0 <- pnorm(z); max((1:206)/206 - F0, F0 - (0:205)/206) })
c(KS_del_libro = 0.7798, Lilliefors_simulado = mean(D >= 0.045054), Shapiro_del_libro = 0.0002594)
#@ fin

#@ l2_gas
g <- c(11.5, 11.8, 12.0, 12.4, 12.5, 12.6, 12.8, 12.9, 13.0, 13.2); n <- length(g)
F0 <- pnorm(g, 12, 1)
data.frame(x = g, F0 = round(F0, 4), despues = round(abs(1:n/n - F0), 4), antes = round(abs(F0 - 0:(n - 1)/n), 4))
ks.test(g, "pnorm", 12, 1)
#@ fin

#@ l2_palomas
ang <- c(6,7,9,17,18,18,22,28,32,35,36,42,42,42,48,48,51,52,53,55,56,57,58,63,72,83,91,97)
c(n = length(ang), S = sum(ang > 90))
binom.test(sum(ang > 90), length(ang), alternative = "less")$p.value
median(ang)
for (k in 8:9) cat("k =", k, " IC [", sort(ang)[k + 1], ",", sort(ang)[28 - k], "]  confianza", round(1 - 2*pbinom(k, 28, 0.5), 3), "\n")
#@ fin

#@ l2_lab
efe <- c(0.41, 0.68, 0.52, 0.82, 0.45, 0.78, 0.96, 0.91, 0.75)
c(sobre_0.9 = sum(efe > 0.9), n = length(efe), mediana = median(efe))
binom.test(2, 9)$p.value
#@ fin

#@ l2_ves
VES <- c(80,78,78,77,76,76,88,89,89,90,95,65,60,60,56,56,50,45)
wilcox.exact(VES, mu = 80, conf.int = TRUE)
d <- VES[VES != 80] - 80; n <- length(d); t <- table(rank(abs(d)))
v <- n*(n + 1)*(2*n + 1)/24 - sum(t*(t^2 - 1))/48                      # varianza corregida por empates
c(sin_corregir = n*(n + 1)*(2*n + 1)/24, corregida = v, p = 2*pnorm(-abs(40.5 - n*(n + 1)/4)/sqrt(v)))
c(quitando_el_cero = binom.test(5, 17)$p.value, cero_en_contra_de_rechazar = binom.test(6, 18)$p.value)   # signos
#@ fin

#@ l2_talla
O <- c(25, 31, 42, 47, 12)                                             # hasta 70, 80, 90, 100 y más
p <- diff(c(0, pnorm(c(70, 80, 90, 100), 84.4293, 11.70881), 1)); E <- 157*p
round(rbind(observado = O, esperado = E, aporte = (O - E)^2/E), 2)
X2 <- sum((O - E)^2/E)
c(X2 = X2, p_con_2_gl = 1 - pchisq(X2, 2), p_con_4_gl = 1 - pchisq(X2, 4))
#@ fin

#@ l2_ejer
a <- 2; b <- 10; lambda <- 0.5
c(uniforme = qunif(0.5, a, b), formula = (a + b)/2, exponencial = qexp(0.5, lambda), formula = log(2)/lambda)
V <- 0:55; p <- dsignrank(V, 10); m <- sum(V*p)                        # n = 10
c(E = m, formula = 10*11/4, Var = sum((V - m)^2*p), formula = 10*11*21/24)
#@ fin
## <<< complemento 2

## >>> complemento 3
#@ l3_exacta
antes <- c(18, 19, 11, 3, 5, 3); despues <- c(10, 16, 7, 4, 7, 2)      # hipnosis (Rincón, cap. 2)
manana <- c(201, 182, 191, 188, 188, 174); noche <- c(203, 178, 186, 183, 181, 165)   # tallas (cap. 3)
d <- manana - noche; rbind(d = d, rango = rank(abs(d)))
c(exacta = wilcox.exact(manana, noche, paired = TRUE)$p.value,
  normal = suppressWarnings(wilcox.test(manana, noche, paired = TRUE, exact = FALSE, correct = FALSE)$p.value),
  normal_corregida = suppressWarnings(wilcox.test(manana, noche, paired = TRUE, exact = FALSE)$p.value),
  minimo_posible = 2/2^6)
#@ fin

#@ l3_empates
X <- c(2.1, 1.2, 0.5); Y <- c(1.2, 2.2)
r <- rank(c(X, Y)); W <- colSums(combn(r, 2))                          # suma de rangos de Y en los 10 repartos
table(W)/10
c(W_obs = sum(r[4:5]), P_W_7.5_o_mas = mean(W >= 7.5))
m <- 3; n <- 2; N <- 5; t <- table(r)
c(sin_corregir = m*n*(N + 1)/12, corregida = m*n*(N + 1)/12 - m*n*sum(t^3 - t)/(12*N*(N - 1)), real = mean((W - mean(W))^2))
#@ fin

#@ l3_mood
A <- c(2, 9, 12); B <- c(5, 6, 7, 8)
m <- 3; n <- 4; N <- 7
a <- (rank(c(A, B)) - (N + 1)/2)^2; a                                  # distancia al rango central, al cuadrado
M <- sum(a[1:3]); todos <- colSums(combn(a, 3))
c(M = M, E = m*(N^2 - 1)/12, V = m*n*(N + 1)*(N^2 - 4)/180, exacta = mean(todos >= M))
c(E_contada = mean(todos), V_contada = mean((todos - mean(todos))^2))
mood.test(A, B, alternative = "greater")
#@ fin

#@ l3_ratones
enr <- c(689,663,653,740,699,690,685,718,742,651,687,679)              # corteza, ambiente enriquecido
emp <- c(657,646,642,650,698,621,647,689,652,661,612,678)              # hermano en ambiente pobre
d <- enr - emp; d
wilcox.exact(enr, emp, paired = TRUE, alternative = "greater")
w <- walsh(d); k <- 14
c(HL = median(w), desde = w[k + 1], hasta = w[length(w) - k], confianza = 1 - 2*psignrank(k, 12))
c(signos = binom.test(11, 12, alternative = "greater")$p.value, t = t.test(d, alternative = "greater")$p.value)
#@ fin

#@ l3_hipnosis
antes - despues
c(signos = binom.test(4, 6, alternative = "greater")$p.value, wilcoxon = wilcox.exact(antes, despues, paired = TRUE, alternative = "greater")$p.value)
#@ fin

#@ l3_notas
trad <- c(68, 69, 72, 78, 79, 80, 84); nuevo <- c(60, 64, 68, 70, 72, 73)
wilcox.exact(trad, nuevo, conf.int = TRUE)
c(gana_tradicional = mean(outer(trad, nuevo, ">")) + mean(outer(trad, nuevo, "=="))/2)
#@ fin

#@ l3_estudio
hom <- c(5.6, 4.8, 5.7, 7.0, 5.4, 3.4, 5.4, 8.0, 3.4, 4.7, 4.8, 5.0)
muj <- c(6.5, 7.8, 7.5, 8.1, 7.9, 8.1, 6.5, 8.0, 4.3, 5.6, 7.1)
g <- rep(c("H", "M"), c(12, 11)); h <- c(hom, muj)
cuenta <- function(primero) { s <- g[order(h, g != primero)]; 1 + sum(s[-1] != s[-23]) }
c(empates_H_primero = cuenta("H"), empates_M_primero = cuenta("M"))
c(rachas = sum(sapply(2:10, P_rachas, m = 12, n = 11)), KS = suppressWarnings(ks.test(hom, muj)$p.value), Mann_Whitney = wilcox.exact(hom, muj)$p.value)
c(medianas = c(H = median(hom), M = median(muj)), HL = unname(wilcox.exact(muj, hom, conf.int = TRUE)$estimate))
#@ fin

#@ l3_salk
sube <- matrix(c(71, 31, 37, 75), 2, dimnames = list(c("sube", "no sube"), c("latido", "sin_latido"))); sube
fisher.test(sube, alternative = "greater")$p.value
#@ fin

#@ l3_ejer
m <- 4; n <- 3; N <- m + n
W <- colSums(combn(N, n))
c(E = mean(W), formula = n*(N + 1)/2, Var = mean((W - mean(W))^2), formula = m*n*(N + 1)/12)
#@ fin
## <<< complemento 3

## >>> complemento 4
#@ l4_empH
H <- function(y, g){ r <- rank(y); N <- length(y); 12/(N*(N + 1))*sum(tapply(r, g, sum)^2/tapply(r, g, length)) - 3*(N + 1) }
fac <- function(y){ t <- table(y); N <- length(y); 1 - sum(t^3 - t)/(N^3 - N) }
c(H = H(horas, grupo), factor = fac(horas), corregida = H(horas, grupo)/fac(horas), R = unname(kruskal.test(horas, factor(grupo))$statistic))
n <- nrow(olvido); k <- ncol(olvido); Rj <- colSums(t(apply(olvido, 1, rank)))
Q <- 12/(n*k*(k + 1))*sum(Rj^2) - 3*n*(k + 1)
fF <- 1 - sum(apply(olvido, 1, function(v){ t <- table(v); sum(t^3 - t) }))/(n*k*(k^2 - 1))
c(Q = Q, factor = fF, corregida = Q/fF, R = unname(friedman.test(olvido)$statistic))
#@ fin

#@ l4_jt
A <- c(1, 3, 4); B <- c(2, 6); C <- c(5, 7, 8)
U <- function(x, y) sum(outer(y, x, ">"))                             # veces que gana el grupo de la derecha
J <- U(A, B) + U(A, C) + U(B, C); c(AB = U(A, B), AC = U(A, C), BC = U(B, C), J = J)
n <- c(3, 2, 3); N <- sum(n)
c(E = (N^2 - sum(n^2))/4, V = (N^2*(2*N + 3) - sum(n^2*(2*n + 3)))/72)
todos <- unlist(apply(combn(8, 3), 2, function(a){ r <- setdiff(1:8, a)      # los 560 repartos
  apply(combn(5, 2), 2, function(b) U(a, r[b]) + U(a, r[-b]) + U(r[b], r[-b])) }, simplify = FALSE))
c(casos = length(todos), E_contada = mean(todos), V_contada = mean((todos - mean(todos))^2), exacta = mean(todos >= J),
  normal = 1 - pnorm((J - 10.5)/sqrt(14.25)))
#@ fin

#@ l4_estres
estres <- list(medicos = c(82,72,88,75,95,80,75,86,84), economistas = c(60,50,66,75,80,66,70,75),
  ingenieros = c(45,56,68,64,70,65,48,49,50), arquitectos = c(45,35,45,26,30,45,46,39), abogados = c(22,10,25,35,26,29,16,48,22,19))
y <- unlist(estres); g <- factor(rep(names(estres), lengths(estres)), levels = names(estres))
M <- median(y); c(mediana = M, iguales_a_M = sum(y == M))
tab <- table(sobre = y > M, g); tab
min(suppressWarnings(chisq.test(tab))$expected)
c(chi2 = suppressWarnings(chisq.test(tab))$p.value, Fisher = fisher.test(tab)$p.value, Kruskal_Wallis = kruskal.test(y, g)$p.value)
dunn(y, g, alfa = 0.05)[, c("par", "dif", "Holm")]
#@ fin

#@ l4_ves
salud <- list(indigenas = c(78,79,89,79,81,83,95), gitanos = c(67,78,78,79,80), afro = c(95,99,89,87,90,92), otros = c(78,80,81,78,67,70,71,73))
y <- unlist(salud); g <- factor(rep(names(salud), lengths(salud)), levels = names(salud))
round(rbind(mediana = tapply(y, g, median), rango_medio = tapply(rank(y), g, mean)), 1)
kruskal.test(y, g)
dunn(y, g, alfa = 0.05)
#@ fin

#@ l4_notas
notas <- cbind(basica = c(98,95,76,95,83,99,82,75,88), fisiologia = c(95,71,80,81,77,70,80,72,81), anatomia = c(77,79,91,84,80,93,87,81,83))
rownames(notas) <- 1:9
colSums(t(apply(notas, 1, rank)))
friedman.test(notas)
frdAllPairsNemenyiTest(notas)$p.value
#@ fin

#@ l4_cochran
resp <- cbind(T1 = c(0,0,0,1,0,1,1,1,0,0,0,1), T2 = c(1,1,1,1,0,1,1,1,0,1,1,1), T3 = c(1,1,0,0,0,1,1,0,1,0,1,1))
Cj <- colSums(resp); Ri <- rowSums(resp); N <- sum(resp); k <- 3; Cj
Q <- (k - 1)*(k*sum(Cj^2) - N^2)/(k*N - sum(Ri^2)); c(Q = Q, p = 1 - pchisq(Q, k - 1))
util <- resp[Ri > 0 & Ri < k, ]; nrow(util)                             # solo informan quienes no responden igual en todo
raro <- ifelse(rowSums(util) == 1, 1, 0)                                # el valor que aparece una sola vez en la fila
pos <- as.matrix(expand.grid(rep(list(1:3), nrow(util))))               # 3^8 formas de reordenar las filas
C <- sapply(1:3, function(j) rowSums(sapply(seq_along(raro), function(i) ifelse(pos[, i] == j, raro[i], 1 - raro[i]))))
c(casos = nrow(C), p_exacto = mean(rowSums(C^2) >= sum(colSums(util)^2)))
#@ fin

#@ l4_ejer
R <- tapply(rank(horas), grupo, sum); n <- 8; N <- 32
c(forma_1 = 12/(N*(N + 1))*sum((R - n*(N + 1)/2)^2/n), forma_2 = 12/(N*(N + 1))*sum(R^2/n) - 3*(N + 1))
factorial(32)/factorial(8)^4                                           # repartos posibles de 32 ratas en 4 grupos de 8
#@ fin
## <<< complemento 4

## ---------------- temas del sílabo que no están en los scripts
#@ e_coef
x <- c(1, 1, 2, 2, 3)                       # deporte: 1 poco, 2 medio, 3 mucho
y <- c(1, 2, 2, 3, 3)                       # adicción: 1 baja, 2 media, 3 alta
s <- outer(x, x, "-") * outer(y, y, "-")
s <- s[upper.tri(s)]                        # un valor por par de personas
c(concordantes = sum(s > 0), discordantes = sum(s < 0), empatados = sum(s == 0))
#@ fin

#@ e_coef2
tabla <- table(x, y); n <- length(x); m <- min(dim(tabla)); C <- sum(s > 0); D <- sum(s < 0)
c(gamma = (C - D)/(C + D),
  tau_b = cor(x, y, method = "kendall"),
  tau_c = 2*m*(C - D)/(n^2*(m - 1)))
library(DescTools)
c(GoodmanKruskalGamma(tabla), KendallTauB(tabla), StuartTauC(tabla))
#@ fin

#@ p_coef
dep <- factor(tru$deporte, c("poco", "medio", "mucho"))      # el orden hay que decírselo a R
adi <- factor(tru$`Adición1`, c("baja", "media", "alta"))
tab <- table(dep, adi); tab
round(rbind(gamma = GoodmanKruskalGamma(tab, conf.level = 0.95),
            tau_b = KendallTauB(tab, conf.level = 0.95),
            tau_c = StuartTauC(tab, conf.level = 0.95)), 3)
cor.test(as.integer(dep), as.integer(adi), method = "kendall", exact = FALSE)$p.value
#@ fin

#@ p_tschu
tab2 <- table(tru$Género, tru$Película); dim(tab2)
X2 <- unname(chisq.test(tab2, correct = FALSE)$statistic); n <- sum(tab2); f <- nrow(tab2); k <- ncol(tab2)
c(V = sqrt(X2/(n*min(f - 1, k - 1))), T = sqrt(X2/(n*sqrt((f - 1)*(k - 1)))))
TschuprowT(tab2)
(min(f - 1, k - 1)/max(f - 1, k - 1))^(1/4)                  # lo máximo que puede valer T aquí
#@ fin

#@ p_parcial
parcial <- function(metodo){
  r <- cor(tum[c("Facebook", "Tlectura", "Tcaminata")], method = metodo)
  xy <- r[1, 2]; xz <- r[1, 3]; yz <- r[2, 3]
  c(xy = xy, xz = xz, yz = yz, parcial = (xy - xz*yz)/sqrt((1 - xz^2)*(1 - yz^2)))
}
rs <- parcial("spearman"); tau <- parcial("kendall")
round(rbind(spearman = rs, kendall = tau), 4)
N <- nrow(tum); g <- 1                                       # g: variables que se controlan
t <- rs["parcial"]*sqrt((N - 2 - g)/(1 - rs["parcial"]^2))
z <- tau["parcial"]/sqrt(2*(2*(N - g) + 5)/(9*(N - g)*(N - g - 1)))
c(t = unname(t), p_spearman = unname(2*pt(-abs(t), N - 2 - g)), z = unname(z), p_kendall = unname(2*pnorm(-abs(z))))
#@ fin

#@ p_parcial2
# lo mismo con residuos: a los rangos de X e Y se les quita lo que explica Z
R <- as.data.frame(lapply(tum[c("Facebook", "Tlectura", "Tcaminata")], rank))
cor(resid(lm(Facebook ~ Tcaminata, R)), resid(lm(Tlectura ~ Tcaminata, R)))
#@ fin

#@ e_pitman
dens <- list(normal = dnorm, uniforme = function(x) dunif(x, -1, 1), logistica = dlogis,
             t5 = function(x) dt(x, 5), laplace = function(x) exp(-abs(x))/2)
lim  <- c(normal = 40, uniforme = 1, logistica = 100, t5 = Inf, laplace = 50)
efic <- sapply(names(dens), function(k){
  f <- dens[[k]]; I <- function(h) 2*integrate(h, 0, lim[[k]], rel.tol = 1e-9)$value     # son simétricas
  s2 <- I(function(x) x^2*f(x))
  c(signos = 4*s2*f(0)^2, wilcoxon = 12*s2*I(function(x) f(x)^2)^2)
})
round(t(efic), 3)
#@ fin

#@ p_pitman
set.seed(2026)
rechaza <- function(n, prueba, azar) mean(replicate(4000, prueba(azar(n) + 0.3)$p.value < 0.05))
t_ <- function(x) t.test(x); w_ <- function(x) wilcox.test(x, exact = FALSE)
laplace <- function(n) rexp(n)*sample(c(-1, 1), n, TRUE)
round(rbind(normal  = c(t_100 = rechaza(100, t_, rnorm),   wilcoxon_100 = rechaza(100, w_, rnorm),   wilcoxon_105 = rechaza(105, w_, rnorm)),
            laplace = c(rechaza(100, t_, laplace), rechaza(100, w_, laplace), rechaza(105, w_, laplace))), 3)
#@ fin

#@ e_lepage
x <- c(1, 6); y <- c(3, 4, 5)                                # X en los extremos, Y al centro
r <- rank(c(x, y)); N <- 5
rbind(rango = r, puntaje_AB = pmin(r, N + 1 - r))
#@ fin

#@ p_lepage
lepage <- function(x, y){
  m <- length(x); n <- length(y); N <- m + n; r <- rank(c(x, y))
  estandar <- function(a) (sum(a[1:m]) - m*mean(a))/sqrt(m*n/(N*(N - 1))*sum((a - mean(a))^2))
  z <- c(W = estandar(r), AB = estandar(pmin(r, N + 1 - r)))
  c(z, L = sum(z^2), p = pchisq(sum(z^2), 2, lower.tail = FALSE))
}
mas <- subset(Caso3, Género == "Masculino")$Ingresos; fem <- subset(Caso3, Género == "Femenino")$Ingresos
c(hombres = length(mas), mujeres = length(fem))
round(lepage(mas, fem), 4)
#@ fin

#@ p_lepage2
set.seed(2026)
todo <- c(mas, fem); obs <- lepage(mas, fem)["L"]
azar <- replicate(10000, { i <- sample(length(todo), length(mas)); lepage(todo[i], todo[-i])["L"] })
(sum(azar >= obs - 1e-9) + 1)/10001                          # p-valor por permutación
#@ fin
