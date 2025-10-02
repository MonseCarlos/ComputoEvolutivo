import random
n_bits = 4
r_mut = 0.25
r_cross = 0.9
mejor_gen = []
mejor_gen.append(2**n_bits)
mejor_gen.append(2**n_bits)
mejor_gen.append(2**n_bits)
mejor_gen.append(0)
dimension = 4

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

def evaluar_algoritmo(lim_inf,lim_sup,poblacion,dimension):
    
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

    funciony=funcionobjetivo(code)
    #print("Code ", code)
    return funciony,code

def funcionobjetivo(code):
    funciony=[]
    for g in code:
        suma = 0
        for y in g:
            suma += round(y**2,3) 
        funciony.append(suma)
    #print("Funcion :", funciony)
    return funciony

def cruzar(genes):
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

def seleccion(genes):
    nuevos_genes =[]
    k = 3
    #valor = 2**n_bits-1
    indice= 0
    puntuacion,codificacion =evaluar_algoritmo(-1,1,genes,dimension)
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

def mutar(genes):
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


def algoritmo_genetico() :
    poblacion_inicial = inicializar (6,dimension)
    #poblacion_inicial=['00000000', '00001110', '00110010', '01000110', '11001000', '11111111']
    print("Poblacion inicial: ",poblacion_inicial)
    #for g in range(len(poblacion_inicial)):
    print(evaluar_algoritmo(-1,1,poblacion_inicial,dimension))
    
    seleccion_genes = seleccion(poblacion_inicial)
    print("Seleccion: " ,seleccion_genes)
    nueva_poblacion= cruzar(seleccion_genes)
    print("Cruzamiento: ",nueva_poblacion)
    nuevos_genes_re = mutar(nueva_poblacion)
    print("Mutación: ",nuevos_genes_re)
    print("Evaluacion nueva poblacion")
    for g in range(len(nuevos_genes_re)):
        print(evaluar_algoritmo(-1,1,nuevos_genes_re[g],dimension))

    print("Mejor gen: ", mejor_gen[0], " ", mejor_gen[1], " ", mejor_gen[2], " ", mejor_gen[3])


algoritmo_genetico()

