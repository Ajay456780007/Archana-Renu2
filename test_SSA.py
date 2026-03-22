import numpy as np
import random


class SSALoadBalancer:
    def __init__(self, tasks, vms, pop=30, iterations=50):
        self.tasks = tasks
        self.vms = vms
        self.pop = pop
        self.iterations = iterations
        self.dim = len(tasks)
        self.lb = 0
        self.ub = len(vms) - 1

    def fitness(self, solution):
        vm_times = np.zeros(len(self.vms))
        vm_energy = np.zeros(len(self.vms))

        for task, vm_id in zip(self.tasks, solution):
            vm = self.vms[int(vm_id)]
            exec_time = task.length / vm.mips
            vm_times[int(vm_id)] += exec_time
            vm_energy[int(vm_id)] += exec_time * vm.energy_rate

        makespan = np.max(vm_times)
        energy = np.sum(vm_energy)
        load_balance = np.std(vm_times)

        return 0.5 * makespan + 0.3 * energy + 0.2 * load_balance

    def optimize(self):
        X = np.random.randint(self.lb, self.ub + 1,
                              size=(self.pop, self.dim))
        fitness = np.array([self.fitness(x) for x in X])

        best_idx = np.argmin(fitness)
        best_pos = X[best_idx].copy()
        best_fit = fitness[best_idx]

        convergence = []

        producers = int(0.2 * self.pop)

        for t in range(self.iterations):
            idx = np.argsort(fitness)
            worst = X[idx[-1]]

            # Producers
            for i in idx[:producers]:
                X[i] = X[i] * np.exp(-i / (random.random() * self.iterations))
                X[i] = np.clip(X[i], self.lb, self.ub)
                fitness[i] = self.fitness(X[i])

            # Scroungers
            for i in idx[producers:]:
                X[i] = best_pos + np.abs(X[i] - best_pos) * np.random.randn(self.dim)
                X[i] = np.clip(X[i], self.lb, self.ub)
                fitness[i] = self.fitness(X[i])

            best_idx = np.argmin(fitness)
            if fitness[best_idx] < best_fit:
                best_fit = fitness[best_idx]
                best_pos = X[best_idx].copy()

            convergence.append(best_fit)
            print(f"Iteration:{t}")
        return best_pos.astype(int), best_fit

# also give me this corrected code...
