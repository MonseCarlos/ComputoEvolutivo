import numpy as np

# Función objetivo ***** FUNCION SPHERICA ********
def objective_function(x):
    suma = 0
    for g in x:
        suma += round(g**2,3) 
    
    return suma

# Inicialización de la población
def inicializar_poblacion(pop_size, dim, x_min, x_max):
    return np.random.uniform(x_min, x_max, (pop_size, dim))

# Calcula las fuerzas gravitacionales y actualiza posiciones y velocidades
def update_positions(pop, velocities, masas, g_constante, iteration, max_iter):
    num_agents = pop.shape[0]
    dim = pop.shape[1]
    
    new_velocities = np.zeros_like(velocities) #inicalizacion de velocidades
    new_positions = np.zeros_like(pop) #inicializacion de posicion de la poblacion
    
    for i in range(num_agents):
        force = np.zeros(dim)
        for j in range(num_agents):
            if i != j:
                distance = np.linalg.norm(pop[i] - pop[j])
                if distance != 0:
                    force += g_constante * (masas[i] * masas[j]) * (pop[j] - pop[i]) / (distance + 1e-10)
        
        acceleration = force / (masas[i] + 1e-10)
        new_velocities[i] = np.random.rand(dim) * velocities[i] + acceleration
        new_positions[i] = pop[i] + new_velocities[i]
    
    return new_positions, new_velocities

# Actualiza las masas de los agentes basadas en sus fitness
def calcular_masas(fitness, epsilon=1e-10):
    best_fitness = np.min(fitness)
    worst_fitness = np.max(fitness)
    
    normalized_fitness = (fitness - worst_fitness) / (best_fitness - worst_fitness + epsilon)
    masses = normalized_fitness / (np.sum(normalized_fitness) + epsilon)
    
    return masses

# Algoritmo GSA
def gsa(pop_size, dim, x_min, x_max, max_iter, g_0, alpha):
    # Inicializar población
    pop = inicializar_poblacion(pop_size, dim, x_min, x_max)
    velocities = np.zeros_like(pop)
    
    # Ejecutar iteraciones
    for iteration in range(max_iter):
        # Evaluar fitness
        fitness = np.apply_along_axis(objective_function, 1, pop)
        
        # Calcular masas
        masas = calcular_masas(fitness)
        
        # Calcular constante gravitacional
        g_constante = g_0 * np.exp(-alpha * iteration / max_iter)
        
        # Actualizar posiciones y velocidades
        pop, velocities = update_positions(pop, velocities, masas, g_constante, iteration, max_iter)
        
        # Restringir posiciones dentro de los límites
        pop = np.clip(pop, x_min, x_max)
    
    # Devolver la mejor solución encontrada
    best_index = np.argmin(fitness)
    return pop[best_index], fitness[best_index]

# Parámetros 
pop_size = 50  # Tamaño de la población
dim = 5  # Dimensiones 
x_min, x_max = -100, 100  # Límites de las variables
max_iter = 50  # Número máximo de iteraciones
g_0 = 100  # Constante gravitacional inicial
alpha = 20  # Parámetro de decremento de la constante gravitacional

# Ejecutar GSA
best_solution, best_fitness = gsa(pop_size, dim, x_min, x_max, max_iter, g_0, alpha)

print("Mejor solución encontrada:", best_solution)
print("Valor de la función objetivo:", best_fitness)
