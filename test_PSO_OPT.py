import random
import numpy as np


class PSOLoadBalancer:
    def __init__(self, tasks, vms,
                 num_particles=20,
                 max_iter=30,
                 w=0.6, c1=1.5, c2=1.5):

        self.tasks = tasks
        self.vms = vms
        self.num_tasks = len(tasks)
        self.num_vms = len(vms)

        self.num_particles = num_particles
        self.max_iter = max_iter

        self.w = w
        self.c1 = c1
        self.c2 = c2

        self.particles = []
        self.velocities = []
        self.pbest = []
        self.pbest_cost = []
        self.gbest = None
        self.gbest_cost = float('inf')

        self._initialize()

    # ------------------------------------
    def _initialize(self):
        for _ in range(self.num_particles):
            position = np.random.randint(
                0, self.num_vms, size=self.num_tasks
            )
            velocity = np.zeros(self.num_tasks)

            cost = self.fitness(position)

            self.particles.append(position)
            self.velocities.append(velocity)
            self.pbest.append(position.copy())
            self.pbest_cost.append(cost)

            if cost < self.gbest_cost:
                self.gbest = position.copy()
                self.gbest_cost = cost

    # ------------------------------------
    def fitness(self, assignment):
        vm_load = {i: 0 for i in range(self.num_vms)}
        energy = 0
        deadline_penalty = 0

        for task_idx, vm_idx in enumerate(assignment):
            task = self.tasks[task_idx]
            vm = self.vms[vm_idx]

            vm_load[vm_idx] += task.length
            energy += task.Energy_consumption_J

            exec_time = task.length / vm.mips
            if exec_time > task.deadline:
                deadline_penalty += 1000

        load_variance = np.var(list(vm_load.values()))

        return load_variance + 0.001 * energy + deadline_penalty

    # ------------------------------------
    def optimize(self):
        for ki in range(self.max_iter):
            for i in range(self.num_particles):

                r1 = np.random.rand(self.num_tasks)
                r2 = np.random.rand(self.num_tasks)

                self.velocities[i] = (
                        self.w * self.velocities[i]
                        + self.c1 * r1 * (self.pbest[i] - self.particles[i])
                        + self.c2 * r2 * (self.gbest - self.particles[i])
                )

                self.particles[i] = np.clip(
                    np.round(self.particles[i] + self.velocities[i]),
                    0,
                    self.num_vms - 1
                ).astype(int)

                cost = self.fitness(self.particles[i])

                if cost < self.pbest_cost[i]:
                    self.pbest[i] = self.particles[i].copy()
                    self.pbest_cost[i] = cost

                if cost < self.gbest_cost:
                    self.gbest = self.particles[i].copy()
                    self.gbest_cost = cost
            print(f"[PSO] Iteration {ki} Best Fitness ={self.gbest_cost}")
        return self.gbest, self.gbest_cost
