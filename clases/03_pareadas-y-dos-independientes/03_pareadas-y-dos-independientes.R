################################
#Prueba para una muestra pareada
################################
Caso3 <- read_xlsx("Caso 3.xlsx")
#1. Prueba de Signos
mas<-subset(Caso3,Género=="Masculino")
library(BSDA)
SIGN.test(x = mas$WebD,y = mas$WebA,md = 0,
          alternative = "g")
SIGN.test(x = mas$WebA,y = mas$WebD,md = 0,
          alternative = "l")

SIGN.test(x = mas$WebD,y = mas$WebA,
          alternative = "t",conf.level = 0.96)

length(which(mas$WebD-mas$WebA==0))
pbinom(12,20,0.5,lower.tail = F)
binom.test(13,20,0.5,"g")
#Con aproximación
pnorm((13-0.5*20)/(sqrt(20)/2),lower.tail=F)

#2. Prueba de Wilcoxon
library(lawstat)
symmetry.test(mas$WebD-mas$WebA,boot=F,option = "MGG")
library(exactRankTests)
wilcox.exact(x = mas$WebD,y = mas$WebA,
             alternative = "g",mu = 0,paired = T,
             exact = F )
wilcox.exact(x = mas$WebD,y = mas$WebA,
             alternative = "g",mu = 0,paired = T,
             exact = T )
wilcox.exact(x = mas$WebD,y = mas$WebA,
             paired = T,conf.int = T,conf.level = 0.96 )


#3. Prueba de Grambsch
library(lawstat)
symmetry.test(mas$WebA-mas$WebD,boot=F)
library(PairedData)
grambsch.Var.test(x = mas$WebA,y = mas$WebD,
                  alternative="g")

pnorm(0.97213,lower.tail=F)

#4. Prueba de Mc Culloch
mcculloch.Var.test(x = mas$WebA,y = mas$WebD,
                   alternative = "g",exact = T,continuity =T)


########################################
#Prueba para dos muestras independientes
#######################################

#5. Prueba de Kolmogorov-Smirnov
datos1<-rnorm(25,5,2)
datos2<-rexp(25,1/5)
datos3<-rnorm(25,5,2)
datos4<-rnorm(25,10,2)

plot.ecdf(datos1,col="blue")
plot.ecdf(datos2,col="red",add=T)
plot.ecdf(datos3,col="green",add=T)
plot.ecdf(datos4,col="orange",add=T)

ks.test(datos1,datos2)
ks.test(datos1,datos3)
ks.test(datos1,datos4)
ks.test(datos1+5,datos4)
ks.test(datos1+4,datos4)

mean(datos1)
mean(datos4)

tapply(Caso3$Ingresos,Caso3$Género,mean)
tapply(Caso3$Ingresos,Caso3$Género,length)
tapply(Caso3$Ingresos,Caso3$Género,sd)
plot.ecdf(mas$Ingresos,col="blue")
plot.ecdf(fem$Ingresos,col="red",add=T)
fem<-subset(Caso3,Género=="Femenino")
ks.test(mas$Ingresos,fem$Ingresos)

#6. Prueba de Wald-Wolfowitzs
library(DescTools)
RunsTest(mas$Ingresos,fem$Ingresos)

#7. Prueba de Mann-Whitney
wilcox.test(fem$Ingresos,mas$Ingresos,
            alternative = "g",mu = 10,
            paired=F,correct = T)
library(exactRankTests)
wilcox.exact(fem$Ingresos,mas$Ingresos,
             alternative = "g",mu = 10,
             paired=F,correct = T, exact = T)

wilcox.exact(fem$Ingresos,mas$Ingresos,
             paired=F,conf.int = T,conf.level = 0.96 )

#8. Prueba de Fligner-Policello
library(lawstat)
symmetry.test(fem$Ingresos,boot=F)
symmetry.test(mas$Ingresos,boot=F)
library(RVAideMemoire)
fp.test(fem$Ingresos,mas$Ingresos,delta=10,
        alternative = "greater")

potencia<-function(n1,n2,mu1,des1,mu2,des2,r,alfa){
  ts<-c()
  mw<-c()
  fp<-c()
  for (i in 1:r){
    datos1<-rnorm(n1,mu1,des1)
    datos2<-rnorm(n2,mu2,des2)
    ts[i]<-t.test(datos1,datos2,paired=F,var.equal=T)$p.value
    mw[i]<-wilcox.exact(datos1,datos2,paired=F)$p.value
    fp[i]<-fp.test(datos1,datos2)$p.value
  }
  t<-mean(ts<alfa)*100
  m<-mean(mw<alfa)*100
  f<-mean(fp<alfa)*100
  return(list(tstu=t,man=m,flig=f))
}

library(exactRankTests)
library(RVAideMemoire)
potencia(n1=20,n2=20,mu1=10,des1=2,mu2=12,des2=2,r=1000,alfa=0.05)

ks.test(fem$Familiaridad,mas$Familiaridad)
library(lawstat)
symmetry.test(fem$Familiaridad,boot=F)
symmetry.test(mas$Familiaridad,boot=F)
library(RVAideMemoire)
fp.test(fem$Familiaridad,mas$Familiaridad,delta=0,
        alternative = "two.sided")


#9. Prueba de Conover
set.seed(10)
x <- round(runif(10, 3, 7), 1)
y <- round(runif(15, 4, 9), 1)
# ---------------------------
n1 <- length(x); n2 <- length(y); n <- n1 + n2
zx <- abs(x - mean(x))
zy <- abs(y - mean(y))
r <- rank(c(zx, zy))
s <- r^2 # scores = rangos^2
# Medias de scores por grupo y media global
A1 <- mean(s[1:n1]) # mean score grupo 1
abar <- mean(s)
# Varianza muestral de los scores ecuación 2.1
V2<-var(s)
#V2 <- sum( (s - abar)^2 ) / (N - 1)
# ---------------------------
Tobs <- n1 * A1
E0T <- n1 * abar
Var0T <- (n1 * n2 / n) * V2
Z_man <- (Tobs - E0T) / sqrt(Var0T)
2*pnorm(Z_man)

library(coin)
datos<-c(x,y)
grupos<-factor(c(rep(1,n1),rep(2,n2)))
coin::conover_test(datos~grupos)

conover_test(Caso3$Horas~factor(Caso3$Género))

#10. Prueba de Reacciones Extremas de Moses
boxplot(Caso3$Horas~factor(Caso3$Género))
library(DescTools)
MosesTest(mas$Horas, fem$Horas,extreme=0)
MosesTest(fem$Horas, mas$Horas,extreme=0)
MosesTest(fem$Horas, mas$Horas,extreme=3)

#11. Prueba de Mood
ks.test(x = mas$Ingresos,y = fem$Ingresos)
library(exactRankTests)
wilcox.exact(x = mas$Ingresos,y = fem$Ingresos,paired=F)
mood.test(x = mas$Ingresos,y = fem$Ingresos,
          alternative = "g")
qnorm(0.04,lower.tail = F)
pnorm(0.55053,lower.tail = F )

#12. Prueba de Ansari-Bradley
library(exactRankTests)
ansari.exact(x = mas$Ingresos,y = fem$Ingresos,
             alternative = "g",exact = T)

#13. Prueba de Siegel-Tukey
library(DescTools)
SiegelTukeyTest(x = mas$Ingresos,y = fem$Ingresos,
                alternative = "g",correct=T)

#14. Prueba de Jackknife Miller
library(nonpar)
miller.jack(x = mas$Ingresos,y = fem$Ingresos,
            alpha = 0.04,alternative = "g")





























