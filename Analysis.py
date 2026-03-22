# import pickle
# from termcolor import cprint
# from Sub_Functions.TaskScheduling import Task
# from Optimization.test_IGWO import IGWOLoadBalancer
# from Optimization.test_COA import COALoadBalancer
# from Optimization.test_PDO import PDOLoadBalancer
# from Optimization.HHO import HHOLoadBalancer
# from Optimization.test_PSO_OPT import PSOLoadBalancer
# from Optimization.test_SSA import SSALoadBalancer
# from Sub_Functions.Complete_Analysis import COMPLETE_ANALYSIS
# from Sub_Functions.TaskScheduling import Task
#
# class Analysis():
#     def __init__(self):
#         """
#         Initialize the Analysis class.
#
#         Args:
#         - Features: The feature data for analysis.
#         - Labels: The labels corresponding to the feature data.
#         """
#         self.num_vms = [5, 20, 30]
#         self.num_task =[2000,4000,6000,8000,10000]
#         self.methods = ["PSO", "COA", "PDO", "HHO", "IGWO", "SSA","CSA", "HYBRID"]
#
#     def Simulation_Analysis(self,DB):
#         for op in self.methods:
#             for i in range(len(self.num_vms)):
#                 cprint(f"[⁉️] Analysis Started with {self.num_vms[i]} Virtual Machines ", color='grey', on_color='on_cyan')
#
#                 cprint("================================", color='blue')
#
#                 C_Analysis = COMPLETE_ANALYSIS(num_vm =self.num_vms[i],dataset=DB)
#
#                 C_Analysis.load_and_queue_tasks(num_tasks=)
#
#                 scheduled_task,vms = C_Analysis.run_task_scheduling(op,C_Analysis)
#
#                 C_Analysis.print_top_tasks(scheduled_task,top_n=10)
#
#
#

import os
import numpy as np
from termcolor import cprint
from Sub_Functions.Complete_Analysis import COMPLETE_ANALYSIS


class Analysis:

    def __init__(self):
        self.task_sizes = [2000, 4000, 6000, 8000, 10000]
        self.vm_sizes = [5, 10, 15, 20]
        # self.method = ["PSO", "COA", "PDO", "HHO", "IGWO", "SSA", "CSA", "HYBRID"]
        self.method = ['O2O-PLB', 'WWO-ACO', "DLJSF", "HybOff", "AOA", "ECO-PSO", "BLWJAYA", "EPTSPTeO"]
        self.num_runs = 1

        # Result folder
        self.base_path = "../Analysis"

        self.metrics = [
            "Makespan", "Energy", "Utilization",
            "Throughput", "ResponseTime",
            "WaitingTime", "TurnaroundTime"
        ]

        # Create folders
        for m in self.metrics:
            os.makedirs(os.path.join(self.base_path, m), exist_ok=True)

    def Simulation_Analysis(self, DB):

        for num_vm in self.vm_sizes:

            cprint(f"\n🟣 Running Experiments for {num_vm} VMs", "magenta", attrs=["bold"])

            results = {m: [] for m in self.metrics}

            for num_tasks in self.task_sizes:

                cprint(f"\n🔵 Tasks: {num_tasks}  |  VMs: {num_vm}", "cyan")

                run_metrics = {m: [] for m in self.metrics}

                for run in range(self.num_runs):
                    cprint(f"   ▶ Run {run+1}/3", "yellow")

                    C = COMPLETE_ANALYSIS(num_vm=num_vm, dataset=DB)
                    C.load_and_queue_tasks(num_tasks=num_tasks)
                    for m in range(len(self.method)):
                        cprint(f"Currently Running for {self.method[m]} Optimization.",color="red")
                        scheduled_tasks, vms = C.run_task_scheduling(self.method[m], C)

                        # ---------------- METRICS ----------------
                        makespan = max(vm.busy_until for vm in vms)
                        total_energy = sum(vm.used_energy for vm in vms)

                        total_exec = sum(vm.total_exec_time for vm in vms)
                        utilization = total_exec / (num_vm * makespan)

                        feasible_tasks = [t for t in scheduled_tasks if t.finish_time is not None]

                        throughput = len(feasible_tasks) / makespan

                        tat_values = [t.finish_time - t.Arrival_time for t in feasible_tasks]
                        tat = np.mean(tat_values)

                        # 2. Response Time (Time from arrival to FIRST start)
                        response = np.mean([t.start_time - t.Arrival_time for t in feasible_tasks])

                        # 3. Waiting Time (TAT minus the time spent actually executing)
                        waiting = np.mean([
                            (t.finish_time - t.Arrival_time) - (t.finish_time - t.start_time)
                            for t in feasible_tasks
                        ])

                        tat = np.mean([
                            t.finish_time - t.Arrival_time for t in feasible_tasks
                        ])

                        # Store this run
                        run_metrics["Makespan"].append(makespan)
                        run_metrics["Energy"].append(total_energy)
                        run_metrics["Utilization"].append(utilization)
                        run_metrics["Throughput"].append(throughput)
                        run_metrics["ResponseTime"].append(response)
                        run_metrics["WaitingTime"].append(waiting)
                        run_metrics["TurnaroundTime"].append(tat)

                        # here according to our project what are the units for all the metrics

                    # ---- Average of 3 runs ----
                    for m in self.metrics:
                        avg = np.mean(run_metrics[m])
                        results[m].append(avg)
                        cprint(f"{m}: {avg:.4f}", "green")

                # -------- SAVE FILES for this VM count --------
                for m in self.metrics:
                    np.save(
                        os.path.join(self.base_path, m, f"{DB}_{self.method}_VM{num_vm}.npy"),
                        np.array(results[m])
                    )

                cprint(f"\n✅ Results saved for {num_vm} VMs", "green", attrs=["bold"])

# Analysis()