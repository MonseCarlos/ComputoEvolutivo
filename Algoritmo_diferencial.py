import random
import math
import Algortimo_geneticoV4 as fc
import os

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


def mutacion_dif(poblacion_inicial,limites, F_mut):
    
    poblacion_mutada =[]
    for i in range(poblacion):
        #print("Indice del gen ", i)
        genes = random.sample(range(poblacion),3)
        #print("Genes del for ", genes)
        while i in genes:
            genes = random.sample(range(poblacion),3) #si en los genes generados, esta el gen que se esta evaluando, vuelve a gener los tres genes donadores
            #print("Genes ", genes)
        x1 = genes[0]
        x2 = genes[1]
        x3 = genes[2]

        #print("x1 ",poblacion_inicial[x1], " x2 ",poblacion_inicial[x2], " x3", poblacion_inicial[x3])
        #print("X1 poblacion ", poblacion_inicial[x1,:])
        gen_mutado =[]
        for j in range(dimension):
            
            muta = poblacion_inicial[x1][j] + F_mut * (poblacion_inicial[x2][j]- poblacion_inicial[x3][j])
            #print ("Muta ", muta)
            if muta < limites[0]:
                muta= random.uniform(limites[0],limites[1])
            if muta > limites[1]:
                muta = random.uniform(limites[0],limites[1])
            gen_mutado.append(muta)
        poblacion_mutada.append(gen_mutado)

    return poblacion_mutada

def cruzamiento_binominal(poblacion_inicial, poblacion_mutada,cruza):
    poblacion_cruzada =[]

    for i in range(poblacion):
        gen_cruzado = []
        for j in range(dimension):
            n_random = random.uniform(0,1) 
            if n_random < cruza:
                gen_cruzado.append(poblacion_mutada[i][j])
            else:
                gen_cruzado.append(poblacion_inicial[i][j])
        poblacion_cruzada.append(gen_cruzado)

    return poblacion_cruzada

def cruzamiento_exponencial(poblacion_inicial, poblacion_mutada,cruza):
    poblacion_cruzada =[]
    k = random.randint(0,dimension-1)
    L = k+random.randint(1,dimension)

    if ( L) > dimension:
        L = dimension

    for j in range(poblacion):
        
        poblacion_cruzada.append(poblacion_inicial[j][:k]+poblacion_mutada[j][k:L]+poblacion_inicial[j][L::])
        
        
    return poblacion_cruzada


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


def seleccion(pobIni,pobIniFit,pobCruz,pobCruzFit):
    poblacion_Seleccion = []
    for i in range(poblacion):
        if pobCruzFit[i] < pobIniFit[i]:
            poblacion_Seleccion.append(pobCruz[i])
        else:
            poblacion_Seleccion.append(pobIni[i])
    
    return poblacion_Seleccion


funcion = '11' #1- spherical, 2- quadric, 3- ackley, 4- bohachevsky, 5- Colville, 6- Easom, 7- Griewank, 8- Hyperellipsoid, 9- Rastrigin, 10- Rosenbronk, 11- Schwefel
               #  (-100,100)  ,(-100,100), (-30,30) ,   (-50,50)  ,   (-10,10)  , (-100,100), (-600,600),     (-1,1)      , (-5.12,5.12), (-2.048,2.048), (-500,500)
limites = [-500,500]
dimension = 4
poblacion = 25 #Mayor a 4
F_mut= 0.55
cruza = 0.5


def algoritmo_diferencial():
    poblacion_inicial = inicializar(poblacion,dimension,limites)
    #for gen in poblacion_inicial:
    #    print('Poblacion Inicial',gen)
    
    for i in range(1000):
    
        #for i in range(100):
        poblacion_mutada = mutacion_dif(poblacion_inicial,limites,F_mut)
        #for gen_m in poblacion_mutada:
        #    print("Poblacion mutada ", gen_m)
        #poblacion_cruzada = cruzamiento_binominal(poblacion_inicial,poblacion_mutada,cruza)
        #for gen_c in poblacion_cruzada:
        #    print("Poblacion Cruzada: ", gen_c)
        poblacion_cruzada = cruzamiento_exponencial(poblacion_inicial,poblacion_mutada,cruza)
        #for gen_c in poblacion_cruzada:
        #    print("Poblacion Cruzada: ", gen_c)
        Pob_Ini_Fit = fitness(poblacion_inicial,funcion)
        #print('Poblacion Inicial Fit ',Pob_Ini_Fit)
        Pob_Cruz_Fit = fitness(poblacion_cruzada,funcion)
        #print('Poblacion Cruzada Fit',Pob_Cruz_Fit)
        poblacion_inicial = seleccion(poblacion_inicial,Pob_Ini_Fit,poblacion_cruzada,Pob_Cruz_Fit)
        Pob_Ini_Fit = fitness(poblacion_inicial,funcion)
    #    for gen_p in poblacion_inicial:
    #        print('Poblacion Selec:', gen_p)

    mejor_gen =[]
    mejor_gen.append(200000000)
    mejor_gen.append(200000000)
    print("POBLACION FINAL")
    for gen_f in poblacion_inicial:
        print(gen_f)
    print("EVALUACION POBLACION FINAL")
    for f_pob in Pob_Ini_Fit:
        if mejor_gen[1] > f_pob:
            mejor_gen[1]= f_pob
            gen_ganador = Pob_Ini_Fit.index(f_pob)
            mejor_gen[0] = poblacion_inicial[gen_ganador]
        print(f_pob)
    print ("Mejor gen ", mejor_gen)

algoritmo_diferencial()