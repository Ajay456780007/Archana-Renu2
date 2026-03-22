from collections import deque
import numpy as np
import random

from tabulate import tabulate

from Optimization.test_PSO_OPT import PSOLoadBalancer
from Sub_Functions.Energy_priority_aware_scheduling import EnergyPerformanceScheduler, TaskQueue
from Sub_Functions.Fog_nodes import FogSystem
from Sub_Functions.Read_data import load_tasks_from_db
from Sub_Functions.vm_manager import VMManager
from Optimization.test_IGWO import IGWOLoadBalancer
from Optimization.test_COA import COALoadBalancer
from Optimization.test_PDO import PDOLoadBalancer
from Optimization.HHO import HHOLoadBalancer
from Optimization.test_SSA import SSALoadBalancer
from Sub_Functions.Optimizations import Optimization_call
from termcolor import cprint


class COMPLETE_ANALYSIS:
    """
    Connects ALL your blocks: Fog Deployment → Tasks → Queue → Scheduling
    """

    def __init__(self, num_vm=100, dataset="DB2"):
        self.fog_system = FogSystem(num_vm)
        self.fog_nodes = self.fog_system.get_nodes()
        self.dataset = dataset
        self.task_queue = TaskQueue()
        self.scheduler = None
        self.vm_manager = VMManager(self.fog_nodes)
        self.vm_manager.deploy_initial_vms(vms_per_node=2)

    def load_and_queue_tasks(self, num_tasks=None):
        tasks_data = load_tasks_from_db(self.dataset)

        if num_tasks is not None:
            tasks_data = tasks_data[:num_tasks]

        self.task_queue.add_tasks(tasks_data)

        print(f"✅ Loaded & queued {len(self.task_queue.queue)} tasks from {self.dataset}")

    def initialize_scheduler(self, w1=0.5, w2=0.5):
        """Block 3: Init fog-aware scheduler"""
        self.scheduler = EnergyPerformanceScheduler(
            self.fog_nodes, w1, w2
        )

    def run_task_scheduling(self, opt, framework):
        """Block 3: Energy-perf aware queue ordering"""
        if not self.scheduler:
            self.initialize_scheduler()

        scheduled_tasks = self.scheduler.schedule(list(self.task_queue.queue))
        print(f"✅ Scheduled {len(scheduled_tasks)} tasks (fog-aware)")

        # Stats
        feasible_count = sum(1 for t in scheduled_tasks if t.score != float('inf'))
        print(f"Feasible tasks: {feasible_count}/{len(scheduled_tasks)}")

        feasible_tasks = [t for t in scheduled_tasks if t.score != float("inf")]
        vms = framework.vm_manager.vms

        print(f"✅ Total VMs available: {len(vms)}")

        BATCH_SIZE = 200

        tasks_batch = [
                          t for t in scheduled_tasks if t.score != float('inf')
                      ][:BATCH_SIZE]

        BATCH_SIZE = 200
        tasks_batch = feasible_tasks[:BATCH_SIZE]

        opt_obj = Optimization_call(opt, scheduled_tasks, vms, feasible_tasks)

        assignment, cost = opt_obj.perform_opt()

        current_time = 0.0

        for task, vm_id in zip(feasible_tasks, assignment):
            vm = vms[vm_id]

            arrival = task.Arrival_time

            # VM-based timeline
            start = max(vm.busy_until, arrival)

            # Convert MI to seconds using VM speed
            exec_time = task.length / vm.mips

            task.start_time = start
            task.finish_time = start + exec_time

            # Update VM
            vm.busy_until = task.finish_time
            vm.total_exec_time += exec_time
            vm.used_energy += vm.energy_rate * exec_time
            vm.status = "ACTIVE"

        makespan = max(vm.busy_until for vm in vms)
        total_energy = sum(vm.used_energy for vm in vms)
        valid_durations = [
            task.finish_time - task.start_time
            for task in feasible_tasks
            if task.start_time is not None and task.finish_time is not None
        ]
        avg_response = np.mean(valid_durations) if valid_durations else 0

        utilization = [
            vm.total_exec_time / makespan for vm in vms
        ]

        print("The make span value is:", makespan)
        print("The total energy is :", total_energy)
        print("The averge response is :", avg_response)
        print("The utilization is:", utilization)

        return scheduled_tasks,vms

    from tabulate import tabulate
    from termcolor import cprint

    def print_top_tasks(self, scheduled_task, top_n=20):
        """Debug: Show top scheduled tasks in a clean table"""

        scheduled = self.scheduler.schedule(list(self.task_queue.queue))

        if not scheduled:
            cprint("⚠ No tasks scheduled!", "red", attrs=["bold"])
            return

        table = []
        headers = [
            "Rank",
            "Task ID",
            "Job Length",
            "Deadline",
            "Priority",
            "Score",
            "Feasible Fog Nodes"
        ]

        for idx, t in enumerate(scheduled[:top_n], start=1):
            feasible_nodes = [
                n.node_id for n in self.fog_nodes if self.scheduler.is_feasible(t, n)
            ]

            table.append([
                idx,
                t.task_id,
                t.length,
                f"{t.deadline:.1f}",
                t.priority,
                f"{t.score:.2f}",
                f"{len(feasible_nodes)} → {feasible_nodes[:3]}{'...' if len(feasible_nodes) > 3 else ''}"
            ])

        cprint("\n🏆 TOP PRIORITY SCHEDULED TASKS", "cyan", attrs=["bold"])
        cprint("Lower score = higher priority & better feasibility\n", "yellow")

        print(tabulate(
            table,
            headers=headers,
            tablefmt="fancy_grid",
            colalign=("center", "center", "right", "right", "center", "right", "left")
        ))

    def summary(self):
        """Full system status"""
        print("\n=== FRAMEWORK STATUS ===")
        print(f"Fog nodes deployed: {len(self.fog_nodes)}")
        print(f"Task queue size: {len(self.task_queue.queue)}")
        self.print_top_tasks(3)
