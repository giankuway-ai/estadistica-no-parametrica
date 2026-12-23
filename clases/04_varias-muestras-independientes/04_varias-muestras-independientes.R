Caso4 <- read_xlsx("Caso 4.xlsx") ; head(Caso4)

################### PRUEBA PARA EVALUAR FORMA ##########################
#1. Prueba de Anderson-Darling
library(kSamples)
m1<-rnorm(14,20,1)
m2<-rnorm(24,20,1)
m3<-rnorm(34,30,1)
datos<-c(m1,m2,m3)
grupos<-rep(1:3,c(14,24,34))
ad.test(datos~grupos)

A<-subset(Caso4,Centro=="A")
B<-subset(Caso4,Centro=="B")
C<-subset(Caso4,Centro=="C")
D<-subset(Caso4,Centro=="D")
plot.ecdf(A$Peso1,col="red")
plot.ecdf(B$Peso1,col="green",add=T)
plot.ecdf(A$Peso1,col="blue",add=T)
plot.ecdf(A$Peso1,col="black",add=T)
boxplot(Peso1~Centro,data=Caso4)
library(vioplot)

vioplot(A$Peso1,B$Peso1,C$Peso1,D$Peso1)
tapply(Caso4$Peso1,Caso4$Centro,mean)
tapply(Caso4$Peso1,Caso4$Centro,sd)
ad.test(Caso4$Peso1~Caso4$Centro)
datos<-c(A$Peso1,B$Peso1,C$Peso1,D$Peso1+0.8)
grupo<-rep(1:4,table(Caso4$Centro))
ad.test(datos~grupo)

de<-c(scale(A$Peso1),scale(B$Peso1),scale(C$Peso1),scale(D$Peso1))
ad.test(de~grupo)


################### PRUEBAS PARA EVALUAR POSICIÓN (LOCACIÓN) ##########################

#2. Prueba de la Mediana
library(agricolae)
Median.test(y = Caso4$Peso1, trt = Caso4$Centro, alpha = 0.03)
median(Caso4$Peso1)
qchisq(0.03,3,lower.tail=F)
pchisq(15.07461,3,lower.tail=F)
Median.test(y = Caso4$Peso1,trt = Caso4$Centro,
            alpha = 0.03,group = F,correct = T)

#Verificación de pruebas de comparación por pares
AB<-rbind(A,B)
Median.test(y = AB$Peso1,trt = AB$Centro,
            alpha = 0.03,group = F,correct = T)

#3. Prueba de Kruskal-Wallis
kruskal.test(x = Caso4$Peso1,g = Caso4$Centro)
kruskal(y = Caso4$Peso1,trt = Caso4$Centro,
        alpha = 0.03,console=T)
qchisq(0.03,3,lower.tail=F)
pchisq(30.8796,3,lower.tail=F)
kruskal(y = Caso4$Peso1,trt = Caso4$Centro,
        alpha = 0.03,console=T,group = F)
kruskal(y = Caso4$Peso1,trt = Caso4$Centro,
        alpha = 0.03,console=T,group = T,p.adj = "bonferroni")

#4. Prueba de Van der Waerden
waerden.test(y = Caso4$Peso1,trt = Caso4$Centro,
             alpha = 0.03,console=T)
qchisq(0.03,3,lower.tail=F)
pchisq(32.97164,3,lower.tail=F)

#5. Prueba de J-T
library(clinfun)
Caso4$Centro<-factor(Caso4$Centro,ordered = T)
#levels(Caso4$Centro)
jonckheere.test(x = Caso4$Peso2,g = Caso4$Centro,
                alternative = "increasing")




################### PRUEBASPARA EVALUAR ESCALA (DISPERSIÓN) ##########################

#6. Prueba de Levene
levene.test(Caso4$Peso1, group = Caso4$Centro)
levene.test(Caso4$Peso1, group = Caso4$Centro, location = "mean")
levene.test(Caso4$Peso1, group = Caso4$Centro, location = "trim.mean",
            trim.alpha = 0.05)
'''
H0: theta1 = theta2 = theta3 = theta4
H1: Al menis un theta_i es diferente , i = 1,2,3,4
alfa = 0.03
pvalor = 0.01375 < alfa, Se rechza H0 (levene)
Conclusión: A un alfa = 0.03, se puede afirmar que la dispersión 
de la perdida de pes o con el método 1 es diferente en al menos uno
de los centros médicos en evaluación.
'''

#7. Prueba de Fligner-Killen
fligner.test(x = Caso4$Peso1, g = Caso4$Centro)
pchisq(8.8854, 3, lower.tail = F)

