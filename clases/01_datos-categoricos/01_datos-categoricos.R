# PRACTICANDO
#Pregunta 1: La proporción de jóvenes residentes en Iquitos que usa frecuentemente Instagram es inferior al 45%.
library(DescTools)
library(RVAideMemoire)
library(readxl)
datos <- read_xlsx("Caso 1.xlsx") ; View(datos)
iqui<-subset(datos, Ciudad=="Iquitos")
table(iqui$Instagram)
binom.test(x = 100,n = 224,p = 0.45,alternative = "l") # prueba exacta
pbinom(100,224,0.45)  # prueba exacta

# prueba binomial Aproximada
prop.test(x = 100, n = 224, p = 0.45, alternative = "less", correct = FALSE)
#H0: pi=0.45
#H1: pi<0.45

#Intervalo de confianza
binom.test(x = 100,n = 224,conf.level = 0.95)$conf

prop.test(x = 100,p = 0.45,n = 224,alternative = "l",correct = T)
prop.test(x = 100,p = 0.45,n = 224,alternative = "l",correct = F)
#Intervalo de confianza
prop.test(x = 100,p = 0.45,n = 224,conf.level = 0.95)$conf

library(DescTools)
BinomCI(x = 100,n = 224,conf.level = 0.95,method = "wald")
BinomCI(x = 100,n = 224,conf.level = 0.95,method = "agresti-coull")



###################
#2. Prueba de Mc Nemar
###################
ayac<-subset(datos,Ciudad=="Ayacucho")
med1<-ifelse(ayac$Adición1=="baja",1,0)
med2<-ifelse(ayac$Adición2=="baja",1,0)
table(med1,med2)
mcnemar.test(med1,med2,correct = T)
mcnemar.test(med1,med2,correct = F)

library(exact2x2)
mcnemar.exact(med1,med2)

#######################
#3. Prueba de Frecuencias
#######################
truji<-subset(Caso1,Ciudad=="Trujillo")
tabla1<-table(truji$Película)
proba<-c(0.2,0.3,0.4,0.1)
chisq.test(x = tabla1,p = proba)
pchisq(340.08,3,lower.tail=F)

library(RVAideMemoire)
multinomial.test(as.vector(tabla1),p=proba)

puca<-subset(Caso1,Ciudad=="Pucallpa")
tabla2<-table(puca$Película)
chisq.test(x = tabla2,p = proba)
multinomial.test(as.vector(tabla2),p=proba)

########################
#4. Prueba de Stuart-Maxwell
########################
tum<-subset(datos,Ciudad=="Tumbes")
library(DescTools)
StuartMaxwellTest(tum$Adición1,tum$Adición2)

#########################################
#5. Prueba de Homogeneidad de Subpoblaciones
#########################################
tabla3<-table(datos$Ciudad,datos$Lectura)
tabla3
res<-chisq.test(datos$Ciudad,datos$Lectura)
res$expected
qchisq(0.05,4,lower.tail=F)
pchisq(3.0179,4,lower.tail=F)

#############################
#6. Prueba de Exacta de Fisher
#############################
tabla4<-table(datos$Instagram,datos$Ciudad)
tabla4
tabla<-matrix(c(111,87,100,124),2,2)
tabla
fisher.test(tabla,alternative = "g")

#############################
#7. Prueba de M-H-C
#############################
tabla5<-table(datos$Género,datos$Lectura,datos$Ciudad)
tabla5
mantelhaen.test(datos$Género,datos$Lectura,datos$Ciudad,correct=T, alternative = "t")

#############################
#8. Prueba de Independencia
#############################
tabla6<-table(truji$Género,truji$Película)
chisq.test(truji$Género,truji$Película)
chisq.test(tabla6)
qchisq(0.05,3,lower.tail=F)
pchisq(172.38,3,lower.tail=F)

#############################
#9. Medidas de Asociación
#############################
#a) V de Cramer
library(DescTools)
CramerV(tabla6)
library(vcd)
Assocs(tabla6)
assocstats(tabla6)

#b) Coeficiente de Contingencia de Pearson
ContCoef(tabla6)

#c) Coeficiente Phi
tabla7<-table(iqui$Género,iqui$Lectura)
assocstats(tabla7)
Phi(tabla7)

#############################
#10. Medidas de Correlación
#############################
cor.test(tum$Facebook,tum$Tlectura,
         alternative = "t",method = "s")






























































