#@ prep
library(MASS)      # Pima.tr y Pima.te: diabetes, datos reales
library(rpart)     # árboles
library(PMCMRplus) # Nemenyi
#@ fin

#@ m_wil
# AUC de C4.5 y de C4.5 con m ajustado en 14 conjuntos de datos (Demšar, tabla 2)
c45  <- c(.763,.599,.954,.628,.882,.936,.661,.583,.775,1.000,.940,.619,.972,.957)
c45m <- c(.768,.591,.971,.661,.888,.931,.668,.583,.838,1.000,.962,.666,.981,.978)
d <- round(c45m - c45, 3)
r <- rank(abs(d))
c(Rmas   = sum(r[d > 0]) + sum(r[d == 0]) / 2,    # Demšar reparte los empates en cero
  Rmenos = sum(r[d < 0]) + sum(r[d == 0]) / 2)
wilcox.test(c45m, c45, paired = TRUE, exact = FALSE)$p.value   # R descarta los ceros
#@ fin

#@ m_fri
auc <- cbind(C45 = c45, m = c45m,
  cf   = c(.771,.590,.968,.654,.886,.916,.609,.563,.866,1,.965,.614,.9751,.946),
  m_cf = c(.798,.569,.967,.657,.898,.931,.685,.625,.875,1,.962,.669,.975,.970))
rownames(auc) <- 1:14      # .9751: Demšar pone 2 y 3 donde al redondear se ve empate
R <- t(apply(-auc, 1, rank)); N <- nrow(auc); k <- ncol(auc)
round(colMeans(R), 3)
chi <- 12 * N / (k * (k + 1)) * (sum(colMeans(R)^2) - k * (k + 1)^2 / 4)
FF  <- (N - 1) * chi / (N * (k - 1) - chi)
round(c(chi2 = chi, FF = FF, p = pf(FF, k - 1, (k - 1) * (N - 1), lower.tail = FALSE)), 4)
q <- qtukey(c(.95, .90), k, Inf) / sqrt(2)
round(c(CD_5 = q[1], CD_10 = q[2]) * sqrt(k * (k + 1) / (6 * N)), 2)
#@ fin

#@ m_modelos
logi  <- glm(type ~ ., binomial, Pima.tr)
arbol <- rpart(type ~ ., Pima.tr, method = "class")
y  <- Pima.te$type == "Yes"
s1 <- predict(logi, Pima.te, type = "response")
s2 <- predict(arbol, Pima.te)[, "Yes"]
c(con_diabetes = sum(y), sin = sum(!y))
#@ fin

#@ m_auc
auc_u <- function(s, y) { r <- rank(s); n1 <- sum(y); n0 <- sum(!y)
  (sum(r[y]) - n1 * (n1 + 1) / 2) / (n1 * n0) }       # U / (n1 n0)
round(c(logistica = auc_u(s1, y), arbol = auc_u(s2, y)), 3)
mean(outer(s1[y], s1[!y], ">"))                        # contando pares, uno por uno
unname(ks.test(s1[y], s1[!y])$statistic)               # el KS de un modelo de scoring
#@ fin

#@ m_mcn
ok1 <- (s1 > .5) == y; ok2 <- (s2 > .5) == y
table(logistica = ok1, arbol = ok2)
b <- sum(ok1 & !ok2); c_ <- sum(!ok1 & ok2)
binom.test(b, b + c_)$p.value                          # McNemar exacta
#@ fin

#@ m_perm
set.seed(1)
caida <- sapply(names(Pima.te)[1:7], function(v) mean(replicate(300, {
  z <- Pima.te; z[[v]] <- sample(z[[v]])               # rompe la relación con y
  auc_u(s1, y) - auc_u(predict(logi, z), y) })))
round(sort(caida, decreasing = TRUE), 3)
#@ fin

#@ m_drift
set.seed(2)
rechaza <- function(n, desv) mean(replicate(300,
  suppressWarnings(ks.test(rnorm(n), rnorm(n, desv))$p.value) < .05))
