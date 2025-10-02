import random
import math
import os
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import networkx as nx

os.system("clear")

def inicializar_pesos(nodos):
    grafo = np.array([[0, 1, 3, 0, 0, 0,0],
        [1, 0, 0, 2, 1, 0,0],
        [3, 0, 0, 0, 4, 2,5],
        [0, 2, 0, 0, 0, 3,0],
        [0, 1, 4, 0, 0, 7,2],
        [0, 0, 2, 3, 7, 0,1],
        [0, 0, 5, 0, 2, 1,0]])
    feromonas =np.zeros((nodos,nodos))

    for i in range(nodos):
        for y in range(nodos):
            if(grafo[i][y]>0):
                feromonas[i][y] = round(random.uniform(0,0.5),2)

    return grafo, feromonas


hormigas = 5
origen = 0
destino = 6
k=0
k_max =100
alpha = 1
Q = 1
evaporacion = 0.05
total_nodos = 7


grafo, feromonas = inicializar_pesos(total_nodos)
for a in range(k_max):
    rutas = []
    for b in range (hormigas):
        nodoActual = origen
        ruta = [origen] #se inicializa al nodo origen
        count = 0 # por si se queda una hormiga atrapada en el mismo nodo
        while nodoActual != destino: #continua hasta que el origen sea igual al destino
            count =+1
            caminos= np.array([]) #posibles caminos de la hormiga
            hormiga_feromona = [] 
            sumFero = np.sum(feromonas[nodoActual,:]) 
            ruta_probable = np.round((feromonas[nodoActual,:]**alpha)/(sumFero**alpha),4) 
            for i in range(total_nodos): 
                if ruta_probable[i] > 0: #valida que el nodo tenga una conexion
                    hormiga_feromona.append(np.array([ruta_probable[i],i]))
            caminos = np.array(hormiga_feromona) 
            indiceOrden = np.argsort(caminos[:,0]) 
            posiblesOrden = caminos[indiceOrden] 
            valida = len(posiblesOrden) 
            r = round(random.uniform(0,1),2)
            suma = 0 
            for i in range(valida): 
                suma += posiblesOrden[i,0] 
                if suma >= r: 
                    break 
            indice = i 
            nodoActual = int(posiblesOrden[indice,1]) 
            if nodoActual in ruta: 
                nodoActual = nodoActual 
            else: 
                ruta.append(nodoActual) 
            tam = len(ruta)
            costo = 0 
            for j in range(tam-1):
                costo += grafo[ruta[j],ruta[j+1]]
            if count >= 7: 
                count=0 
                ruta = [origen] 
                nodoActual = origen 
        rutas.append([ruta,costo]) 
    feromonas = feromonas*(Q- evaporacion) 
    for i in range(hormigas):
        l = len(rutas[i][0]) 
        for j in range(l-1): 
            feromonas[rutas[i][0][j],rutas[i][0][j+1]] += round(Q/(rutas[i][1]),4) 


rutaFinal = [origen] 
nodo = origen 
while nodo != destino: 
    ind = np.argmax(feromonas[nodo]) 
    rutaFinal.append(ind) 
    nodo = ind 

tam = len(rutaFinal)
costo = 0
for j in range(tam-1): 
    costo += grafo[rutaFinal[j],rutaFinal[j+1]] 

print("Ruta Final ", rutaFinal )

G = nx.Graph()

nodos =[0,1,2,3,4,5,6]
G.add_nodes_from(nodos)


aristas =[(0,1,{'weight':1}),
          (0,2,{'weight':3}),
          (1,3,{'weight':2}),
          (1,4,{'weight':1}),
          (2,4,{'weight':4}),
          (2,5,{'weight':2}),
          (2,6,{'weight':5}),
          (3,5,{'weight':3}),
          (4,5,{'weight':7}),
          (4,6,{'weight':2}),
          (5,6,{'weight':1})]

G.add_edges_from(aristas)
pos=nx.spring_layout(G, seed=16)

# Dibujar el grafo con pesos
nx.draw(G, pos, with_labels=True)
edge_labels = {(u, v): d['weight'] for (u, v, d) in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, label_pos=0.5, font_size=8)

listaV = []
for i in range(len(rutaFinal)-1):
    viaje = (rutaFinal[i], rutaFinal[i+1])
    listaV.append(viaje)
print('Viaje por nodos:',listaV)
most_traveled_edges= listaV
nx.draw_networkx_edges(G, pos, edgelist=most_traveled_edges, edge_color='r', width=2)


# Mostrar el gráfico
plt.show()
