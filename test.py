# Optimizacion mediante Colonia de Hotmigas
#╔═══════════════════════════════════════╗
#║      Plascencia López Josué Adair     ║
#╚═══════════════════════════════════════╝

# Importación de métodos a utilizar

import matplotlib.pyplot as plt
import networkx as nx
import os
import random
import numpy as np

os.system("cls") # Limpia la pantalla antes de cara ejecución

# Diccionario de Nodos
NodosNum = {'A':0, 'B':1, 'C':2, 'D':3, 'E':4, 'F':5, 'G':6}
NodosLet = {0:'A', 1:'B', 2:'C', 3:'D', 4:'E', 5:'F', 6:'G'}

# Declaración de la Matriz de pesos (distancia/costo entre nodos)
pesosM = np.array([[0,2,3,4,0,0,0], #Nodo A
                 [2,0,0,3,5,0,0],   #Nodo B
                 [3,0,0,3,0,8,0],   #Nodo C
                 [4,3,3,0,1,2,7],   #Nodo D
                 [0,5,0,1,0,0,3],   #Nodo E
                 [0,0,8,2,0,0,1],   #Nodo F
                 [0,0,0,7,3,1,0]])  #Nodo G

mascara = np.where(pesosM > 0,1,0)

# Declaración e inicialización de la Matriz de feromona con valores pequeños
#np.random.seed(123) #Para pruebas
feromonaM = np.round(np.random.rand(7,7),4) * mascara
#feromonaM = np.ones((7,7))*0.1*mascara

hormigas = 100 # Cantidad de hormigas a utilizar
origen = 'A' #Nodo Origen
destino = 'G' #Nodo destino
alpha = 1 #Constante de amplificación de la influencia de la feronomona
nodoInicial = NodosNum[origen] #Se determina numéricamente el nodo origen
destinoFinal = NodosNum[destino] #Se determina numéricamente el nodo de destino
p = 0.8 #Coeficiente de evaporación
Q = 1 #Constante de feromona
iter = 200 #Iteraciones

print('Feromona Origina:\n',feromonaM)
for g in range(iter):
    Hormiguero = []
    for k in range(hormigas):
        ciudadAct = nodoInicial #Se inicializa la ciudad actual como el nodo inicial
        pijK = [ciudadAct] #Se agrega al recorrido el nodo incial(origen)
        count = 0 #Contador auxiliar, servira en caso de que una hormiga se atore regrese al inicio
        while ciudadAct != destinoFinal: # Ciclo para encontrar un camino de Origen a Destino
            count += 1 #Se agrega uno al contador
            posibles= np.array([]) #Se inicializa vacío un vector de los posibles movimiento de la hormiga
            feroNodo = [] #Se inicializa una lista vacia para agregar la feromona del nodo potencial a visitar
            sumTau = np.sum(feromonaM[ciudadAct,:]) #Se Obtiene la suma total de la feromona para obtener las probabilidades
            pij = np.round((feromonaM[ciudadAct,:]**alpha)/(sumTau**alpha),4) #Se determinan las probabilidades del camino a tomar
            for i in range(7): #Bucle para revisar los 7 nodos
                if pij[i] > 0: #Condición que solo permite la revisión de los nodos posibles (no cero)
                    feroNodo.append(np.array([pij[i],i])) #Si el viaje al nodo es posible se agrega a la lista su probabilidad y el índice del nodo
            posibles = np.array(feroNodo) #luego de armar la lista se agregan como un arreglo
            indiceOrden = np.argsort(posibles[:,0]) #Se obtienen los índices ordenados segun su probabilidad
            posiblesOrden = posibles[indiceOrden] #Se arma un arreglo con los nodos ordenados según su probabilidad
            revisa = len(posiblesOrden) #Se obtiene el tamaño del arreglo
            ale = round(random.random(),4) #Se tira un valor aleatorio para elegir el siguiente nodo con el acumulado
            acumula = 0 #Se inicializa en cero la suma de probabilidad acumulada
            for i in range(revisa): #En un ciclo se recorrera las probabilidades hasta encontrar una que se ajute al valor aleatorio
                acumula += posiblesOrden[i,0] #se suma el acumulado
                if acumula >= ale: #Se revisa si cumple la condición
                    break #En caso de cumplir se rompe el ciclo
            indice = i #Se obtiene el indice al que llego la condicion
            ciudadAnt = ciudadAct #Se guarda la ciudad actual antes del cambio de nodo 
            ciudadAct = int(posiblesOrden[indice,1]) #Se actualiza el nodo actual segun el índice que se obtuvo
            if ciudadAct in pijK: #Se revisa si la ciudad determinada ya fue visitada
                ciudadAct = ciudadAnt # En caso de ya estar visitada el cambio de nodo se revierte
            else: #En caso de aun no ser visitada  
                pijK.append(ciudadAct) #El cambio se mantiene y se agrega el nodo a visitados
            tam = len(pijK)
            Lk = 0 #Longitud de la trayectoria construida por la hormiga K
            for j in range(tam-1):
                Lk += pesosM[pijK[j],pijK[j+1]]
            if count >= 10: #En caso de la hormiga llegue a un camino bloqueado (ya los nodos posibles están visitados) se verifica hasta n intentos
                count=0 #Si intenta el maximo el contador regresa a cero
                pijK = [nodoInicial] #La hormiga es regresada al nodo inicial para que haga un nuevo intento
                ciudadAct = nodoInicial #La ciudad actual es regresada al nodo inicial para el nuevo intento
        Hormiguero.append([pijK,Lk]) #En la lista se agregan los caminos y pesos encontrados de cada hormiga
    feromonaM = feromonaM*(1-p) #Se hace la evaporación de la feromona de todos los camínos
    for i in range(hormigas): #Con este ciclo se revisara que camino siguio cada hormiga
        l = len(Hormiguero[i][0]) #Se revisa el tamaño del camino seguido
        for j in range(l-1): #Se recorre por pares cada arista
            feromonaM[Hormiguero[i][0][j],Hormiguero[i][0][j+1]] += round(Q/(Hormiguero[i][1]),4) #Se actualiza la intensidad de la feromona

