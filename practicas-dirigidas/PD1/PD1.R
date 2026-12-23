# PRIMERA PRACTICA DIRIGIDA
PD1 <- read_xlsx("PD1.xlsx", sheet = 1)

#Pregunta 1
sjl<-subset(PD1, Distrito=="San Juan de Lurigancho")
table(sjl$Gas)
binom.test(x = 48,n = 94,p = 0.3,alternative = "l")

#Pregunta 2
agus<-subset(PD1, Distrito=="El Agustino")
table(agus$Uso1)
table(agus$Uso2)
library(DescTools)
StuartMaxwellTest(agus$Uso1,agus$Uso2)

#Pregunta 3
sa<-subset(PD1, Distrito=="Santa Anita")
tabla1<-table(sa$Uso1)
prob<-c(0.5,0.3,0.2)
chisq.test(x = tabla1,p = prob)

library(RVAideMemoire)
multinomial.test(as.vector(tabla1), prob)

#Pregunta 4
chisq.test(PD1$Distrito,PD1$Gas)

#Pregunta 5
mantelhaen.test(x = PD1$Gas,y = PD1$Reclamo,z = PD1$Distrito)

#Pregunta 6
table(PD1$Uso2,PD1$Distrito)
tabla2<-matrix(c(36,71,33,62),2,2)
fisher.test(x = tabla2,alternative = "l")

chisq.test(tabla2)
fisher.test(x = tabla2,alternative = "t")

#Pregunta 7
lo<-subset(PD1, Distrito=="Los Olivos")
chisq.test(lo$Uso1,lo$Antigüedad)

#Pregunta 8
cor.test(x = lo$Opinión1,y=lo$Opinión2,method = "s",alternative="g")

###############################################################################################
## SOLUCIONARIO PC1 NO PARAMÉTRICA 
##############################################################################################
library(readxl)
PC1 <- read_excel("PC1.xlsx") ; PC1
View(PC1)
#Pregunta 1
library(car)
sur<-subset(PC1,sede=="Sur")
cor.test(PC1$consulta1,PC1$consulta2,alternative = "g",method = "s")

# Código recomendado para tu problema
orden <- c("Muy insatisfecho", "Insatisfecho", "Neutral", "Satisfecho", "Muy satisfecho")

sur <- subset(PC1, sede == "Sur")

sur$satisfaccion1_num <- as.numeric(factor(sur$satisfacción1, levels = orden))
sur$satisfaccion2_num <- as.numeric(factor(sur$satisfacción2, levels = orden))

# Prueba de correlación
cor.test(sur$satisfaccion1_num, sur$satisfaccion2_num, 
         method = "spearman", alternative = "greater")

#Pregunta 2
este<-subset(PC1,sede=="Este")
library(DescTools)
StuartMaxwellTest(x = este$consulta1,y=este$consulta2)

#Pregunta 3
centro<-subset(PC1,sede=="Centro")
tabla1<-table(centro$contacto)
prob<-c(0.3,0.2,0.5)
chisq.test(x = tabla1,p = prob)
library(RVAideMemoire)
multinomial.test(as.vector(tabla1),p = prob)

#Pregunta 4
norte<-subset(PC1,sede=="Norte")
table(norte$pago)
binom.test(x = 46,n = 134,p = 0.35,alternative = "l",conf.level = 0.96)
binom.test(x = 88,n = 134,p = 0.35,alternative = "t",conf.level = 0.96)$conf

#Pregunta 5
neste<-subset(PC1,sede!="Este")
yoga<-ifelse(neste$actividad=="Yoga",1,0)
mantelhaen.test(yoga,neste$género,neste$sede,alternative = "t")

#Pregunta 6
table(PC1$nivel,PC1$sede)
tabla2<-matrix(c(30,77,34,100),2,2)
fisher.test(tabla2,alternative = "l")


#############################################################################################
### SEGUNDA PRACTICA DIRIGIDA
#############################################################################################

PD2<-read_xlsx("PD2.xlsx")
View(PD2)
max(PD2$Cupones)
min(PD2$Cupones)

  #Pregunta 1
library(goftest)
ad.test(PD2$Inventario,"punif",min(PD2$Inventario),max(PD2$Inventario),estimated = F)










































