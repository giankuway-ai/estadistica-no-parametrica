#######################################################################
## 1RA PRACTICA CALIFICADA
#######################################################################
PC1 <- read_xlsx("PC1.xlsx")
View(PC1)
#Pregunta 1
library(car)
sur<-subset(PC1,sede=="Sur")
s1<-as.numeric(as.factor(sur$satisfacción1)) ; s1
s2<-as.numeric(as.factor(sur$satisfacción2)) ; s2
cor.test(s1,s2,alternative = "g",method = "s")

cor.test(s1,s2,alternative = "g", method = "k")




#Pregunta 2
este<-subset(PC1,sede=="Este")
library(DescTools)
StuartMaxwellTest(x = este$consulta1,y=este$consulta2)

#Pregunta 3
centro<-subset(PC1,sede=="Centro")
tabla1<-table(centro$contacto) ; tabla1
prob<-c(0.3,0.2,0.5)
chisq.test(x = tabla1,p = prob)
library(RVAideMemoire)
multinomial.test(as.vector(tabla1),p = prob)

#Pregunta 4
norte<-subset(PC1,sede=="Norte")
table(norte$pago)
binom.test(x = 46,n = 134,p = 0.35,alternative = "l")
binom.test(x = 88,n = 134,p = 0.35,alternative = "t",conf.level = 0.96)

#Pregunta 5
neste<-subset(PC1,sede!="Este")
yoga<-ifelse(neste$actividad=="Yoga",1,0)
mantelhaen.test(yoga,neste$género,neste$sede,alternative = "t")
mantelhaen.test(yoga,neste$género,neste$sede,alternative = "t",
                correct = TRUE, exact = TRUE)


#Pregunta 6
table(PC1$nivel,PC1$sede)
tabla2<-matrix(c(30,77,34,100),2,2) ; tabla2
fisher.test(tabla2,alternative = "l")













