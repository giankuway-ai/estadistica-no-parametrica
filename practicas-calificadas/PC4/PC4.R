#######################################################################
## 3ra PRACTICA CALIFICADA
#######################################################################

PC4 <- read_xlsx("PC4.xlsx") ; head(PC4)

# PREGUNTA 1 : Prueba de Kruskal - Wallis - paquete: agricolae
ad.test(PC4$Globulos_Blancos10mg~PC4$Raza, method = "asymptotic")
'''
H0: F(X1) = F(X2) = F(X3) = F(X4) = F(X5)
H1: Al menos una F(Xi) es diferente  i = 1,2,3,4,5
alfa = 0.05
pvalor = 0.24254 > alfa , No se rechaza H0
Conclusión: A un alfa = 0.05, se puede afirmar que se cumple
el supuesto de igualdad de forma.
'''

kruskal(PC4$Globulos_Blancos10mg, PC4$Raza, alpha = 0.05, console = T)
'''
H0: Me1 = Me2 = Me3 = Me4 = Me5
H1: Al menos una Mei es diferente  i = 1,2,3,4,5
alfa = 0.05
pvalor = 0.180 > alfa , No se rechaza H0
Conclusión: A un alfa = 0.05, no se puede afirmar que la cantidad de
globulos blancos en la dosis de 10mg sea igual en todas las razas en 
estudio.
'''


# PREGUNTA 2: Prueba de Conover - paquete: coin
blg <- subset(PC4, Raza == c("Beagle","Labrador","Gran Danes")) ; View(blg)
conover_test(blg$Peso20mg ~ factor(blg$Raza))
pchisq(2.3414,2,lower.tail = F)
'''
H0: theta_B = theta_L = theta_GD
H1: Al menos un theta_i es diferente
alfa = 0.05
pvalor = 0.3102 > alfa, No se rechaza H0
Conclusión: A un alfa = 0.05, no se puede afirmar que la variabilidad del peso
a una dosis de 20mg sea diferente en al menos una de las 3 razas consideradas.
'''


# PREGUNTA 3: Prueba de Jonckheere-Tersptra - libreria: clinfun
PC4$Raza <- factor(PC4$Raza, levels = c("Gran Danes", "Pastor Aleman", "Labrador",
                                        "Beagle", "Chihuahua"), ordered = T)

jonckheere.test(PC4$Anticuerpos40mg, PC4$Raza, alternative = "decreasing")
'''
H0: Me1 = Me2 = Me3 = Me4 = Me5
H1: Me1 > Me2 > Me3 > Me4 > Me5
alfa = 0.05
pvalor = 0.719 > alfa, No se rechaza H0
Conclusión: A un alfa = 0.05, no se puede afirmar que a medida que el tamaño
del perro, según su raza, disminuya la cantidad de anticuerpos con una dosis
de 40mg
 '''


# PREGUNTA 4: Prueba de Page - paquete: 
bea <- subset(PC4, Raza == "Beagle") ; head(bea)
page.trend.test(bea[,10:7], ranks = F)

#Otra forma
#page.trend.test(bea[, c("Temperatura80mg", "Temperatura40mg","Temperatura20mg", "Temperatura10mg")], ranks = FALSE)

'''
H0: Me_80 = Me_40 = Me_20 = Me_10
H1: Me_80 < Me_40 < Me_20 < Me_10
alfa = 0.05
pvalor = 0.000 < alfa, Se rechaza H0
Conclusión: A un alfa = 0.05, se puede afirmar que a medida que la dosis de
la vacuna disminuye, la temperatura de los perros aumenta.
'''



# PREGUNTA 5: 

gd <- subset(PC4, Raza == "Gran Danes") ; gd 
res <- c(gd$Anticuerpos10mg, gd$Anticuerpos20mg, gd$Anticuerpos40mg,
         gd$Anticuerpos80mg) > 10 & c(gd$Anticuerpos10mg, gd$Anticuerpos20mg, gd$Anticuerpos40mg,
                                      gd$Anticuerpos80mg) < 20

tra <- rep(1:4,c(15,15,15,15))
blo <- rep(1:15,4)
#length(gd$Anticuerpos10mg)

cochran.qtest(res ~ tra | blo, alpha = 0.05 )

'''
H0: π1 = π2 = π3 = π4
H1: Al menos un πi es diferente a los demás
alfa = 0.05
pvalor = 0.0003588 < alfa, Se rechaza H0
Conclusión: A un alfa = 0.05, se puede afirmar que la proporción con más de 4 
tallos es diferente al aplicar al menos uno de los tratamientos considerados 
en el estudio.

############# CUADRO RESUMEN #############
Tratamiento
1    10mg        a
2    20mg        a
3    40mg        b
4    80mg        b  

Conclusión: A un alfa = 0.05, se puede afirmar que.
'''




































