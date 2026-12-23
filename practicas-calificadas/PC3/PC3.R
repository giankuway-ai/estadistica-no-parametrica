#######################################################################
## 3ra PRACTICA CALIFICADA
#######################################################################

datos1 <- read_xlsx("PC3.xlsx", sheet = 1) ; datos1
datos2 <- read_xlsx("PC3.xlsx", sheet = 2) ; datos2

# PREGUNTA 1 - PRUEBA DE WILCOXON
symmetry.test(datos1$Energia_despues-datos1$Energia_antes, boot = F)
'''
H0: As = 0
H1: As != 
alfa = 0.04
pvalor = 0.07387 > alfa, No se rechaza H0
Conclusion: A un alfa = 0.04 no existe evidencia estadística para rechazar H0
por lo tanto se cumple el supuesto de simetría.
'''
wilcox.exact(datos1$Energia_despues,datos1$Energia_antes, alternative = "g",
             mu = 0, paired = T, exact = T)
wilcox.exact(datos1$Energia_despues,datos1$Energia_antes, conf.int = T, conf.level = 0.96)
'''
H0: Me_despues <= Me_antes
H1: Me_despues > Me_antes
alfa = 0.04
pvalor = 0.4842
Conclusión: A un alfa = 0.04, No se puede afirmar que el monto mediano del 
programa de intervencion nutricional tenga un efecto significativo en los
adultos mayores, por lo tanto no se debe promocionar este programa.
IC al 96% = [-2 ; 2]
'''

# PREGUNTA 2 - PRUEBA DE GRAMBSCH

symmetry.test(datos1$IMC_despues-datos1$IMC_antes, boot = F)
'''
H0: As = 0
H1: As != 
alfa = 0.04
pvalor = 0.3339 > alfa, No se rechaza H0
Conclusion: A un alfa = 0.04, no existe evidencia estadística para rechazar H0,
por lo tanto se cumple el supuesto de simetría.
'''

grambsch.Var.test(datos1$IMC_despues,datos1$IMC_antes, alternative = "l")
'''
H0: theta_despues >= theta_antes
H1: theta_despues < theta_antes
alfa = 0.04
pvalor = 0.6145
Conclusión: A un alfa = 0.04, se puede afirmar que la variabilidad del IMC despues de aplicar
el programa de intervencion nutricional sea mayor que la variabilidad del IMC antes de aplicar
el programa, por lo tanto no se deben utilizar suplementos alimenticios.
'''

# PREGUNTA 3 - PRUEBA DE MANN WHITNEY
RunsTest(datos1$Edad,datos2$Edad, alternative = "t", correct = T)
'''
H0: F(x1) = F(x2)
H1: F(x1) != F(x2)
alfa = 0.04
pvalor = 0.1435 > alfa
Conclusión: A un alfa = 0.04, No existe evidencia estadísitica para rechazar H0,
por lo tanto ambos grupos tienen la misma forma.
'''

wilcox.exact(datos1$Edad, datos2$Edad, alternative = "t", mu = 0,
             paired = F, exact = T, correct = T)

wilcox.exact(datos1$Edad, datos2$Edad, conf.int = T, conf.level = 0.96)
'''
H0: Me_1 = Me_2
H1: Me_1 != Me_2
alfa = 0.04
pvalor = 0.573
Conclusión: A un alfa = 0.04, No se puede afirmar que la mediana de las 
edades de ambos grupos sean diferentes, por lo tanto la afirmación del investigador
es incorrecta
IC al 96% = [-3 ; 4]
'''

# PREGUNTA 4 - PRUEBA DE ANSARI - BRADLEY
# symmetry.test(datos1$Actividad-datos2$Actividad, boot = F)
symmetry.test(datos1$Actividad, boot = F)
symmetry.test(datos2$Actividad, boot = F)
'''
H0: As = 0
H1: As != 
alfa = 0.04
pvalor = 0.8711 > alfa, No se rechaza H0
Conclusion: A un alfa = 0.04, no existe evidencia estadística para rechazar H0,
por lo tanto se cumple el supuesto de simetría.
'''

wilcox.exact(datos1$Actividad,datos2$Actividad,mu=0,paired = F, alternative = "t",
             exact = T, correct = T)

'''
H0: Me_1 = Me_2
H1: Me_1 != Me_2
alfa = 0.04
pvalor = 0.5226
Conclusión: A un alfa = 0.04, No se puede afirmar que el valor de la mediana del
nivel de actividad fisica sea diferente, por lo tanto no se rechaza H0.
'''
ansari.exact(datos2$Actividad,datos1$Actividad, alternative = "l")
ansari.exact(datos1$Actividad,datos2$Actividad, alternative = "g")
'''
H0: theta_1 <= theta_2
H1: theta_1 > theta_2
alfa = 0.04
pvalor = 0.6956 > alfa, No se rechaza H0
Conlcusión: A un alfa = 0.04, No se puede afirmar que la variabilidad del grupo1 sea mayor
que la variabilidad del grupo2, por lo tanto la afirmación de la revista cientifica es incorrecta.
'''

# PREGUNTA 5 - PRUEBA DE CONOVER

n <- c(datos1$IMC_antes, datos2$IMC) ; n
g <- factor(c(rep("intervencion", length(datos1$IMC_antes)),
            rep("control", length(datos2$IMC)))) ; g

conover_test(n~g)
'''
H0: theta_interv = theta_control
H1: theta_interv != theta_control
alfa = 0.04
pvalor = 0.6087
Conclusión: A un alfa = 0.04, No se puede afirmar que la dispersión del grupo con intervencion
sea diferente que la dispersión del grupo control, por lo tanto no se puede cuestionar los 
resultados del experimento
'''



fp.test()








