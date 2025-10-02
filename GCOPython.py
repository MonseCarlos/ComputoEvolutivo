import random
import time
import numpy as np




class Bcell:
    def __init__(self):
        self.Data = []
        self.Best_value = None
        self.cells = 0
        self.Life_signal = 0
        self.fit = 0

    def copy(self, source):
        self.Data = source.Data.copy()
        self.Best_value = source.Best_value
        self.cells = source.cells
        self.Life_signal = source.Life_signal

class GCO:
    def __init__(self, particles, dimension):
        self.Num_particles = particles
        self.Problem_size = dimension
        self.Best = None
        self.Best_index = 0
        self.cells = 0
        self.MAX = 0
        self.MIN = 0
        self.Bcells = []

    def init(self, min_limit, max_limit, maximize=False):
        if maximize:
            self.Best = -float('inf')  # Maximization
        else:
            self.Best = float('inf')  # Minimization
        
        self.Best_index = 0
        self.cells = self.Num_particles
        self.MAX = max_limit
        self.MIN = min_limit
        self.Bcells = []

        for i in range(self.Num_particles):
            temp = Bcell()
            for j in range(self.Problem_size):
                temp2 = self.MIN + (random.random() * (self.MAX - self.MIN))
                temp.Data.append(temp2)
            temp.Life_signal = 70
            temp.cells = 1
            temp.Best_value = self.Best
            self.Bcells.append(temp)


    def optimize(self,  iterations, maximize=False):
        start_time = time.time()
        for _ in range(iterations):
            # Dark-zone process
            for j in range(self.Num_particles):
                destiny = random.random() * 100
                if destiny < self.Bcells[j].Life_signal:
                    self.duplicate(j)
                else:
                    self.die(j)
                self.mutate(j, maximize)
            
            # Light-zone process
            minf = float('inf')
            maxf = -float('inf')
            for j in range(self.Num_particles):
                self.Bcells[j].Life_signal -= 10
                if self.Bcells[j].Life_signal < 0:
                    self.Bcells[j].Life_signal = 0
                if self.Bcells[j].Best_value < minf:
                    minf = self.Bcells[j].Best_value
                if self.Bcells[j].Best_value > maxf:
                    maxf = self.Bcells[j].Best_value

            for j in range(self.Num_particles):
                self.Bcells[j].fit = (self.Bcells[j].Best_value - maxf) / (minf - maxf)
                self.Bcells[j].Life_signal += self.Bcells[j].fit * 10
                if self.Bcells[self.Best_index].Life_signal > 100:
                    self.Bcells[self.Best_index].Life_signal = 100
        
        self.run_time = time.time() - start_time

    def duplicate(self, index):
        self.Bcells[index].cells += 1
        self.cells += 1

    def die(self, index):
        if self.Bcells[index].cells > 1:
            self.Bcells[index].cells -= 1
            self.cells -= 1

    def select(self):
        r = random.randint(0, self.cells - 1)
        temp_cell = 0
        i = 0
        while temp_cell < r:
            temp_cell += self.Bcells[i].cells
            i += 1
        return i - 1

    def mutate(self, index, maximize=False):
        # Create new B-cell
        new_cell = Bcell()
        ri1, ri2, ri3 = self.select(), self.select(), self.select()

        while ri1 == index:
            ri1 = self.select()
        while ri2 == ri1 or ri2 == index:
            ri2 = self.select()
        while ri3 == ri2 or ri3 == ri1 or ri3 == index:
            ri3 = self.select()

        for i in range(self.Problem_size):
            if random.random() < CR:
                temp = (self.Bcells[ri1].Data[i] + 
                        F * (self.Bcells[ri2].Data[i] - self.Bcells[ri3].Data[i]))
                temp = min(max(temp, self.MIN), self.MAX)
                new_cell.Data.append(temp)
            else:
                new_cell.Data.append(self.Bcells[index].Data[i])

        new_cell.Life_signal = 70
        new_cell.cells = 1

        # Evaluate Objective function
        r = sphere(new_cell.Data)

        # Selection of the mutated Cell
        if (maximize and r > self.Best) or (not maximize and r < self.Bcells[index].Best_value):
            self.cells -= (self.Bcells[index].cells - 1)
            self.Bcells[index].copy(new_cell)
            self.Bcells[index].Best_value = r
            self.Bcells[index].Life_signal += 5
            if self.Bcells[self.Best_index].Life_signal > 100:
                self.Bcells[self.Best_index].Life_signal = 100

        if (maximize and r > self.Best) or (not maximize and r < self.Best):
            self.Best_index = index
            self.Best = r
            print(self.Best)

# Parámetros de la mutación (ejemplos, deberías ajustar según el problema)
CR = 0.8  # Factor de recombinación
F = 0.5   # Factor de mutación

def sphere(X):
    # Limits [-5.12, 5.12]
    # Minimum: 0
    # Best: (0, ..., 0)

    result = sum(x ** 2 for x in X)

    return result

particles = 40
dimension = 30
num_test = 30
iter = 500
opt = GCO(particles, dimension)
best =[]


opt.init(-5.12, 5.12);
opt.optimize(iter);




	










