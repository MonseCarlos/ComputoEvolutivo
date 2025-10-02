import random
import math
import os 
import numpy as np

os.system("clear")

def inicializar(cantidad_numeros,dimension):
    num_maximo = 2**n_bits-1
    numeros = []
    numeros_binarios =[]
    for i in range(cantidad_numeros):
        gen =''
        #print(numero_decimal
        for y in range(dimension):
            numero_decimal=random.randint(0,num_maximo)

            numeros.append(numero_decimal)
            numero_binario=[]
            while numero_decimal != 0: 
                numero_binario.insert(0, numero_decimal%2) 
                numero_decimal //=2
            gen += (''.join(str(e) for e in numero_binario)).zfill(n_bits)            
        numeros_binarios.append(gen)
        #print (numeros_binarios)
    return numeros_binarios

def binario_a_decimal(numero_binario):
    numero_decimal = 0
    posicion = len(numero_binario)-1
    for digito_str in numero_binario:
        digito = int(digito_str)
        numero_decimal += digito * 2 ** posicion
        posicion -=1
        
    return numero_decimal

def evaluar_algoritmo(lim_inf,lim_sup,poblacion,dimension,funcionobjetivo):
    
    valor_div = 2**n_bits-1
    indice_gen=0
    funciony=[]
    code = []
    for y in range(len(poblacion)):
        indice_gen=0
        elemento = poblacion[y]
        funcion=[]
        for i in range(dimension):
            gen = elemento[indice_gen:indice_gen+(n_bits)] 
            #print(elemento[indice_gen:indice_gen+(n_bits)] )
            indice_gen += n_bits
            num_decimales = binario_a_decimal(gen)
            #print("Numero ", num_decimales)
            #funcionx = round(lim_inf +(((lim_sup-lim_inf)/valor_div)*num_decimales),3)
            funcion.append(round(lim_inf +(((lim_sup-lim_inf)/valor_div)*num_decimales),3))
            
            #funciony += funcionobjetivo(funcionx)
        code.append(funcion)
    #print("Code ", code)

    match funcionobjetivo:
        case "1":
            funciony=funcionobjetivo_spherical(code)
        case "2":
            funciony=funcion_quadric(code)
        case "3":
            funciony=funcion_ackley(code)
        case "4":
            funciony=funcion_bohachevsky(code)
        case "5":
            funciony=funcion_Colville(code)
        case "6":
            funciony = funcion_Easom(code)
        case "7":
            funciony= funcion_Griewank(code)
        case "8":
            funciony=funcion_Hyperellipsoid(code)
        case "9":
            funciony=funcion_Rastrigin(code)
        case "10":
            funciony=funcion_Rosenbronk(code)
        case "11":
            funciony= funcion_Schwefel(code)
        case _:
            funciony=funcionobjetivo_spherical(code)

    #funciony =funcion_Hyperellipsoid(code)
        
    return funciony,code

def funcionobjetivo_spherical(code):
    #print("***** FUNCION SPHERICA ********")
    funciony=[]
    for g in code:
        suma = 0
        for y in g:
            suma += round(y**2,3) 
        funciony.append(suma)
    #print("Funcion :", funciony)
    return funciony

def funcion_quadric(code):
    #print("***** FUNCION QUADRIC ********")
    funciony=[]
    for g in code:
        suma = 0
        for y in g:
            suma += y
        funciony.append(round(suma**2,3))
    #print("Funcion :", funciony) 
    return funciony

def funcion_ackley(code):
    #print("***** FUNCION ACKLEY ********")
    funciony=[]
    for g in code:
        funcion = 0
        suma1=0
        suma2=0
        for y in g:
            suma1 +=y**2
            suma2 += math.cos(2*math.pi*y)
        
        #print(suma1)
        #print(suma2)    
        funcion= (-20* math.exp(-0.2*math.sqrt((1/2)*suma1)))-(math.exp((1/2)*suma2))+20+ math.exp(1)
        funciony.append(funcion)
    
    #print(funciony)
    return funciony

