################################################
## PRUEBAS ESTADÍSTICAS PARA EVALUAR UNA MUESTRA
################################################
Caso2 <- read_xlsx("Caso 2.xlsx")
View(Caso2)
#1, Prueba de Kolmogorov-Smirnov
pesos<-round(rnorm(200,78,3),1)
hist(pesos)
plot.ecdf(pesos)
ks.test(pesos,"pexp")
ks.test(pesos,"pnorm",78,3)
ks.test(pesos,"pnorm",mean(pesos),sd(pesos))

ks.test(Caso2$Monto,"pnorm")

#2. Prueba de Chi Cuadrado de Pearson
set.seed(12)
respu<-sample(0:5,80,T)
tabla<-table(respu) ; tabla
p<-mean(respu)/5
prob<-dbinom(0:5,5,p) ; prob
resulta<-chisq.test(x = tabla,p = prob)
resulta$expected

tabla2<-c(tabla[1]+tabla[2],tabla[3:4],tabla[5]+tabla[6]) ; tabla2
prob2<-c(prob[1]+prob[2],prob[3:4],prob[5]+prob[6]) ; prob2
chisq.test(x = tabla2,p = prob2)
pchisq(23.292,2,lower.tail=F)

library(nortest)
pearson.test(Caso2$Monto)
# ls("package:nortest")

#3. Prueba de Cramer von Mises
library(goftest)
goftest::cvm.test(Caso2$Monto,"pnorm",mean(Caso2$Monto),sd(Caso2$Monto),
                  estimated=F)
goftest::cvm.test(Caso2$Monto,"pnorm", estimated=T)
nortest::cvm.test(Caso2$Monto)


#4. Prueba de Anderson-Darling
goftest::ad.test(Caso2$Monto,"pnorm",mean(Caso2$Monto),sd(Caso2$Monto),
                 estimated=F)
nortest::ad.test(Caso2$Monto)

#5. Prueba de Shapiro-Wilk
shapiro.test(Caso2$Monto)
#Shapiro-Francia
nortest::sf.test(Caso2$Monto)

#6. Prueba de D'Agostino
library(fBasics)
dagoTest(Caso2$Monto)
pchisq(0.0908,2,lower.tail=F)

#7. Prueba de Jarque-Bera
library(moments)
jarque.test(Caso2$Monto)
pchisq(0.29424,2,lower.tail=F)

#8. Prueba de Lilliefors
library(nortest)
lillie.test(Caso2$Monto)
estan<-scale(Caso2$Monto)
ks.test(estan,"pnorm",0,1)
library(PoweR)
statcompute(01,Caso2$Monto)

#9. Prueba de Rachas
library(tseries)
med <- median(Caso2$Concurrencia) ; med
# probar en R de escritorio, en web no funciona
runs.test(factor(Caso2$Concurrencia>med))
2*pnorm(1.0445,lower.tail=F)

'''
H0: La secuencia del numero de concurrencia de un cliente al restaurante es aleatoria
H1: La secuencia del numero de concurrencia de un cliente al restaurante no es aleatoria
alfa = 0.03
pvalor = 0.2963 > alfa 
conclusion: A un alfa = 0.03, No podemos afirmar que la secuencia del numero de concurrencia de un cliente al restaurante
no es aleatoria
'''

# dat <- rnorm(15)
# runs.test(dat)

#10. Prueba de Bartels
library(DescTools)
BartelsRankTest(Caso2$Concurrencia, method="normal")
BartelsRankTest(Caso2$Concurrencia)


#11. Prueba de Triadas
choose(50,3)
'''
Con respecto al tamaño de muestra, se podría hacer simulacion varias veces probando distintos tamaños de muestra,
hasta observar una tendencia de que el pvalor se logre estabilizar a cierto tamaño de muestra

REVISAR: Si existe prueba de triadas para probar la asimetría en R.
'''

#12. Prueba de Cabilio-Masaro
library(lawstat)
symmetry.test(Caso2$Monto,option = "CM",boot=F)

#13. Prueba de MGG
symmetry.test(Caso2$Monto,option = "MGG",boot=F)

#14. Prueba de Signos
library(BSDA)
SIGN.test(x = Caso2$Monto,md = 29,alternative = "l")
SIGN.test(x = Caso2$Monto,conf.level = 0.97)
which(Caso2$Monto==29)
pbinom(20,48,0.5)
binom.test(20,48,0.5,"l")
#Aproximación asintótica a la normal
pnorm((20-0.5*48)/(sqrt(48)/2))


#15. Prueba de Wilcoxon
wilcox.test(x = Caso2$Monto,mu = 29,alternative = "l",correct=T)
wilcox.test(x = Caso2$Monto,mu = 29,alternative = "l",correct=F)
qsignrank(0.05,48)
psignrank(419.5,48)
library(exactRankTests)
wilcox.exact(x = Caso2$Monto,mu = 29,alternative = "l",correct=T)
wilcox.exact(x = Caso2$Monto,conf.int = T,conf.level = 0.97)

#16. Prueba de Grubbs
boxplot(Caso2$Monto)
library(outliers)
grubbs.test(x = Caso2$Monto,two.sided = T)

#16. Prueba de Dixon
dixon.test(x = Caso2$Monto[1:25],two.sided = T,
           type=22)

#17. Prueba de Rosner
shapiro.test(Caso2$Monto)
library(EnvStats)
rosnerTest(x = Caso2$Monto,k = 4,alpha = 0.05)

#Comparación de pruebas para evaluar parámetro de posición
potencia<-function(n,mu0,mu,des,r,alfa){
  signos<-c()
  wilcox<-c()
  for (i in 1:r){
    datos<-rnorm(n,mu,des)
    signos[i]<- SIGN.test(datos, md = mu0, alternative = "two.sided")$"p.value"
    wilcox[i]<-wilcox.exact(datos,mu=mu0,alternative="two.sided")$p.value
  }
  s<-mean(signos<alfa)*100
  w<-mean(wilcox<alfa)*100
  return(list(s=s,w=w))
}

library(BSDA)
library(exactRankTests)
potencia(n=45,mu0=10,mu=10.5,des=1,r=200,alfa=0.05)
potencia(n=500,mu0=10,mu=10.5,des=1,r=200,alfa=0.05)










































