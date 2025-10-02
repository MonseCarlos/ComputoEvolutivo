import random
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

def fitness (poblacion_calcular):
    poblacion_fit =[]
    demanda = 6000
    costo = 300
    envio= 98000
    almacenamiento = .32
    costo_almacen = almacenamiento*costo

    for i in range(poblacion):
        for y in range(dimension):
            poblacion_fit.append(demanda*costo+ demanda/poblacion_calcular[i][y]*envio+poblacion_calcular[i][y]/2*costo_almacen)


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




limites = [1750,4000]
dimension = 1
poblacion = 5 #Mayor a 4
c1 = 2
c2 = 2
k=0
k_max =150
mejor_gen_global =[]
mejor_gen_global.append(0)
mejor_gen_global.append(0)


poblacion_inicial,velocidad_particula = inicializar(poblacion,dimension,limites)
pob_fit_inicial = fitness(poblacion_inicial)
#for i in range (len(poblacion_inicial)):
#    print(poblacion_inicial[i], " ", pob_fit_inicial[i])
mejor_gen_global[0] = min(pob_fit_inicial)
index = pob_fit_inicial.index(mejor_gen_global[0])
mejor_gen_global[1] = poblacion_inicial[index]
mejor_gen_local = poblacion_inicial

grafica_global=[]

ejex = poblacion_inicial
ejey = pob_fit_inicial

while k < k_max:
    #print("Genes globales ", mejor_gen_global)
    #print("Poblacion Inicial")
    #for g in poblacion_inicial:
    #    print(g)
    
    
    k +=1
    velocidad_particula = velocidad (poblacion_inicial, mejor_gen_local,mejor_gen_global,c1,c2, velocidad_particula)
    nueva_poblacion = moviendo_particulas(poblacion_inicial,velocidad_particula,limites)
    pob_fit_nueva = fitness(nueva_poblacion)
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

    plt.plot(ejex,ejey)

    plt.plot(poblacion_inicial,pob_fit_inicial,marker='o',color='tab:purple')
    plt.plot(mejor_gen_global[1],mejor_gen_global[0],marker='x', color='tab:green')
    plt.pause(0.3)
    plt.close    

    #print("Nueva poblacion")
    #for n in poblacion_inicial:
    #    print(n)
print("Cantidad de compra ", mejor_gen_global[1], " con un costo de: ", mejor_gen_global[0])
#print("Mejores genes ",  grafica_global)
