import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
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


class Optimization_call:
    def __init__(self, opt, scheduled_tasks, vms, feasible_tasks):
        self.opt = opt
        self.vms = vms
        self.scheduled_tasks = scheduled_tasks
        self.feasible_tasks = feasible_tasks


    def perform_opt(self):
        BATCH_SIZE = 200
        tasks_batch = [
                          t for t in self.scheduled_tasks if t.score != float('inf')
                      ][:BATCH_SIZE]

        tasks_batch = self.feasible_tasks[:BATCH_SIZE]

        # optimizer = PDOLoadBalancer(tasks_batch, vms)
        # assignment, cost,  = optimizer.optimize()
        opt1 = ['O2O-PLB', 'WWO-ACO', "DLJSF", "HybOff", "AOA", "ECO-PSO", "BLWJAYA", "EPTSPTeO"]
        if self.opt == "O2O-PLB":
            optimizer = PSOLoadBalancer(tasks_batch, self.vms)
            assignment, cost = optimizer.optimize()
        if self.opt == "WWO-ACO":
            optimizer = COALoadBalancer(tasks_batch, self.vms)
            assignment, cost = optimizer.optimize()
        if self.opt == "DLJSF":
            optimizer = PDOLoadBalancer(tasks_batch, self.vms)
            assignment, cost,curve = optimizer.optimize()
        if self.opt == "HybOff":
            optimizer = HHOLoadBalancer(tasks_batch, self.vms)
            assignment, cost = optimizer.optimize()
        if self.opt == "AOA":
            optimizer = IGWOLoadBalancer(tasks_batch, self.vms)
            assignment, cost = optimizer.optimize()
        if self.opt == "ECO-PSO":
            optimizer = SSALoadBalancer(tasks_batch, self.vms)
            assignment, cost = optimizer.optimize()
        if self.opt == "BLWJAYA":
            optimizer = SSALoadBalancer(tasks_batch, self.vms)
            assignment, cost = optimizer.optimize()
        if self.opt == "EPTSPTeO":
            optimizer = IGWOLoadBalancer(tasks_batch, self.vms)
            assignment, cost = optimizer.optimize()

        return assignment, cost