def funcion_bohachevsky(code):
    #print("***** FUNCION BOHACHEVSKY ********")
    funciony =[]
    for g in code:
        #print(g)
        funcion = (g[0]**2) + (2*(g[1]**2))- (0.3*math.cos(3*math.pi*g[0]))-(.4*math.cos(4*math.pi*g[1]))+0.7
        funciony.append(funcion)
    #print(funciony)
    return funciony

def funcion_Colville(code):
    #print("***** FUNCION COLVILLE ********")
    funciony= []
    for g in code:
        funcion = 100*(g[1]- (g[0]**2)) + ((1-g[0])**2) + (90*((g[2]-(g[3]**2))**2)) +((1-g[2])**2)+ (10.1*(((g[1]-1)**2)+(g[3]-1)**2))+ (19.8*(g[1]-1)*(g[3]-1))
        funciony.append(funcion)
    #print(funciony)
    return funciony

def funcion_Easom(code):
    #print("***** FUNCION EASOM ********")
    funciony=[]
    for g in code:
        funcion =- math.cos(g[0])*math.cos(g[1])*math.exp(-(g[0]-math.pi)**2 - (g[1]-math.pi)**2)
        funciony.append(funcion)
    #print(funciony)

    return funciony

def funcion_Griewank(code):
    #print("***** FUNCION GRIEWANK ********")
    funciony=[]

    for g in code:
        suma=0
        multip=0
        for x in g:
            suma += x**2
            multip *=math.cos(x/math.sqrt(len(g)))
        funcion = (suma/4000)-multip + 1
        funciony.append(funcion)
    #print(funciony)

    return funciony

def funcion_Hyperellipsoid(code):
    #print("***** FUNCION HYPERELLIPSOID ********")
    funciony=[]
    for g in code:
        funcion=0
        for x in g:
            funcion +=(len(g)**2)*(x**2)
        funciony.append(funcion)
    #print(funciony)

    return funciony

def funcion_Rastrigin(code):
    #print("***** FUNCION RASTRIGIN ********")
    funciony=[]
    for g in code:
        suma = 0
        funcion=0
        for x in g:
            funcion+=x**2-10*(math.cos(2*math.pi*x))+10
        funciony.append(funcion)
    #print(funciony)

    return funciony

def funcion_Rosenbronk(code):
    #print("***** FUNCION ROSENBRONK ********")
    funciony=[]
    for g in code:
        funcion =0
        suma = 0
        for x in range(len(g)-1):
            funcion = 100*((g[x+1]-(g[x]**2))**2) + ((1-(g[x])**2))
            suma +=funcion
        funciony.append(suma)
    #print(funciony)

    return funciony
            
def funcion_Schwefel(code):
    #print("***** FUNCION SCHWEFEL ********")
    funciony=[]
    for g in code:
        funcion =0
        suma = 0
        for x in g:
            suma += x*math.sin(math.sqrt(np.absolute(x)))
        funcion = 418.9828*dimension-suma
        funciony.append(funcion)
    #print(funciony)

    return funciony

def cruzamiento_un_punto(genes):
    tamaño_gen = str(n_bits*dimension)
    #print("Tamaño gen ", tamaño_gen)
    cromozoma = random.randint(1,len(tamaño_gen))
    #print (cromozoma)
    total_genes = len(genes)-1
    genes_hijos =[]
    while total_genes >= 0 :
        cruza = random.uniform(0,2) 
        gen_padre = genes[total_genes-1]
        gen_madre = genes[total_genes]
        #print("gen_padre ", gen_padre)
        #print("gen madre ",gen_madre)
        if(cruza > r_cross):
            #print("se cruza")
            #print(gen_padre[:cromozoma])
            #print(gen_madre[cromozoma::])
            h1 =gen_padre[:cromozoma] + gen_madre[cromozoma::]
            h2 =gen_madre[:cromozoma] + gen_padre[cromozoma::]
            genes_hijos.insert(0,h2)
            genes_hijos.insert(0,h1)
        else:
            genes_hijos.insert(0,gen_madre)
            genes_hijos.insert(0,gen_padre)
        
        #print(genes_hijos)
        total_genes -= 2

    return genes_hijos

