#############################################################################################
### SEGUNDA PRACTICA DIRIGIDA
#############################################################################################
PD2<-read_xlsx("PD2.xlsx")



#Pregunta 1
library(goftest)
ad.test(PD2$Inventario,"punif",min(PD2$Inventario),max(PD2$Inventario),
        estimated = F)

#Pregunta 2
library(fBasics)
dagoTest(PD2$Ventas)

#Pregunta 3
tabla<-c(table(PD2$Cupones),0) ; tabla
p<-mean(PD2$Cupones)/5
prob<-dbinom(0:5,5,p)
res<-chisq.test(tabla,p=prob)
res$expected
tabla1<-c(tabla[1:3],sum(tabla[4:6]))
prob1<-c(prob[1:3],sum(prob[4:6])) ; # sum(prob1)
chisq.test(tabla1,p=prob1)
pchisq(0.2512,2,lower.tail = F)

#Pregunta 4
modelo<-lm(Ventas~Publicidad,data=PD2)
resi<-modelo$residuals
ref<-mean(modelo$residuals)
library(tseries)
runs.test(as.factor(resi>ref))

#Pregunta 5
library(lawstat)
symmetry.test(PD2$Ventas,option = "MGG",boot=F)
library(exactRankTests)
wilcox.exact(x = PD2$Ventas,alternative = "g",mu = 350)

wilcox.exact(x = PD2$Ventas,conf.level = 0.97,conf.int = T)
