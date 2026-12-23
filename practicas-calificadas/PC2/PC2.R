#######################################################################
## 2DA PRACTICA CALIFICADA
#######################################################################
PC2 <- read_xlsx("PC2.xlsx")


#Pregunta 1

gen<-ifelse(PC2$Genero=="Masculino",1,0) ; gen
library(tseries)
runs.test(as.factor(gen>0))
#Pvalor=0.1638

'''
H0: La secuencia del genero de los postulantes es aleatorio
H1: La secuencia del genero de los postulantes no es aleatorio
alfa = 0.04
pvalor = 0.1638
conclusión: A un alfa = 0.04, no se puede afirmar que la secuencia del genero de los
postulantes no es alatorio, por lo tanto no hay sesgo.
'''



#Pregunta 2

library(lawstat)
y<-PC2$Sueldo*1.01+100 ; y
symmetry.test(PC2$Sueldo,boot=F)
symmetry.test(y,boot=F)
#pvalor=0.2384
library(exactRankTests)
wilcox.exact(x = PC2$Sueldo,alternative = "l",mu = 3100*1.01+100 )
#Rpta 0.9585
wilcox.exact(x = PC2$Sueldo,conf.int = T,conf.level = 0.94 )
#3200 3800

'''
H0: Los sueldos presentan simetria As = 0
H1: Los sueldos no presentan simetría As != 0
alfa = 0.04
pvalor = 0.2384
conclusión: A un alfa = 0.04, no se puede afirmar que los s
'''




#Pregunta 3
lam<-mean(PC2$Capacitaciones)
tabla1<-c(0,table(PC2$Capacitaciones)) ; tabla1
pr<-dpois(0:8,lam) ; pr
pr1<-c(pr,1-sum(pr)) ; 50*pr1
r1<-chisq.test(tabla1,p=pr1)
r1$expected
pr2<-c(sum(pr1[1:3]),pr1[4:7],sum(pr1[8:10]))
# sum(pr2) <- suma 1
tabla2<-c(sum(tabla1[1:3]),tabla1[4:7],sum(tabla1[8:10]))
chisq.test(tabla2,p=pr2)
pchisq(10.741,6-1-1,lower.tail=F)
# -1 <- es por k-1
# -1 <- es porque se estima un parametro
# La prueba Chi cuadrado de Pearson es la mejor para distribuciones discretas.
#pvalor=0.0296

'''
H0: El numero de capacitaciones de los postulantes se ajustan a una distribucion de poisson
H1: El numero de capacitaciones de los psotulantes No se ajustan a una distribucion de poisson
alfa = 0.04
pvalor = 0.02962875 
Conclusion: A un alfa = 0.04, No podemos afirmar que el numero de capacitaciones de los postulantes No se 
ajustan  a una distribucion de poisoon.
'''

#Pregunta 4
library(goftest)
cvm.test(PC2$Puntaje,"pexp",1/mean(PC2$Puntaje), estimated = F)
#Rpta pvalor =0.725

'''
H0: X ~ EXP()
H1: X != EXP()
'''









#Pregunta 5
library(moments)
jarque.test(PC2$Edad)
#Rpta pvalor =0.105