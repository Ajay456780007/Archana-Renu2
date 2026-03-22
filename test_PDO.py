import numpy as np
import random
import math


class PDOLoadBalancer:
    def __init__(self, tasks, vms, pop_size=20, max_iter=100):
        self.tasks = tasks
        self.vms = vms
        self.num_tasks = len(tasks)
        self.num_vms = len(vms)

        self.pop_size = pop_size
        self.max_iter = max_iter

        self.LB = 0
        self.UB = self.num_vms - 1

        self.rho = 0.005
        self.eps = 1e-6
        self.epsPD = 0.1

    # -----------------------------
    # Objective function
    # -----------------------------
    def fitness(self, position):
        vm_load = [0.0] * self.num_vms
        vm_energy = [0.0] * self.num_vms

        for task, vm_id in zip(self.tasks, position):
            vm = self.vms[int(vm_id)]
            exec_time = task.length / vm.mips
            vm_load[int(vm_id)] += exec_time
            vm_energy[int(vm_id)] += exec_time * vm.energy_rate

        makespan = max(vm_load)
        total_energy = sum(vm_energy)
        load_imbalance = np.std(vm_load)

        return 0.5 * makespan + 0.3 * total_energy + 0.2 * load_imbalance


    def initialize(self):
        return np.random.randint(
            self.LB, self.UB + 1,
            size=(self.pop_size, self.num_tasks)
        )

    def optimize(self):
        X = self.initialize()
        Xnew = np.zeros_like(X)

        OBest = np.array([self.fitness(x) for x in X])
        Best_PD = min(OBest)
        PDBest_P = X[np.argmin(OBest)].copy()

        convergence = []

        for t in range(1, self.max_iter + 1):
            mu = -1 if t % 2 == 0 else 1
            DS = 1.5 * np.random.randn() * (1 - t / self.max_iter) ** 2 * mu
            PE = 1.5 * (1 - t / self.max_iter) ** 2 * mu

            for i in range(self.pop_size):
                for j in range(self.num_tasks):
                    rand_vm = random.randint(0, self.pop_size - 1)
                    cpd = random.random() * (
                        PDBest_P[j] - X[rand_vm][j]
                    ) / (PDBest_P[j] + self.eps)

                    P = self.rho + (
                        X[i][j] - np.mean(X[i])
                    ) / (PDBest_P[j] * (self.UB - self.LB) + self.eps)

                    if t < self.max_iter / 4:
                        Xnew[i][j] = PDBest_P[j] - cpd * self.epsPD
                    elif t < self.max_iter / 2:
                        Xnew[i][j] = PDBest_P[j] * X[rand_vm][j] * DS
                    elif t < 3 * self.max_iter / 4:
                        Xnew[i][j] = PDBest_P[j] * PE * random.random()
                    else:
                        Xnew[i][j] = PDBest_P[j] - cpd * random.random()

                    Xnew[i][j] = int(
                        np.clip(Xnew[i][j], self.LB, self.UB)
                    )

                new_cost = self.fitness(Xnew[i])
                if new_cost < OBest[i]:
                    X[i] = Xnew[i].copy()
                    OBest[i] = new_cost

                if OBest[i] < Best_PD:
                    Best_PD = OBest[i]
                    PDBest_P = X[i].copy()

            convergence.append(Best_PD)
            print(f"[PDO] Iteration {t} >>>> Beat Fitness = {Best_PD}")
        print("Completed Parrie DOG Optimization..")
        return PDBest_P, Best_PD, convergence