'''
H0: theta1 = theta2 = theta3 = theta4
H1: Al menis un theta_i es diferente , i = 1,2,3,4
alfa = 0.03
pvalor = 0.03085 > alfa, No se rechaza Ho (Fligner-Killen)
Conclusión: A un alfa = 0.03, se puede afirmar que la dispersión 
de la perdida de peso con el método 1 no es diferente a los pesos perdidos
de los centros médicos en evaluación.
'''

#8. Prueba de Klotzs
library(coin)
klotz_test(Caso4$Peso1~factor(Caso4$Centro))

#9. Prueba de Conover
conover_test(Caso4$Peso1~factor(Caso4$Centro))
pchisq(10.087,3,lower.tail = F)

#Prueba de comparación
n1<-nrow(A)
n2<-nrow(B)
n3<-nrow(C)
n4<-nrow(D)
n<-n1+n2+n3+n4
xbar1<-mean(A$Peso1)
xbar2<-mean(B$Peso1)
xbar3<-mean(C$Peso1)
xbar4<-mean(D$Peso1)

M1c<-(A$Peso1-xbar1)^2 ; M2c<-(B$Peso1-xbar2)^2 ; M3c<-(C$Peso1-xbar3)^2; M4c<-(D$Peso1-xbar4)^2
rdc<-rank(c(M1c,M2c,M3c,M4c))
rdc2<-rdc^2
T1<-sum(rdc2[1:n1])
T2<-sum(rdc2[(n1+1):(n1+n2)])
T3<-sum(rdc2[(n1+n2+1):(n1+n2+n3)])
T4<-sum(rdc2[(n1+n2+n3+1):n])
Tbar<-(T1+T2+T3+T4)/n
Vt<-(sum(rdc^4)-n*Tbar^2)/(n-1)
Tcon<-((T1^2/n1+T2^2/n2+T3^2/n3+T4^2/n4)-n*Tbar^2)/Vt
1-pchisq(Tcon,4-1)

#Comparaciones múltiple: "M1vsM2"
dif<-abs(T1/n1-T2/n2)
vc<-qt(1-0.03/2,n-4)*sqrt((1/n1+1/n2)*Vt*((n-1-Tcon)/(n-4)))

#Comparaciones múltiple: "M1vsM3"
dif<-abs(T1/n1-T3/n3)
dif
vc<-qt(1-0.03/2,n-4)*sqrt((1/n1+1/n3)*Vt*((n-1-Tcon)/(n-4)))
vc

#Comparaciones múltiple: "M1vsM4"
dif<-abs(T1/n1-T4/n4)
dif
vc<-qt(1-0.03/2,n-4)*sqrt((1/n1+1/n4)*Vt*((n-1-Tcon)/(n-4)))
vc

#Comparaciones múltiple: "M2vsM3"
dif<-abs(T2/n2-T3/n3)
dif
vc<-qt(1-0.03/2,n-4)*sqrt((1/n2+1/n3)*Vt*((n-1-Tcon)/(n-4)))
vc

#Comparaciones múltiple: "M2vsM4"
dif<-abs(T2/n2-T4/n4)
dif
vc<-qt(1-0.03/2,n-4)*sqrt((1/n2+1/n4)*Vt*((n-1-Tcon)/(n-4)))
vc

#Comparaciones múltiple: "M3vsM4"
dif<-abs(T3/n3-T4/n4)
dif
vc<-qt(1-0.03/2,n-4)*sqrt((1/n3+1/n4)*Vt*((n-1-Tcon)/(n-4)))
vc


