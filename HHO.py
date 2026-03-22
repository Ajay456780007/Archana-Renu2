import numpy as np
import random


class HHOLoadBalancer:
    def __init__(self, tasks, vms, iterations=50, hawks=1):
        self.tasks = tasks
        self.vms = vms
        self.num_tasks = len(tasks)
        self.num_vms = len(vms)
        self.iterations = iterations
        self.hawks = hawks

    def fitness(self, position):
        """Minimize makespan + energy"""
        vm_time = [0.0] * self.num_vms
        vm_energy = [0.0] * self.num_vms

        for t_idx, vm_id in enumerate(position):
            task = self.tasks[t_idx]
            vm = self.vms[int(vm_id)]

            exec_time = task.length / vm.mips
            vm_time[int(vm_id)] += exec_time
            vm_energy[int(vm_id)] += exec_time * vm.energy_rate

        makespan = max(vm_time)
        energy = sum(vm_energy)

        return makespan + 0.3 * energy

    def optimize(self):
        lb, ub = 0, self.num_vms - 1
        dim = self.num_tasks

        X = np.random.randint(lb, ub + 1, (self.hawks, dim))
        rabbit_pos = None
        rabbit_energy = float("inf")

        for t in range(self.iterations):
            for i in range(self.hawks):
                X[i] = np.clip(X[i], lb, ub)
                fit = self.fitness(X[i])

                if fit < rabbit_energy:
                    rabbit_energy = fit
                    rabbit_pos = X[i].copy()

            E1 = 2 * (1 - t / self.iterations)

            for i in range(self.hawks):
                E0 = 2 * random.random() - 1
                E = E1 * E0

                if abs(E) >= 1:
                    rand_idx = random.randint(0, self.hawks - 1)
                    X[i] = X[rand_idx] + random.random() * (rabbit_pos - X[i])
                else:
                    X[i] = rabbit_pos - E * abs(rabbit_pos - X[i])
            print(f"[HHO] Iteration {t} >>>>> Best Fitness={rabbit_energy}")
        return rabbit_pos.astype(int), rabbit_energy