def cruzamiento_dos_puntos(poblacion):
    #print("Cruzamiento dos puntos")
    #print (cromozoma)
    genes_hijo=[]
    indice = 0
    while indice < len(poblacion):
        cruza = random.uniform(0,1)
        gen_padre = poblacion[indice]
        gen_madre = poblacion[indice+1]
        indice +=2
        punto1 = random.randint(1,(n_bits*dimension)-2)
        punto2 = random.randint(punto1+1,(n_bits*dimension)-1)
        #print("Punto 1 ", punto1)
        #print("punto 2 ", punto2)
        if cruza < r_cross:
            #print("Hijo 1: ",gen_padre[:punto1]+gen_madre[punto1:punto2]+gen_padre[punto2::])
            #print("Hijo 2: ",gen_madre[:punto1]+gen_padre[punto1:punto2]+gen_madre[punto2::])
            h1 = gen_padre[:punto1]+gen_madre[punto1:punto2]+gen_padre[punto2::]
            h2 = gen_madre[:punto1]+gen_padre[punto1:punto2]+gen_madre[punto2::]
            genes_hijo.append(h1)
            genes_hijo.append(h2)
        else:
            genes_hijo.append(gen_padre)
            genes_hijo.append(gen_madre)
        
    return genes_hijo


def cruzamiento_uniforme(poblacion):
    #print("Cruzamiento uniforme")
    nuevos_genes =[]
    indice = 0
    while indice < len(poblacion)-1:
        h1 = ''
        h2 =''
        gen_padre = poblacion[indice]
        gen_madre = poblacion[indice+1]
        indice +=2
        #print("Gen Padre ", gen_padre)
        #print("Gen madre: ", gen_madre)
        for g in range(len(gen_padre)):
            cruza = random.uniform(0,1)
            if cruza < r_cross:
               # print("Cruza")
                h1 += gen_madre[g]
                h2 += gen_padre[g]
            else:
                h1 += gen_padre[g]
                h2 += gen_madre[g]
            
            #print("Hijo1 ", h1)
            #print("Hijo2 ", h2)

        nuevos_genes.append(h1)
        nuevos_genes.append(h2)
    return nuevos_genes


def mutacion_aleatoria(genes):
    nuevos_genes =[]
    for gen in range(len(genes)):
        nuevo_gen = ''
        for g in genes[gen]:
            #print("byte ", gen_a_mutar[g])
            muta = random.uniform(0,1)
            #print (muta)
            #print (gen[g])
            if(muta < r_mut):
                #print("muta")
                if(g == '0'):
                    nuevo_gen += '1'
                else:
                    nuevo_gen += '0'
            else:
                nuevo_gen +=g
           
        #print(nuevo_gen)
        nuevos_genes.append(nuevo_gen)
    
    return nuevos_genes

def mutacion_orden(genes):
    #print("Mutacion en Orden")
    nuevos_genes = []
    for g in genes:
        nuevo_gen= ''
        gen =''
        muta = random.uniform(0,1)
        punto1 = random.randint(0,((n_bits*dimension)-2))
        #print("Punto 1: ", punto1)
        punto2 = random.randint(punto1+1,((n_bits*dimension)-1))
        
        #print("Punto 2: ", punto2)
        #print("Gen: ",g)
        gen = g[:punto1]
        #print("Gen cortado ", gen)
        while punto1 < punto2:
            #print("Dentro del ciclo")
            if(muta < r_mut):
                #print("muta")
                if(g[punto1] == '0'):
                    nuevo_gen += '1'
                else:
                    nuevo_gen += '0'
            else:
                nuevo_gen +=g[punto1]
            punto1 +=1
        gen += nuevo_gen+g[punto2::]
       # print(gen)
        nuevos_genes.append(gen)
    return nuevos_genes


