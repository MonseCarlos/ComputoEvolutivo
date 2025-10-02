import random

# Definir el grafo de 6 nodos
grafo = [
    [0, 1, 1, 0, 0, 0],
    [1, 0, 0, 1, 1, 0],
    [1, 0, 0, 0, 1, 1],
    [0, 1, 0, 0, 0, 1],
    [0, 1, 1, 0, 0, 1],
    [0, 0, 1, 1, 1, 0]
]

num_hormigas = 5
num_nodos = len(grafo)
num_repeticiones = 100
feromonas = [[1] * num_nodos for _ in range(num_nodos)]

for _ in range(num_repeticiones):
    # Inicializar la posición de las hormigas
    posiciones_hormigas = [random.randint(0, num_nodos-1) for _ in range(num_hormigas)]

    for i in range(num_nodos - 1):
        # Mover cada hormiga al siguiente nodo basado en la probabilidad de transición
        for j in range(num_hormigas):
            nodo_actual = posiciones_hormigas[j]
            posibles_destinos = [nodo for nodo in range(num_nodos) if grafo[nodo_actual][nodo] == 1]
            probabilidad_transicion = [feromonas[nodo_actual][nodo] for nodo in posibles_destinos]
            suma_probabilidades = sum(probabilidad_transicion)
            probabilidad_transicion = [prob / suma_probabilidades for prob in probabilidad_transicion]

            # Elegir el siguiente nodo basado en la probabilidad de transición
            siguiente_nodo = random.choices(posibles_destinos, probabilidad_transicion)[0]
            posiciones_hormigas[j] = siguiente_nodo

    # Actualizar las feromonas en cada arista visitada por las hormigas
    for j in range(num_hormigas):
        for k in range(num_nodos - 1):
            nodo_actual = posiciones_hormigas[j]
            siguiente_nodo = posiciones_hormigas[j - 1] if k < num_nodos - 2 else posiciones_hormigas[j]
            feromonas[nodo_actual][siguiente_nodo] += 1

# Imprimir las feromonas finales
print("Feromonas finales:")
for fila in feromonas:
    print(fila)

print("pOSICIONES, ", posiciones_hormigas )