import random
import Algortimo_geneticoV4 as fc
import os
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

os.system("clear")


def inicializar(poblacion,dimension,lim):
    poblacion_inicial = []
    velocidad_inicial =[]

    for i in range(poblacion):
        gen = []
        vel = []
        for y in range(dimension):
            numero = random.uniform(lim[0],lim[1])
            gen.append(numero)
            vel.append(0)
        poblacion_inicial.append(gen)
        velocidad_inicial.append(vel)

    return poblacion_inicial,velocidad_inicial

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

def velocidad (poblacion_inicial, mejor_gen_local,mejor_gen_global,c1,c2, velocidad_particula):
    velocidad_pob = []

    for i in range(poblacion):
        #print("Particula Inicial")
        #print(poblacion_inicial[i])
        xi = 0
        pi = 0
        v = 0
        vel_gen = []
        for y in range(dimension):
            xi = poblacion_inicial[i][y]
            pi = mejor_gen_local[i][y]
            v = velocidad_particula[i][y]

            vel_gen.append( v+c1*random.uniform(0,1)*(pi-xi)+c2*random.uniform(0,1)*(mejor_gen_global[1][y]-xi))
            #print("Gen")
            #print(vel_gen)
        #velocidad_pob.append = velocidad_particula[i][:]+c1#*random.uniform(0,1)#*(pi-xi)+c2*random.uniform(0,1)*((mejor_gen_global[1,:])-xi)
        velocidad_pob.append(vel_gen)
        #print("Velocidad Poblacion")
        #for g in velocidad_pob:
        #    print(g)

    return velocidad_pob

def moviendo_particulas(poblacion_inicial,velocidad_particula,lim):
    nueva_poblacion = []

    for i in range (poblacion):
        poblacion_movida = []
        for y in range (dimension):
            movimiento = poblacion_inicial[i][y]+ velocidad_particula[i][y]
            if(movimiento< lim[0]):
                movimiento = random.uniform(lim[0],lim[1])
                velocidad_particula[i][y] = 0
            if(movimiento> limites[1]):
                movimiento = random.uniform(lim[0],lim[1])
                velocidad_particula[i][y] = 0
            poblacion_movida.append(movimiento)
        nueva_poblacion.append(poblacion_movida)
        #print("Nueva poblacion")
        #print(nueva_poblacion)

    return nueva_poblacion

def fitnes_mejor(poblacion_inicial, nueva_poblacion, pob_fit_inicial,pob_fit_nueva):
    gen_local =[]
    for y in range(poblacion):
        if pob_fit_inicial[y]< pob_fit_nueva[y]:
            gen_local.append(poblacion_inicial[y])
        else:
            gen_local.append(nueva_poblacion[y])
    
    return gen_local



funcion = '11' #1- spherical, 2- quadric, 3- ackley, 4- bohachevsky, 5- Colville, 6- Easom, 7- Griewank, 8- Hyperellipsoid, 9- Rastrigin, 10- Rosenbronk, 11- Schwefel
               #  (-100,100)  ,(-100,100), (-30,30) ,   (-50,50)  ,   (-10,10)  , (-100,100), (-600,600),     (-1,1)      , (-5.12,5.12), (-2.048,2.048), (-500,500)
limites = []
dimension = 4
poblacion = 150 #Mayor a 4
c1 = 2
c2 = 2
k=0
k_max =300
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

poblacion_inicial,velocidad_particula = inicializar(poblacion,dimension,limites)
pob_fit_inicial = fitness(poblacion_inicial,funcion)
#for i in range (len(poblacion_inicial)):
#    print(poblacion_inicial[i], " ", pob_fit_inicial[i])
mejor_gen_global[0] = min(pob_fit_inicial)
index = pob_fit_inicial.index(mejor_gen_global[0])
mejor_gen_global[1] = poblacion_inicial[index]
mejor_gen_local = poblacion_inicial

grafica_global=[]

while k < k_max:
    #print("Genes globales ", mejor_gen_global)
    #print("Poblacion Inicial")
    #for g in poblacion_inicial:
    #    print(g)
    k +=1
    velocidad_particula = velocidad (poblacion_inicial, mejor_gen_local,mejor_gen_global,c1,c2, velocidad_particula)
    nueva_poblacion = moviendo_particulas(poblacion_inicial,velocidad_particula,limites)
    pob_fit_nueva = fitness(nueva_poblacion, funcion)
    m_gen_global = min(pob_fit_nueva)


    if m_gen_global < mejor_gen_global[0] :
        mejor_gen_global[0] = min(pob_fit_nueva)
        index = pob_fit_nueva.index(mejor_gen_global[0])
        mejor_gen_global[1] = nueva_poblacion[index]
        grafica_global.append(min(pob_fit_nueva))
    else:
        grafica_global.append(mejor_gen_global[0])
    

    mejor_gen_local = fitnes_mejor(poblacion_inicial, nueva_poblacion, pob_fit_inicial,pob_fit_nueva)

    poblacion_inicial = nueva_poblacion
    pob_fit_inicial = pob_fit_nueva

    #print("Nueva poblacion")
    #for n in poblacion_inicial:
    #    print(n)
print("Mejor gen ", mejor_gen_global)
#print("Mejores genes ",  grafica_global)

x = np.arange(0,k_max,1)
plt.plot(x,grafica_global)
plt.show()