def seleccion_torneo(genes,funcion_objetivo):
    nuevos_genes =[]
    k = 3
    #valor = 2**n_bits-1
    indice= 0
    puntuacion,codificacion =evaluar_algoritmo(limite_inf,limite_sup,genes,dimension,funcion_objetivo)
    while len(nuevos_genes)< len(genes):
        valor = 2**n_bits-1
        #print("inicia nuevamente")
        for i in range(k):
            #print(k)
            gen =random.randint(0,len(genes)-1)
            #print(genes[gen])
            valor_evaluar = puntuacion[gen]
            if valor > valor_evaluar:
                valor = valor_evaluar
                indice = gen
                if valor < mejor_gen[1] :
                    mejor_gen[0] = genes[gen]#gen
                    mejor_gen[1] = valor #puntuacion
                    mejor_gen[2] = codificacion[gen] #codificaacion
                    mejor_gen[3] = 1 #cantidad de iteraciones
                else:
                    mejor_gen[3] +=1 #cantidad de iteraciones
                #print("Valor: ", valor, " indice: ", gen);
        nuevos_genes.append(genes[indice])
    return nuevos_genes

def seleccion_proporcional(poblacion,funcion_objetivo):
    
    puntuacion_maxima = 0
    puntuaciones=[]
    codificicar=[]
    puntuaciones,codificicar = evaluar_algoritmo(limite_inf,limite_sup,poblacion,dimension,funcion_objetivo)
    for g in puntuaciones:
        if(g > puntuacion_maxima):
            puntuacion_maxima = g
        #puntuaciones.append(puntuacion)
    #print("Puntuaciones ", puntuaciones)
    #print("Puntuacion Maxima ", puntuacion_maxima)  
    fsXi = []
    sumafXi = 0
    for y in puntuaciones:
        fsXi.append(puntuacion_maxima - y)
        #print("fsXi ", fsXi, y)
        sumafXi += (puntuacion_maxima-y)
        #print("SumaFx1: ", sumafXi)
    qXi =[]
    for x in range(len(fsXi)):
        try:
            valor = round(fsXi[x]/sumafXi,3)
            qXi.append([x,valor])
        except ZeroDivisionError:
            qXi.append([x,0])
    
    ordenados = sorted(qXi,key=lambda q : q[1])

    #print(fsXi)
    #print("Suma de fsXI ", sumafXi)
    #print("QXi ", qXi)
    #print("QXi ordenados ", ordenados)
    
    nueva_generacion,indice =calculo_seleccion(poblacion,ordenados)
   
    if puntuaciones[indice] < mejor_gen[1] or puntuaciones[indice] == 0.0:
        mejor_gen[0]= poblacion[indice]
        mejor_gen[1]= puntuaciones[indice]
        mejor_gen[2]=codificicar[indice]
    
        
    return nueva_generacion

def seleccion_ranking(poblacion,funcion_objetivo):
    puntuacion,codificar =evaluar_algoritmo(limite_inf,limite_sup,poblacion,dimension,funcion_objetivo)
    puntuaciones =[]
    for g in range(len(puntuacion)):
        puntuaciones.append([g,puntuacion[g]])
    #print(puntuaciones)
    sum_ranking = ((len(poblacion)+1)*len(poblacion))/2

    #print("Suma ranking ",sum_ranking)

    ordenados = sorted(puntuaciones,key=lambda q : q[1],reverse=True)
    #print("Ordenados ",ordenados)
    ranking = []
    for r in range(len(ordenados)):
        gen = ordenados[r]
        ranking.append([gen[0],round(((r+1)/sum_ranking),3)])
    #print("Ranking ", ranking)

    nueva_genaracion, indice = calculo_seleccion(poblacion,ranking)
    #print ("Indice ", indice)
    if puntuaciones[indice][1] < mejor_gen[1]:
        mejor_gen[0]= poblacion[indice]
        mejor_gen[1]= puntuaciones[indice][1]
        mejor_gen[2]= codificar[indice]
    
    return nueva_genaracion