n <- c(n100 = 100, n1000 = 1000, n20000 = 20000)
round(rbind(sin_cambio = sapply(n, rechaza, 0), cambio_0.05 = sapply(n, rechaza, .05)), 2)
#@ fin

#@ m_conf
una <- function() { i <- sample(272); ent <- i[1:100]; cal <- i[101:199]; pru <- i[200:272]
  m <- lm(waiting ~ eruptions, faithful[ent, ])
  e <- sort(abs(faithful$waiting[cal] - predict(m, faithful[cal, ])))
  q <- e[ceiling(100 * .90)]                           # el residuo en el puesto 90 de 99
  c(q = q, cubre = mean(abs(faithful$waiting[pru] - predict(m, faithful[pru, ])) <= q)) }
set.seed(3); round(rowMeans(replicate(2000, una())), 3)
#@ fin

#@ a_mw
set.seed(4)
sim <- replicate(2000, { A <- rexp(2000, 1); B <- rlnorm(2000, -.5, 1)   # las dos con media 1
  c(welch = t.test(A, B)$p.value, mw = wilcox.test(A, B)$p.value) < .05 })
rowMeans(sim)
A <- rexp(1e6, 1); B <- rlnorm(1e6, -.5, 1)
round(c(media_A = mean(A), media_B = mean(B), P_B_mayor_A = mean(B > A)), 3)
#@ fin

#@ a_datos
set.seed(5); n <- 8000                                 # gasto por usuario: muchos ceros, pocos montos altos
A <- rbinom(n, 1, .10) * rlnorm(n, 3.0, 1)
B <- rbinom(n, 1, .12) * rlnorm(n, 3.1, 1)
round(c(A = mean(A), B = mean(B), dif = mean(B) - mean(A), compran_A = mean(A > 0), compran_B = mean(B > 0)), 3)
#@ fin

#@ a_perm
z <- c(A, B); obs <- mean(B) - mean(A)
dif <- replicate(5000, { i <- sample(2 * n, n); mean(z[i]) - mean(z[-i]) })
c(permutacion = (1 + sum(abs(dif) >= abs(obs))) / 5001,
  welch = t.test(B, A)$p.value, mann_whitney = wilcox.test(B, A)$p.value)
#@ fin

#@ a_boot
bt <- replicate(5000, mean(sample(B, replace = TRUE)) - mean(sample(A, replace = TRUE)))
round(quantile(bt, c(.025, .975)), 3)                  # bootstrap percentil
round(t.test(B, A)$conf.int[1:2], 3)                   # Welch
#@ fin

#@ a_razon
set.seed(6)
una <- function(U = 200) { ses <- 1 + rpois(U, 4); p <- rbeta(U, 1, 4)   # cada usuario con su propia tasa
  cl <- rbinom(U, ses, p); g <- rep(0:1, U / 2)
  razon <- function(G) c(cl %*% G / ses %*% G - cl %*% (1 - G) / ses %*% (1 - G))
  G <- replicate(199, sample(g))                       # 199 repartos de usuarios
  c(por_sesion = prop.test(tapply(cl, g, sum), tapply(ses, g, sum), correct = FALSE)$p.value < .05,
    permutar_usuarios = (1 + sum(abs(razon(G)) >= abs(razon(cbind(g))))) / 200 <= .05) }
rowMeans(replicate(2000, una()))                       # sin efecto: debería dar 0.05
#@ fin

#@ a_peek
set.seed(7)
mirar <- function() { A <- rexp(1000); B <- rexp(1000)   # sin efecto
  p <- sapply(seq(100, 1000, 100), function(m) wilcox.test(A[1:m], B[1:m])$p.value)
  c(solo_al_final = p[10] < .05, diez_miradas = any(p < .05), bonferroni = any(p < .005)) }
rowMeans(replicate(2000, mirar()))
#@ fin
