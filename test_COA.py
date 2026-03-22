import numpy as np
import random


class COALoadBalancer:
    def __init__(self, tasks, vms, n_coyotes=20, max_iter=100):
        self.tasks = tasks
        self.vms = vms
        self.num_tasks = len(tasks)
        self.num_vms = len(vms)
        self.n_coyotes = n_coyotes
        self.max_iter = max_iter

    def fitness(self, assignment):
        vm_load = {i: 0.0 for i in range(self.num_vms)}
        energy = 0.0

        for task, vm_id in zip(self.tasks, assignment):
            vm = self.vms[vm_id]
            exec_time = task.length / vm.mips
            vm_load[vm_id] += exec_time
            energy += exec_time * vm.energy_rate

        makespan = max(vm_load.values())
        return makespan + 0.3 * energy

    def optimize(self):
        population = [
            [random.randint(0, self.num_vms - 1) for _ in range(self.num_tasks)]
            for _ in range(self.n_coyotes)
        ]

        best_solution = None
        best_cost = float("inf")

        for mm in range(self.max_iter):
            for sol in population:
                cost = self.fitness(sol)
                if cost < best_cost:
                    best_cost = cost
                    best_solution = sol.copy()

            # Social update (simplified COA behavior)
            for i in range(len(population)):
                j = random.randint(0, self.num_tasks - 1)
                population[i][j] = random.randint(0, self.num_vms - 1)
            print(f"[COA] Iteration {mm} >>>>> Best Fitness= {best_cost}")
        return best_solution, best_cost
