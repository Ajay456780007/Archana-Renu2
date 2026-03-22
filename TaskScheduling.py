import random
import numpy as np
from typing import List, Dict, Optional

import pandas as pd
from matplotlib import pyplot as plt
from tabulate import tabulate
from termcolor import cprint


class Task:
    def __init__(self, task_id, length, Arrival_time_s, Deadline_s, Required_Computational_MIPS, latency_ms,
                 Energy_consumption_J):
        self.task_id = task_id
        self.length = length  # Million Instructions (MI)
        self.Arrival_time = Arrival_time_s
        self.deadline = Deadline_s
        self.Computational_MIPS = Required_Computational_MIPS
        self.latency = latency_ms
        self.Energy_consumption_J = Energy_consumption_J
        self.ram_required = np.random.choice([2, 4, 8, 16])
        self.bandwidth_req = np.random.choice([10, 50, 100, 1000])
        # Derived / synthetic attributes
        self.cpu_required = random.choice([1, 2, 4])
        self.memory_required = random.choice([256, 512, 1024])  # MB
        # self.deadline = random.uniform(1.0, 10.0)  # seconds
        self.priority = random.choice([1, 2, 3])  # 1=high, 3=low

        # Runtime attributes
        self.assigned_vm = None
        self.start_time = None
        self.finish_time = None

    def __repr__(self):
        return (
            f"Task(id={self.task_id}, length={self.length}, "
            f"cpu={self.cpu_required}, mem={self.memory_required}, "
            f"deadline={self.deadline:.2f}, priority={self.priority})"
            f"Arrival_Time:{self.Arrival_time}, Computational_MIPS:{self.Computational_MIPS}"
            f"latency_ms:{self.latency}, Energy_consumption:{self.Energy_consumption_J}"
            f"ram_required:{self.ram_required} , Bandwidth_required:{self.bandwidth_req}"
        )

    @staticmethod
    def compute_metrics(tasks: List, vms: List):

        # -----------------------------
        starts = np.array([t.start_time for t in tasks if t.start_time is not None])
        ends = np.array([t.finish_time for t in tasks if t.finish_time is not None])
        arrivals = np.array([t.Arrival_time for t in tasks])

        makespan = float(ends.max()) if len(ends) else 0.0

        wait_times = starts - arrivals[:len(starts)]
        turnarounds = ends - arrivals[:len(ends)]

        avg_wait = float(np.mean(wait_times)) if len(wait_times) else 0.0
        avg_turnaround = float(np.mean(turnarounds)) if len(turnarounds) else 0.0

        # -----------------------------
        total_cpu_capacity = sum(vm.cpu * makespan for vm in vms)
        total_ram_capacity = sum(vm.ram_gb * 1024 * makespan for vm in vms)

        used_cpu_time = sum(
            t.cpu_required * (t.finish_time - t.start_time)
            for t in tasks if t.finish_time is not None
        )

        used_ram_time = sum(
            t.ram_required * (t.finish_time - t.start_time)
            for t in tasks if t.finish_time is not None
        )

        cpu_util = used_cpu_time / total_cpu_capacity if total_cpu_capacity > 0 else 0
        ram_util = used_ram_time / total_ram_capacity if total_ram_capacity > 0 else 0
        resource_utilization = (cpu_util + ram_util) / 2

        # -----------------------------
        # Degree of imbalance
        # -----------------------------
        vm_finish_times = [vm.busy_until for vm in vms]
        if max(vm_finish_times) > 0:
            degree_imbalance = (max(vm_finish_times) - min(vm_finish_times)) / max(vm_finish_times)
        else:
            degree_imbalance = 0

        throughput = len(tasks) / makespan if makespan > 0 else 0
        response_time = avg_wait / makespan if makespan > 0 else 0

        vm_rows = []
        for vm in vms:
            vm_rows.append({
                "VM_ID": vm.vm_id,
                "CPU_Cores": vm.cpu,
                "RAM_GB": vm.ram_gb,
                "Total_Exec_Time": vm.total_exec_time,
                "Energy_Used": vm.used_energy
            })

        util_df = pd.DataFrame(vm_rows)

        return {
            "makespan": makespan,
            "avg_wait_time": avg_wait,
            "avg_turnaround_time": avg_turnaround,
            "resource_utilization": resource_utilization,
            "degree_imbalance": degree_imbalance,
            "throughput": throughput,
            "response_time": response_time,
            "vm_utilization": util_df
        }

    @staticmethod
    def console_log(data):
        taskid = data['Task_ID'].values.tolist()
        priority = data['Priority'].values.tolist()
        assigned_vm = data['Assigned_VM'].values.tolist()
        start = data['Start'].values.tolist()
        end = data['End'].values.tolist()
        duration = data['Duration'].values.tolist()

        # Convert zipped data into a list of rows
        table = list(zip(taskid, priority, assigned_vm, start, end, duration))

        # Print the table in green
        cprint(
            tabulate(table, headers=['TaskID', 'Priority', 'AssignedVM', 'Start', 'End', 'Duration'],
                     tablefmt='pretty'),
            color='blue'
        )

    @staticmethod
    def plot_schedule(tasks, num_vms):
        fig, ax = plt.subplots(figsize=(12, 6))

        # Assign a unique color per priority
        colors = {"High": "red", "Medium": "orange", "Low": "green"}
        default_colors = {}

        for task in tasks:
            vm_id = task.assigned_vm
            start = task.start_time or 0.0
            end = task.end_time or start
            duration = end - start

            # Fallback if priority color not defined
            color = colors.get(task.priority, None)
            if color is None:
                if task.priority not in default_colors:
                    default_colors[task.priority] = (
                        random.random(), random.random(), random.random()
                    )
                color = default_colors[task.priority]

            # Plot as a horizontal bar
            ax.barh(vm_id, duration, left=start, color=color, edgecolor="black")

            # Annotate Task ID (bold)
            ax.text(start + duration / 2, vm_id, str(task.id),
                    ha="center", va="center", color="white",
                    fontsize=8, fontweight="bold")

        # VM axis formatting
        ax.set_yticks(range(num_vms))
        ax.set_yticklabels([f"VM {i}" for i in range(num_vms)], fontweight="bold")
        ax.set_xlabel("Time (s)", fontweight="bold")
        ax.set_ylabel("Virtual Machines", fontweight="bold")

        # Legend for priorities (bold labels)
        patches = [mpatches.Patch(color=c, label=p) for p, c in colors.items()]
        legend = ax.legend(handles=patches, title="Priority")
        plt.setp(legend.get_texts(), fontweight="bold")  # legend text bold
        plt.setp(legend.get_title(), fontweight="bold")  # legend title bold

        plt.tight_layout()
        # plt.savefig(f"Results\\{len(tasks)}.png", dpi=600)
        plt.pause(1)
        plt.close()
