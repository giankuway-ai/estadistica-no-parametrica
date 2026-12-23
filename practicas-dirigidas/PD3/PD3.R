#############################################################################################
### TERCERA PRACTICA DIRIGIDA
#############################################################################################
PD3<-read_xlsx("PD3.xlsx") ; head(PD3)

# EJERCICIO 1 - WILCOXON (crédito adeudado - tarjeta de crédito Dorada)
dorada <- subset(PD3, Tarjeta == "Dorada") ; dorada

symmetry.test(dorada$Deunov-dorada$Deudic,boot = F)
symmetry.test(dorada$Deudic-dorada$Deunov,boot = F)
'''
H0: As = 0
H1: As != 0
alfa = 0.03
p.valor = 0.6096 > alfa ; No se rechaza H0
Conclusión: A un alfa = 0.03 se cumple el supuesto de simetría.
'''

wilcox.exact(dorada$Deudic, dorada$Deunov , alternative = "g", mu = 0.55, paired = T, exact = T)

#Intervalo de confianza al 0.97
wilcox.exact(dorada$Deudic, dorada$Deunov, conf.int = T, conf.level = 0.97)

'''
H0: Me_dic - Me_nov <= 0.55
H1: Me_dic - Me_non > 0.55
alfa = 0.03
p.valor = 0.9977 > alfa ; No se rechaza H0
CONCLUSIÓN: A un alfa = 0.03, No se puede afirmar que el monto mediano de adeudado en el mes de diciembre suprera
al del mes de noviembre en en más de 550 s/, por lo tanto no es correcta la afirmación del gerente financiero.
'''

# EJERCICIO 2 - MC CULLOCH ( variabilidad del número de retiros - tarjeta de crédito Plateada)

plateada <- subset(PD3, Tarjeta == "Plateada") ; plateada

symmetry.test(plateada$Retinov-plateada$Retidic, boot = F)

'''
H0: As = 0
H1: As !=0
alfa = 0.03
p.valor = 0.07655 > alfa ; No se rechaza H0
CONCLUSIÓN: A un alfa = 0.03, se cumple el supuesto de simetría.
'''

mcculloch.Var.test(plateada$Retinov, plateada$Retidic, alternative = "l", exact = T,
                   method = "spearman", continuity = T)
'''
H0: Theta_nov >= theta_dic  ~ theta_nov/theta_dic >= 1
H1: theta_nov < theta_dic   ~ theta_nov/theta_dic < 1
alfa = 0.03
p.valor = 0.931 > alfa ; No se rechaza H0
CONCLUSIÓN: A un alfa=0.03, no se puede afirmar que la variabilidad del numero de retiros en el mes de noviembre es
menor a la variabilidad del numero de retiros en el mes de diciembre, por lo tanto no es correcta la afirmación del
gerente financiero 
'''

# EJERCICIO 3 - Kolmogorov-Smirnov ()

clasica <- subset(PD3, Tarjeta == "Clásica") ; clasica 
plot.ecdf(clasica$Deunov, col = "blue")
plot.ecdf(plateada$Deunov, col = "red", add = T)
tapply(PD3$Deunov, PD3$Tarjeta, mean)
tapply(PD3$Deunov, PD3$Tarjeta, sd)

ks.test(x=clasica$Deunov, y=plateada$Deunov)

'''
H0: F(Xc) = F(Xp)
H1: F(Xc) != F(Xp)
alfa = 0.03
pvalor = 0.8869
Conclusción: A un alfa = 0.03, No podemos afirmar que la distribución del monto de crédito adeudado en el mes de noviembre
entre clientes con tarjeta de crédito Clásica y Plateada es diferente
'''


# EJERCICIO 4 - Wilcoxon - Mann Whitney

plot.ecdf(clasica$Deudic,col="blue")
plot.ecdf(dorada$Deudic,col="red",add=T)
ks.test(x = clasica$Deudic,y = dorada$Deudic)
'''
H0: F(Xc) = F(Xd)
H1: F(Xc) != F(Xd)
alfa = 0.03
pvalor = 0.6314471
Conclusión: A un alfa = 0.03, se cumple el supuesto de igualdad de forma del monto adecuado en el mes de diciembre
entre lo s clientes con tarjeta de crédito clásica y dorada.
'''

wilcox.exact(x = dorada$Deudic,y = clasica$Deudic,alternative = "g",
             mu= 0.15,paired = F,exact = T)

wilcox.exact(x = dorada$Deudic,y = clasica$Deudic,conf.int = T,
             conf.level = 0.97)

'''
H0: Me_dorada - Me_ Clasic <= 0.15
H1: Me_dorada - Me_ Clasic > 0.15
alfa = 0.03
pvalor = 0.935
Conclusción: A un alfa = 0.03, No podemos afirmar que el monto mediano adeudado en el mes de diciembre de los clientes 
con tarjeta de crédito Dorada supera al de los clientes con tarjeta de crédito Clásica en más de 150 soles, por lo tanto
la afirmación del gerente financiero es incorrecta.
'''


# EJERCICIO 5 - Connover

negra<-subset(PD3,Tarjeta=="Negra")
library(coin)
res<-c(clasica$Deudic,negra$Deudic)
grupo<-factor(rep(1:2,c(33,28)))
conover_test(res~grupo)

'''
H0: theta_c = theta_n
H1: theta_c != theta_n
alfa = 0.03
pvalor = 0.053
Conclusión: A un alfa = 0.03, No podemos afirmar que la dispersión del monto adeudado en el mes de diciembre
entre los clientes con tarjeta de crédito negra y cláscia difiera.
'''


