#############################################################################################
### CUARTA PRACTICA DIRIGIDA
#############################################################################################
PD4 <- read_xlsx("PD4.xlsx") ; head(PD4)

# PREGUNTA 1
library(agricolae)
Median.test(PD4$`Dosis-0`, trt = PD4$Ciudad, alpha = 0.05,
            correct = T, console = T)
'''
H0: Me1 = Me2 = Me3 = Me4
H1: Al menos una Mei es diferente  i = 1,2,3,4
alfa = 0.05
pvalor = 0.0635 > alfa , No se rechaza H0
Conclusión: A un alfa = 0.05, no se puede afirmar que la altura
promedio de la planta cuando no se aplica fertilizante es 
diferente en al menos una de las ciudades en evaluación.
'''

# PREGUNTA 2

# Primero evaluamos la forma
library(kSamples)
ad.test(PD4$Seca~PD4$Ciudad, method = "asymptotic")

# Hipótesis para el supuesto de FORMA
'''
H0: F(X1) = F(X2) = F(X3) = F(X4)
H1: Al menos una F(Xi) es diferente  i = 1,2,3,4
alfa = 0.05
pvalor = 0.1248 > alfa , No se rechaza H0
Conclusión: A un alfa = 0.05, se puede afirmar que se cumple
el supuesto de igualdad de forma.
'''

kruskal(y = PD4$Seca, trt = PD4$Ciudad, alpha = 0.05, console = T)
kruskal(y = PD4$Seca, trt = PD4$Ciudad, alpha = 0.05, console = T,
        p.adj = "bonferroni")

# Hipótesis para la prueba kruskal
'''
H0: Me1 = Me2 = Me3 = Me4
H1: Al menos una Mei es diferente  i = 1,2,3,4
alfa = 0.05
pvalor = 0.159 > alfa , No se rechaza H0
Conclusión: A un alfa = 0.05, no se puede afirmar que la cantidad
promedio de materia seca/parcela es diferente en al menos una de 
las regones de estudio.
'''

# PREGUNTA 3
library(clinfun)
jonckheere.test(x = PD4$Comercial, g = PD4$Altitud, 
                alternative = "d")

PD4$Altitud <- factor(PD4$Altitud, ordered = T)
jonckheere.test(x = PD4$Comercial, g = PD4$Altitud, 
                alternative = "d")
'''
H0: Me1 = Me2 = Me3 = Me4
H1: Me1 > Me2 > Me3 > Me4
alfa = 0.05
pvalor = 0.3374 > alfa, No se rechaza H0
Conclusión: A un alfa = 0.05, no se puede afirmar que el rendimiento comercial 
del cultivo disminuye a medida que la altitud de la ciudad(región) donde se
ubica la parcela aumenta.
'''


# PREGUNTA 4

library(coin)
klotz_test(PD4$Seca~factor(PD4$Ciudad))

'''
H0: theta1 = theta2 = theta3 = theta4
H1: Al menos un thetai es diferente
alfa = 0.05
pvalor = 0.3508 > alfa, No se rechaza H0
Conclusión: A un alfa = 0.05, no se puede afirmar que la variabilidad de materia
seca producida es diferente en al menos una de las parcelas ubicadas en las ciudades
en estudio.
'''


# PREGUNTA 5

cusco<-subset(PD4,Ciudad=="Cusco")
library(crank)
page.trend.test(x = cusco[,3:6],ranks = F)

'''
H0: Me1 = Me2 = Me3 = Me4
H1: Me1 < Me2 < Me3 < Me4
alfa = 0.05
pvalor = 0.000 < alfa, Se rechaza H0
Conclusión: A un alfa = 0.05, se puede afirmar que la altura de la planta se 
incrementa a medida que se incrementa la dosis de fertilizante.
'''


# PREGUNTA 6
library(stats)
ayacucho <- subset(PD4, Ciudad == "Ayacucho") ; ayacucho
res <- c(ayacucho$`Tallo-0`, ayacucho$`Tallo-100`, ayacucho$`Tallo-200`, ayacucho$`Tallo-300`)
trata <- rep(1:4, rep(16,4))
bloque <- rep(1:16, 4)

quade.test(res, trata, bloque)
library(PMCMRplus)
quadeAllPairsTest(res, trata, bloque, dist = "TDist")
tapply(res, INDEX = trata, mean)

'''
H0: Me1 = Me2 = Me3 = Me4
H1: Al menos un Mei es diferente a los demás
alfa = 0.05
pvalor = 0.000 < alfa, Se rechaza H0
Conclusión: A un alfa = 0.05, se puede afirmar que el número mediano de tallos/plantas es diferente
al aplicar al menos uno de los tratamientos considerados en el estudio.

############# CUADRO RESUMEN #############
Tratamiento
4    300gr        a
3    200gr        a
2    100gr        a
1    0  gr          b

Conclusión: A un alfa = 0.05 

'''


# PREGUNTA 7
puno <- subset(PD4, Ciudad == "Puno")
resp <- c(puno$`Tallo-0`, puno$`Tallo-100`, puno$`Tallo-200`, puno$`Tallo-300`) > 4
trat <- rep(1:4, rep(16,4))
blo <- rep(1:16, 4)

library(RVAideMemoire)
cochran.qtest(resp ~ trat|blo, alpha = 0.05, p.method = "none")

'''
H0: π1 = π2 = π3 = π4
H1: Al menos un πi es diferente a los demás
alfa = 0.05
pvalor = 0.01045 < alfa, Se rechaza H0
Conclusión: A un alfa = 0.05, se puede afirmar que la proporción con más de 4 tallos es diferente
al aplicar al menos uno de los tratamientos considerados en el estudio.

############# CUADRO RESUMEN #############
Tratamiento
4    300gr        a
3    200gr        a b
2    0  gr        a b
1    100gr          b

Conclusión: A un alfa = 0.05, se puede afirmar que al aplicar 300gr, 200gr o sin fertilizante
se obtienen la mayor propoción de plantas con más de 4 tallos.
'''
