# Construir la mejor respuesta encontrada por el Hormiguero
Fx = [nodoInicial] #Se crea la lista final y se agrega el Origen
nodo = nodoInicial #La variable nodo servirá para moverse en la matriz
while nodo != destinoFinal: #El ciclo se ejecuta mientras el nodo actual no sea el destino final
    ind = np.argmax(feromonaM[nodo]) #De cada nodo se obtiene la arista con el mayor valor(más recorrido)
    Fx.append(ind) #Se agrega al recorrido el nodo encontrado
    nodo = ind #Nodo adquiere el valor del indice para recorrerse a ese nodo y buscar la siguiente conexión

# Obtener el costo final de la respuesta encontrada
tam = len(Fx) #Se obtiene el tamaño de la respuesta encontrada por el Hormiguero
Lk = 0 #Longitud de la trayectoria construida por la hormiga K
for j in range(tam-1): #Ciclo para recorrer por pares las aristas
    Lk += pesosM[Fx[j],Fx[j+1]] #Se va sumando el costo de la arista transitada

# Impresión en pantalla de parámetro y resultados del algoritmo
print('Parametros usado con el algoritmo ACO.')
print('Nodos totales:', len(NodosNum))
print('Nodo de Origen:',origen)
print('Destino Final:',destino)
print('Total de iteraciones:',iter)
print('Respuesta Encontrada por el algoritmo ACO.')
print('Mejor respuesta encontrada:',Fx)
print('Traducción de la respuesta encontrada:',[NodosLet[num] for num in Fx])
print('Valor final del camino encontrado:',Lk)

# Para la grafica
# Crear un grafo vacío
G = nx.Graph()

# Agregar nodos al grafo
nodos = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
G.add_nodes_from(nodos)

# Agregar aristas al grafo con pesos
aristas = [('A', 'B', {'weight': 2}), 
         ('A', 'C', {'weight': 3}), 
         ('A', 'D', {'weight': 4}), 
         ('B', 'D', {'weight': 3}), 
         ('B', 'E', {'weight': 5}), 
         ('C', 'D', {'weight': 3}), 
         ('C', 'F', {'weight': 8}), 
         ('D', 'E', {'weight': 1}),
         ('D', 'F', {'weight': 2}),
         ('D', 'G', {'weight': 7}),
         ('E', 'G', {'weight': 3}),    
         ('F', 'G', {'weight': 1})]

G.add_edges_from(aristas)

# Fijar la posición de los nodos
pos = nx.spring_layout(G, seed=16) 

# Dibujar el grafo con pesos
nx.draw(G, pos, with_labels=True)
edge_labels = {(u, v): d['weight'] for (u, v, d) in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, label_pos=0.5, font_size=8)

# Generar el mejor recorrido encontrado
A = [NodosLet[num] for num in Fx] #Con el diccionario se intercambia el recorrido numérico por letras
aLen = len(A) #Se obtiene la longitud de la lista encontrada
listaV = [] #Se genera una lista vacía
for i in range(aLen-1): #Se recorre la lista hasta un valor antes del ultimo se requieren parejas de nodos
    viajes = (A[i],A[i+1]) #Se generan las "parejas" de nodos visitados
    listaV.append(viajes) #La pareja generada se agraga a la lista
print('Viaje por nodos:',listaV) #Se imprime el viaje por nodos encontrado como el mejor


# Marcar las aristas más recorridas con ACO
most_traveled_edges = listaV
nx.draw_networkx_edges(G, pos, edgelist=most_traveled_edges, edge_color='r', width=2)


# Mostrar el gráfico
plt.show()

