import random
import copy

class IGWO:
    def __init__(self, pop_size, max_iter, num_tasks, num_vms):
        self.pop_size = pop_size
        self.max_iter = max_iter
        self.num_tasks = num_tasks
        self.num_vms = num_vms

    def initialize(self):
        return [
            [random.randint(0, self.num_vms - 1)
             for _ in range(self.num_tasks)]
            for _ in range(self.pop_size)
        ]

    def optimize(self, fitness_func):
        population = self.initialize()
        best_solution = None
        best_fitness = float("inf")

        for _ in range(self.max_iter):
            for sol in population:
                fitness = fitness_func(sol)
                if fitness < best_fitness:
                    best_fitness = fitness
                    best_solution = copy.deepcopy(sol)

            # exploitation (small random changes)
            for i in range(len(population)):
                idx = random.randint(0, self.num_tasks - 1)
                population[i][idx] = random.randint(0, self.num_vms - 1)

        return best_solution, best_fitness