compaconover <- function(...,alfa){
  valores=list(...)
  k=length(valores)
  cat("k=",k,"\n")
  n=0
  c=c()
  for(i in 1:k){
    ni<-length(valores[[i]])
    cat("n",i,"=",ni,"\n")
    n<-n+ni
    xbari=mean(valores[[i]])
    Mci<- (valores[[i]]-xbari)^2
    c=c(c,Mci)
  }
  
  rdc<-rank(c)
  rdc2<-rdc^2
  cat("n =",n,"\n")
  w=1
  l=0
  Tbar=0
  susu=0
  for (i in 1:k) {
    ni<-length(valores[[i]])
    l=l+ni
    Ti<-sum(rdc2[w:l])
    cat("T",i,"<-",Ti,"\n")
    susu=susu+Ti^2/ni
    Tbar<-Tbar+ (Ti)/n
    w=w+ni
    cat("T",i,"/","n",i,"=",Ti/ni,"\n")
  }
  
  cat("Tbar=",Tbar,"\n")
  Vt<-(sum(rdc^4)-n*Tbar^2)/(n-1)
  cat("Vt=",Vt,"\n")
  Tcon<-(susu-n*Tbar^2)/Vt
  cat("Tcon=",Tcon,"\n")
  cat("pvalor =",1-pchisq(Tcon,k-1),"\n")
  
  l=0
  w=1
  k2=k
  for (i in 1:k) {
    ni<-length(valores[[i]])
    l=l+ni
    for (j in (i+1):k) {
      
      g=0
      for (t in 1:(j-1)) {
        if(t<k){
          nt<-length(valores[[t]])
          g=g+nt}
      }
      
      if((j<=k)&&(i != j) ){
        cat("COMPARANDO",i,j,"\n")
        nj<-length(valores[[j]])
        Ti<-sum(rdc2[w:l])
        Tj<-sum(rdc2[(g+1):(g+nj)])
        dif<-abs(Ti/ni-Tj/nj)
        vc<-qt(1-alfa/2,n-k2)*sqrt((1/ni+1/nj)*Vt*((n-1-
                                                      Tcon)/(n-k2)))
        
        cat("dif=",dif,"vc=",vc,"\n")
        if(dif<vc){sol=c("ns")}
        else(sol=c("*"))
        print(sol)
      }
      
      
    }
    w=w+ni}
}

# ejemplo de como poner los argumentos
#siempre poner alfa=
#aconsejo ponerlos en orden
compaconover(A$Peso1,B$Peso1,C$Peso1,D$Peso1,alfa=0.03)

#10. Prueba Q de Cochran
C<-subset(Caso4,Centro=="C")
res<-c(C$Colesterol1,C$Colesterol2,C$Colesterol3)
tra<-factor(rep(1:3,rep(40,3)))
blo<-factor(rep(1:40,3))
library(RVAideMemoire)
cochran.qtest(res~tra|blo,p.method="none")
qchisq(0.03,2,lower.tail = F)
pchisq(13.7222,2,lower.tail = F)

library(exactRankTests)
wilcox.exact(x = C$Colesterol1,y = C$Colesterol2,
             paired = T,alternative = "t",mu = 0)

library(exact2x2)
mcnemar.exact(x = C$Colesterol1,y = C$Colesterol2)

#11. Prueba de Friedman
library(agricolae)
peso<-c(A$Peso1,A$Peso2,A$Peso3)
metodo<-rep(1:3,rep(33,3))
paciente<-rep(1:33,3)
friedman(judge = paciente,trt = metodo,evaluation = peso,alpha = 0.03,
         group = T,console = T)
pchisq(36.60606,2,lower.tail=F)
qchisq(0.03,2,lower.tail=F)

#12. Prueba de Quade
quade.test(y = peso,groups = metodo,blocks = paciente)
# corroborando el pvalor
1 - pf(26.146,2,64)
library(PMCMRplus)
quadeAllPairsTest(y = peso,groups = metodo,blocks = paciente)

#13. Prueba de Page
library(crank)
page.trend.test(x = B[,2:4],ranks = F)
# corroborando el pvalor
pvalor <- 1 - pnorm(1.125)


#14. Prueba de Durbin
library(agricolae)
estudiantes <- gl(14,4)
definicion<-
  c(1,3,4,6,2,3,5,6,1,2,6,7,4,5,6,7,2,5,7,8,1,4,7,8,3,4,5,8,1
    ,2,3,8,3,6,7,8,1,5,6,8,2,4,6,8,1,2,4,5,2,3,4,7,1,3,5,7)
puntajes<-
  c(3,1,4,2,4,1,3,2,2,4,1,3,2,4,1,3,4,3,2,1,1,2,4,3,1,3,4,2,2
    ,4,1,3,1,2,3,4,1,4,2,3,4,2,1,3,1,3,2,4,4,2,1,3,2,1,4,3)

durbin.test(judge = estudiantes,trt = definicion,evaluation = puntajes,
            group=T,console=T,alpha = 0.05)


#15. Prueba de Skilling-Mac
fix(C)
head(C)
library(Skillings.Mack)
res<-c(C$Peso1,C$Peso2,C$Peso3)
tra<-rep(1:3,rep(40,3))
blo<-rep(1:40,3)
Ski.Mack(y = res,groups = tra,blocks = blo)
qchisq(0.03,2,lower.tail=F)
pchisq(70.704153,2,lower.tail=F)





















