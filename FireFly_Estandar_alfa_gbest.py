import random
import math
import Algortimo_geneticoV4 as fc
import os
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

os.system("clear")


def inicializar(poblacion,dimension,lim):
    poblacion_inicial = []

    for i in range(poblacion):
        gen = []
        for y in range(dimension):
            numero = random.uniform(lim[0],lim[1])
            gen.append(numero)
        poblacion_inicial.append(gen)

    return poblacion_inicial

def fitness (poblacion_calcular,funcion):
    poblacion_fit =[]
    match  funcion:
        case  '1':
            poblacion_fit = fc.funcionobjetivo_spherical(poblacion_calcular)
        case '2':
            poblacion_fit = fc.funcion_quadric(poblacion_calcular)
        case '3':
            poblacion_fit = fc.funcion_ackley(poblacion_calcular)
        case "4":
            poblacion_fit=fc.funcion_bohachevsky(poblacion_calcular)
        case "5":
            poblacion_fit=fc.funcion_Colville(poblacion_calcular)
        case "6":
            poblacion_fit = fc.funcion_Easom(poblacion_calcular)
        case "7":
            poblacion_fit= fc.funcion_Griewank(poblacion_calcular)
        case "8":
            poblacion_fit=fc.funcion_Hyperellipsoid(poblacion_calcular)
        case "9":
            poblacion_fit=fc.funcion_Rastrigin(poblacion_calcular)
        case "10":
            poblacion_fit=fc.funcion_Rosenbronk(poblacion_calcular)
        case "11":
            poblacion_fit= fc.funcion_Schwefel(poblacion_calcular)
        case _:
            poblacion_fit = fc.funcionobjetivo_spherical(poblacion_calcular)

    return poblacion_fit


def fun_firefly(poblacion_inicial,poblacion_fit,Beta,Gamma,Alpha,limites,mejor_gen_global,funcion):
    
    for i in range(poblacion):
        movimiento_sugerido =[]
        posicion=[]
        #print("Poblacion ", poblacion_inicial[i])
        if poblacion_fit[i]> mejor_gen_global[0]:
            for y in range (dimension):
                #print("Poblacion primera dimension", poblacion_inicial[i][y])
                #print("mejor gen ", mejor_gen_global[1][y])
                epsilon =(random.uniform(0,1)-0.5)*(limites[1]-limites[0])
                rij=math.sqrt((poblacion_inicial[i][y]-mejor_gen_global[1][y])**2)  
                valor =poblacion_inicial[i][y]+((Beta*math.exp(-Gamma*(rij**2)))*(mejor_gen_global[1][y]-poblacion_inicial[i][y]))+(Alpha*epsilon)
                posicion.append(valor)
            movimiento_sugerido.append(posicion)
            
            #print("Posicion sugerida ", posicion, " ", movimiento_sugerido)
            
            for g in range(dimension):
                if posicion[g]<limites[0] or posicion[g]>limites[1]:
                    posicion[g]= random.uniform(limites[0],limites[1])
            
            fit_nueva_posicion = fitness(movimiento_sugerido,funcion)

            #print("fit nueva posicion", fit_nueva_posicion)

            if fit_nueva_posicion[0] < poblacion_fit[i]:
                poblacion_inicial[i]= posicion
                poblacion_fit[i]= fit_nueva_posicion[0]



    return poblacion_inicial,poblacion_fit



funcion = '4' #1- spherical, 2- quadric, 3- ackley, 4- bohachevsky, 5- Colville, 6- Easom, 7- Griewank, 8- Hyperellipsoid, 9- Rastrigin, 10- Rosenbronk, 11- Schwefel
               #  (-100,100)  ,(-100,100), (-30,30) ,   (-50,50)  ,   (-10,10)  , (-100,100), (-600,600),     (-1,1)      , (-5.12,5.12), (-2.048,2.048), (-500,500)
limites = []
dimension = 2
poblacion = 100 #Mayor a 4
k=0
k_max =1000
ideal = 0.001
Gamma=0.01
Beta= 1
Delta = 0.97
Alpha = 1
mejor_gen_global =[]
mejor_gen_global.append(0)
mejor_gen_global.append(0)


match funcion:
    case  '1':
        limites = [-100,100]
    case '2':
        limites = [-100,100]
    case '3':
        limites = [-30,30]
    case "4":
        limites = [-50,50]
    case "5":
        limites = [-10,10]
    case "6":
        limites = [-100,100]
        ideal = -0.99
    case "7":
        limites = [-600,600]
    case "8":
        limites = [-1,1]
    case "9":
        limites = [-5.12,5.12]
    case "10":
        limites = [-2.048,2.048]
    case "11":
        limites = [-500,500]
    case _:
        limites = [-100,100]

poblacion_inicial = inicializar(poblacion,dimension,limites)
pob_fit = fitness(poblacion_inicial,funcion)
#for i in range (len(poblacion_inicial)):
#    print(poblacion_inicial[i], " ", pob_fit_inicial[i])
mejor_gen_global[0] = min(pob_fit)
index = pob_fit.index(mejor_gen_global[0])
mejor_gen_global[1] = poblacion_inicial[index]
mejor_gen_local = poblacion_inicial

grafica_global=[]

while k < k_max:
    #print("Genes globales ", mejor_gen_global)
    #print("Poblacion Inicial")
    #for g in poblacion_inicial:
    #    print(g)
    k +=1
    poblacion_inicial, poblacion_fit = fun_firefly(poblacion_inicial,pob_fit,Beta,Gamma,Alpha,limites,mejor_gen_global,funcion)
    #print("Poblacion fit", poblacion_fit)

    m_gen_global = min(poblacion_fit)

    Alpha =Alpha*Delta

    if m_gen_global < mejor_gen_global[0] :
        mejor_gen_global[0] = m_gen_global
        index = poblacion_fit.index(m_gen_global)
        mejor_gen_global[1] = poblacion_inicial[index]
        grafica_global.append(min(poblacion_fit))
    else:
        grafica_global.append(mejor_gen_global[0])
    
    #print("Mejor gen ", mejor_gen_global)
    if mejor_gen_global[0] < ideal:
        break

#print("Global ", grafica_global)

    #print("Nueva poblacion")
    #for n in poblacion_inicial:
    #    print(n)
print("Mejor gen ", mejor_gen_global)
print("Iteraciones ", k)
#print("Mejores genes ",  grafica_global)

x = np.arange(0,k,1)
plt.plot(x,grafica_global)
plt.show()


#checar 7,10,11