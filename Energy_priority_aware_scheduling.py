import random
from collections import deque

from Sub_Functions.TaskScheduling import Task



class EnergyPerformanceScheduler:
    def __init__(self, fog_nodes, w1=0.5,w2=0.5):
        self.fog_nodes = fog_nodes
        self.w1 = w1
        self.w2 = w2

    def is_feasible(self, task, node):
        """FIXED for YOUR Task attributes"""
        return (
                task.cpu_required <= node.cpu_cores and  # ← cpu_required (yours)
                task.ram_required <= node.ram_gb and  # ← ram_required (yours)
                (task.memory_required / 1024) <= node.storage_gb and  # memory_required MB → GB
                task.bandwidth_req <= node.bandwidth_mbps and  # ← bandwidth_req (yours)
                node.is_active and node.active_duration > 0
        )

    def compute_exec_metrics(self, task, node):
        exec_time = task.length / node.processing_speed  # seconds
        energy = node.energy_joule * (exec_time / 3600)  # Scaled energy
        return exec_time, energy

    def compute_max_values(self, tasks):
        max_comp = max(task.Computational_MIPS for task in tasks)
        max_energy = max(task.Energy_consumption_J for task in tasks)
        return max_comp, max_energy

    def compute_score(self, task, max_comp, max_energy):
        norm_comp = task.Computational_MIPS / max_comp if max_comp > 0 else 0
        norm_energy = task.Energy_consumption_J / max_energy if max_energy > 0 else 0

        score = (self.w1 * norm_comp) + (self.w2 * norm_energy)
        return score

    def schedule(self, tasks):
        max_comp, max_energy = self.compute_max_values(tasks)

        for task in tasks:
            task.score = self.compute_score(task, max_comp, max_energy)

        scheduled_tasks = sorted(tasks, key=lambda t: t.score)
        return scheduled_tasks


class TaskQueue:
    def __init__(self):
        self.queue = deque()

    def add_tasks(self, tasks_data):
        tasks = []
        for data in tasks_data:
            # EXACT mapping to your Task.__init__ params
            task = Task(
                task_id=data['task_id'],
                length=data['JOB_Length'],
                Arrival_time_s=data['Arrival_time_s'],
                Deadline_s=data['Deadline_s'],
                Required_Computational_MIPS=data['Required_Computational_MIPS'],
                latency_ms=data['latency_ms'],
                Energy_consumption_J=data['Energy_consumption_J']
            )
            tasks.append(task)
        self.queue.extend(tasks)
        print(f"✅ Created {len(tasks)} Task objects")