def seleccion_aleatoria(poblacion,funcion_objetivo):
    nueva_poblacion=[]
    puntuaciones=[]
    #for g in poblacion:
    puntuaciones,codificicar = evaluar_algoritmo(limite_inf,limite_sup,poblacion,dimension,funcion_objetivo)
     #   puntuaciones.append(puntuacion)

    for g in range(len(poblacion)):
        r = random.randint(0,len(poblacion)-1)
        nueva_poblacion.append(poblacion[r])
        if puntuaciones[r] < mejor_gen[1]:
            mejor_gen[0]= poblacion[r]
            mejor_gen[1]= puntuaciones[r]
            mejor_gen[2]= codificicar[r]
    return nueva_poblacion


def calculo_seleccion (poblacion,ordenados):
    poblacion_ganadora =[]
    indice = 0
    for gen in range(len(poblacion)):
        sum_puntuacion = 0
        r =random.uniform(0,1)
        #r=.25
        #print("Valor de r ", r)
        for q in ordenados:
            #print(q)
            sum_puntuacion +=q[1]
            #print("Sum_puntuacion ", sum_puntuacion)
            if sum_puntuacion > r:
                poblacion_ganadora.append(poblacion[q[0]])
                indice = q[0]
                break
    return poblacion_ganadora, indice    
            

n_bits = 16
r_mut = 0.25
r_cross = 0.9
mejor_gen = []
mejor_gen.append(2000000000)
mejor_gen.append(2000000000)
mejor_gen.append(2000000000)
mejor_gen.append(0)
dimension = 4
funcion_objetivo = '11' #1- spherical, 2- quadric, 3- ackley, 4- bohachevsky, 5- Colville, 6- Easom, 7- Griewank, 8- Hyperellipsoid, 9- Rastrigin, 10- Rosenbronk, 11- Schwefel
                       #  (-100,100)  ,(-100,100), (-30,30) ,   (-50,50)  ,   (-10,10)  , (-100,100), (-600,600),     (-1,1)      , (-5.12,5.12), (-2.048,2.048), (-500,500)
limite_inf = -500
limite_sup = 500
poblacion = 30
tipo_seleccion = '1' # 1- Torneo, 2- Aleatoria, 3- Ranking, 4- Proporcional
tipo_cruzamiento ='3' # 1- Uniforme, 2- Dos puntos, 3- Un punto
tipo_mutacion='1' # 1- Orden, 2- Aleatoria

def algoritmo_genetico():
    poblacion_inicial = inicializar(poblacion,dimension)
    seleccion_genes=[]
    nueva_poblacion=[]
    for i in range(4000):
        #print(evaluar_algoritmo(limite_inf,limite_sup,poblacion_inicial,dimension,funcion_objetivo))

        match tipo_seleccion:
            case "1":
                seleccion_genes = seleccion_torneo(poblacion_inicial,funcion_objetivo)
            case "2":
                seleccion_genes = seleccion_aleatoria(poblacion_inicial,funcion_objetivo)
            case "3":
                seleccion_genes = seleccion_ranking(poblacion_inicial,funcion_objetivo)
            case "4":
                seleccion_genes = seleccion_proporcional(poblacion_inicial, funcion_objetivo)
            case _:
                seleccion_genes = seleccion_torneo(poblacion_inicial,funcion_objetivo)
        
        match tipo_cruzamiento:
            case "1":
                nueva_poblacion = cruzamiento_uniforme(seleccion_genes)
            case "2":
                nueva_poblacion = cruzamiento_dos_puntos(seleccion_genes)
            case "3":
                nueva_poblacion = cruzamiento_un_punto(seleccion_genes)
            case _:
                nueva_poblacion = cruzamiento_uniforme(seleccion_genes)
        
        match tipo_mutacion:
            case "1":
                poblacion_inicial =mutacion_orden(nueva_poblacion)
            case "2":
                poblacion_inicial = mutacion_aleatoria (nueva_poblacion)
            case _:
                poblacion_inicial = mutacion_orden(nueva_poblacion)
        
        mejor_gen[3]= i
    
        if mejor_gen[1] <= 0.000001:
            break

    print("")
    print("Mejor gen: ", mejor_gen[0], " ", mejor_gen[1], " ", mejor_gen[2], " ", mejor_gen[3])


algoritmo_genetico()