# EJERCICIO 6 - Seagle Tukey

plot.ecdf(clasica$Deudic,col="blue")
plot.ecdf(dorada$Deudic,col="red",add=T)
ks.test(clasica$Deudic,dorada$Deudic)

'''
H0: Me_C = Me_d
H1: Me_C != Me_d
alfa = 0.03
pvalor = 0.3747
Conclusión: A un alfa = 0.03, se cumple el supuesto de igualdad de posición del monto de crédito
adeudado en el mes de diciembre entre los clientes con tarheta de crédito clásica y dorada.
'''


library(exactRankTests)
wilcox.exact(clasica$Deudic,dorada$Deudic,paired=F,
             exact = T)
library(DescTools)
SiegelTukeyTest(x = clasica$Deudic,y = dorada$Deudic,
                alternative = "l",exact = T,correct = T)


'''
H0: theta_c = theta_n
H1: theta_c != theta_n
alfa = 0.03
pvalor = 0.053
Conclusión: A un alfa = 0.03, No podemos afirmar que la dispersión del monto adeudado en el mes de diciembre
entre los clientes con tarjeta de crédito negra y cláscia difiera.
'''




#######################################################################################################
#Pregunta 1
dorada<-subset(PD3,Tarjeta=="Dorada")
library(lawstat)
symmetry.test(dorada$Deunov-dorada$Deudic,boot=F)
symmetry.test(dorada$Deudic-dorada$Deunov,boot=F)
library(exactRankTests)
wilcox.exact(x = dorada$Deudic,y = dorada$Deunov,alternative = "g",
             mu = 0.55,paired = T,exact=T)

#Intervalo de confianza
wilcox.exact(x = dorada$Deudic,y = dorada$Deunov,conf.int = T, 
             conf.level = 0.97 )



#Pregunta 2 
plateada<-subset(PD3,Tarjeta=="Plateada")
symmetry.test(plateada$Retinov-plateada$Retidic,boot=F)
library(PairedData)
mcculloch.Var.test(x = plateada$Retinov,y = plateada$Retidic,
                   alternative = "l",exact=T,method="spearman",
                   continuity = T)

#Pregunta 3
clasica<-subset(PD3,Tarjeta=="Clásica")
plot.ecdf(clasica$Deunov,col="blue")
plot.ecdf(plateada$Deunov,col="red",add=T)
tapply(PD3$Deunov,PD3$Tarjeta,mean)
tapply(PD3$Deunov,PD3$Tarjeta,sd)

ks.test(x = clasica$Deunov,y = plateada$Deunov)


#Pregunta 4
plot.ecdf(clasica$Deudic,col="blue")
plot.ecdf(dorada$Deudic,col="red",add=T)
ks.test(x = clasica$Deudic,y = dorada$Deudic)
wilcox.exact(x = dorada$Deudic,y = clasica$Deudic,alternative = "g",
             mu= 0.15,paired = F,exact = T)

wilcox.exact(x = dorada$Deudic,y = clasica$Deudic,conf.int = T,
             conf.level = 0.97)



#Pregunta 5
negra<-subset(PD3,Tarjeta=="Negra")
library(coin)
res<-c(clasica$Deudic,negra$Deudic)
grupo<-factor(rep(1:2,c(33,28)))
conover_test(res~grupo)
# length(clasica$Deudic)


#Pregunta 6
plot.ecdf(clasica$Deudic,col="blue")
plot.ecdf(dorada$Deudic,col="red",add=T)
ks.test(clasica$Deudic,dorada$Deudic)
library(exactRankTests)
wilcox.exact(clasica$Deudic,dorada$Deudic,paired=F,
             exact = T)
library(DescTools)
SiegelTukeyTest(x = clasica$Deudic,y = dorada$Deudic,
                alternative = "l",exact = T,correct = T)



#Pregunta 7
library(nonpar)
miller.jack(x = negra$Retidic,y = dorada$Retidic,
            alpha = 0.03,alternative = "g",exact = T)









# EJERCICIO 5 - Conover

negra <- subset(PD3, Tarjeta == "Negra") ; negra 

res <- c(clasica$Deudic, negra$Deudic) ; res
grupo <- factor(rep(1:2, c(33,28))) ; grupo
conover_test(res~grupo)




####################################################################
PD3<-read_xlsx("PD3.xlsx")
#1 wilcoxon
dor<-subset(PD3,Tarjeta  == "Dorada") ; dor
symmetry.test(dor$Deudic-dor$Deunov, boot=F)
wilcox.exact(dor$Deudic,dor$Deunov,alternative = "g",mu =0.55,paired = T,exact = T,)

#2 - mc culloch
plat <- subset(PD3,Tarjeta=="Plateada") ; plat 
symmetry.test(plat$Retinov-plat$Retidic,boot = F)

mcculloch.Var.test(plat$Retinov,plat$Retidic, alternative = "l",
                   method = "s", exact = T, continuity = T)


#3 - kolmogorov
clasi <- subset(PD3,Tarjeta=="Clásica") ; clasi

ks.test(clasi$Deunov,plat$Deunov, alternative = "t")
#conclusion: a un nivel de 0.03, No se rechaza H0, por lo tanto no se puede afirmar que
#la distribucion del monto de credito adeudado para el mes de noviembre sea diferente, por lo
# tanto la afirmacion del gerente financiero es incorrecta

# 4 mann whitney
ks.test(dor$Deudic,clasi$Deudic)
wilcox.exact(dor$Deudic,clasi$Deudic,alternative = "g",mu = 0.15,
             paired = F, correct = T, exact = T)



















































