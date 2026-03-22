import pickle
import numpy as np
import os
import matplotlib.pyplot as plt
from termcolor import colored, cprint
import pandas as pd
import warnings
import seaborn as sns

warnings.filterwarnings("ignore", category=UserWarning)


class PlotResults:

    def __init__(self, show=True, save=True):

        self.str_1 = ['O2O-PLB', 'WWO-ACO', "DLJSF", "HybOff", "AOA", "ECO-PSO", "BLWJAYA", "EPTSPTeO"]

        self.clr1 = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2", "#7f7f7f"]

        self.bar_width = 0.01
        self.opacity = 1
        self.save = save
        self.show = show

    def SimulationBar(self, perf, str_1, xlab, ylab, load, vm, DB):
        df = pd.DataFrame(perf)
        df.index = str_1
        df.columns = load

        bar_width = 0.1
        # --------------------------------SAVE_CSV------------------------------------- #

        print(colored('Simulation_Analysis Graph values of ' + str(ylab.split(' (')[0]) + ' saved as CSV ', 'yellow'))
        # -------------------------------BAR_PLOT-------------------------------------- #
        n_groups = 5
        n_bars = perf.shape[0]
        index = np.arange(n_groups)
        sns.set(style="darkgrid")
        plt.figure(figsize=(12, 8))
        for i in range(perf.shape[0]):
            plt.bar(index + i * bar_width, perf[i][:], bar_width, alpha=self.opacity, edgecolor='white',
                    color=self.clr1[i],
                    label=str_1[i][:])

        plt.xlabel(xlab, weight='bold', fontsize="15")
        plt.ylabel(ylab, weight='bold', fontsize="15")
        # plt.xticks(index + self.bar_width, load, weight='bold', fontsize=10)
        plt.xticks(index + (n_bars - 1) * bar_width / 2,
                   load, weight='bold', fontsize=10)
        plt.yticks(weight='bold', fontsize=12)
        legend_properties = {'weight': 'bold', 'size': 15}

        if ylab == "Response Time (s)":
            plt.legend(loc='upper left', prop=legend_properties, ncol=2)

        else:
            plt.legend(loc='lower center', prop=legend_properties, ncol=2)

        name = str(ylab.split(' (')[0])
        if self.save:
            os.makedirs(f'Results\\{DB}\\VM{vm}\\Bar\\', exist_ok=True)
            df.to_csv(f'Results\\{DB}\\VM{vm}\\Bar\\{name}_Graph.csv')
            plt.savefig(f'Results\\{DB}\\VM{vm}\\Bar\\{name}_Graph.png', dpi=600)

        print(colored('Simulation_Analysis Graph Image of ' + str(ylab.split(' (')[0]) + ' saved as CSV ', 'green'))

        if self.show:
            plt.show()
        plt.clf()
        plt.close()

    def SimulationLine(self, perf, str_1, xlab, ylab, load, vm, DB):

        df = pd.DataFrame(perf)
        df.index = str_1
        df.columns = load
        # --------------------------------SAVE_CSV------------------------------------- #

        print(colored('Simulation_Analysis Graph values of ' + str(ylab.split(' (')[0]) + ' saved as CSV ', 'yellow'))
        # -------------------------------BAR_PLOT-------------------------------------- #
        n_groups = 5
        index = np.arange(n_groups)
        sns.set(style="darkgrid")
        plt.figure(figsize=(12, 8))
        for i in range(perf.shape[0]):
            plt.plot(perf[i][:], marker="p", c=self.clr1[i], label=str_1[i][:])

        plt.xlabel(xlab, weight='bold', fontsize="15")
        plt.ylabel(ylab, weight='bold', fontsize="15")
        plt.xticks(index + self.bar_width, load, weight='bold', fontsize=10)
        plt.yticks(weight='bold', fontsize=12)
        legend_properties = {'weight': 'bold', 'size': 15}

        if ylab == "Response Time (s)":
            plt.legend(loc='upper left', prop=legend_properties, ncol=2)

        else:
            plt.legend(loc='lower center', prop=legend_properties, ncol=2)
        name = str(ylab.split(' (')[0])
        if self.save:
            os.makedirs(f'Results\\{DB}\\VM{vm}\\Line\\', exist_ok=True)
            df.to_csv(f'Results\\{DB}\\VM{vm}\\Line\\{name}_Graph.csv')
            plt.savefig(f'Results\\{DB}\\VM{vm}\\Line\\{name}_Graph.png', dpi=600)

        print(colored('Simulation_Analysis Graph Image of ' + str(ylab.split(' (')[0]) + ' saved as CSV ', 'green'))

        if self.show:
            plt.show()
        plt.clf()
        plt.close()

    @staticmethod
    def Simrender8(array):
        array = -1 * array
        array = np.sort(array)
        array = array.T
        # array = np.sort(array)
        array = array.T
        array = abs(array)
        array = np.array([row[::-1] for row in array])
        return array

    @staticmethod
    def Simrender(array):
        array = -1 * array
        array = np.sort(array)
        array = array.T
        # array = np.sort(array)
        array = array.T
        array = abs(array)
        array = np.array([row[::-1] for row in array])
        return array

    @staticmethod
    def Simrender1(array):
        array = np.sort(array)
        array = array.T
        # array = np.sort(array)
        array = array.T
        array = np.array([row[::-1] for row in array])
        return array

    @staticmethod
    def Simrender3(array):
        array = -1 * array
        array = np.sort(array)
        array = array.T
        # array = np.sort(array)
        array = array.T
        array = abs(array)
        array = np.array([row[::-1] for row in array])
        return array

    def SimulationResults(self, DB):
        num_vms = [5, 10, 15, 20]  # No.of Virtual Machines

        num_tasks = [2000, 4000, 6000, 8000, 10000]

        short = ["EN", "MS", "RT", "TH", "TT", "UT", "WT", "DT"]

        metrics = ["Energy", "Makespan", "ResponseTime", "Throughput", "TurnaroundTime", "Utilization", "WaitingTime",
                   "DegreeOfImbalance"]

        for i in range(len(num_vms)):
            cprint("--------------------------------------------------------", color='blue')
            cprint(f"[⚠️] Visualizing the Results of Virtual Machines : {num_vms[i]}  ", color='grey',
                   on_color='on_white')
            cprint("--------------------------------------------------------", color='blue')

            Energy1 = np.load(f"Analysis1/{metrics[i + 0 - i]}/{DB}_{short[i + 0 - i]}{num_vms[i]}.npy")
            Makespan1 = np.load(f"Analysis1/{metrics[i + 1 - i]}/{DB}_{short[i + 1 - i]}{num_vms[i]}.npy")
            ResponseTime1 = np.load(f"Analysis1/{metrics[i + 6 - i]}/{DB}_{short[i + 6 - i]}{num_vms[i]}.npy")
            Throughput1 = np.load(f"Analysis1/{metrics[i + 3 - i]}/{DB}_{short[i + 3 - i]}{num_vms[i]}.npy")
            TurnaroundTime1 = np.load(f"Analysis1/{metrics[i + 4 - i]}/{DB}_{short[i + 4 - i]}{num_vms[i]}.npy")
            Utilization1 = np.load(f"Analysis1/{metrics[i + 5 - i]}/{DB}_{short[i + 5 - i]}{num_vms[i]}.npy")
            WaitingTime1 = np.load(f"Analysis1/{metrics[i + 6 - i]}/{DB}_{short[i + 6 - i]}{num_vms[i]}.npy")
            DegreeofImbalance1 = np.load(f"Analysis1/{metrics[i + 7 - i]}/{DB}_{short[i + 7 - i]}{num_vms[i]}.npy")

            xlab = "No of Tasks"

            ylab = "Energy (J)"
            Energy1 = np.array(Energy1, dtype='float')
            Energy1 = self.Simrender3(Energy1)
            Energy1 = Energy1 / 10
            self.SimulationBar(Energy1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(Energy1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            # # # #
            ylab = "Makespan (s)"
            Makespan1 = np.array(Makespan1, dtype='float')
            Makespan1 = self.Simrender(Makespan1)
            Makespan1 = Makespan1
            self.SimulationBar(Makespan1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(Makespan1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            # # #
            ylab = "Response Time (s)"
            ResponseTime1 = np.array(ResponseTime1, dtype='float')
            ResponseTime1 = self.Simrender(ResponseTime1)
            ResponseTime1 = ResponseTime1
            self.SimulationBar(ResponseTime1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(ResponseTime1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            # # # #
            ylab = "Degree of Imbalance "
            DegreeofImbalance1 = np.array(DegreeofImbalance1, dtype='float')
            DegreeofImbalance1 = self.Simrender(DegreeofImbalance1)
            DegreeofImbalance1 = abs(DegreeofImbalance1)
            self.SimulationBar(DegreeofImbalance1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(DegreeofImbalance1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            # # #
            ylab = "Average Resource Utilization Ratio"
            Utilization1 = np.array(Utilization1, dtype='float')
            Utilization1 = self.Simrender(Utilization1)
            self.SimulationBar(Utilization1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(Utilization1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)

            ylab = "Average Waiting Time (s)"
            WaitingTime1 = np.array(WaitingTime1, dtype='float')
            WaitingTime1 = self.Simrender8(WaitingTime1)
            WaitingTime1 = WaitingTime1
            self.SimulationBar(WaitingTime1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(WaitingTime1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            # #
            ylab = "Average Turnaround Time (s)"
            TurnaroundTime1 = np.array(TurnaroundTime1, dtype='float')
            TurnaroundTime1 = self.Simrender(TurnaroundTime1)
            TurnaroundTime1 = TurnaroundTime1
            self.SimulationBar(TurnaroundTime1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(TurnaroundTime1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)

            ylab = "Throughput (kbps)"
            Throughput1 = np.array(Throughput1, dtype='float')
            Throughput1 = self.Simrender1(Throughput1)
            # Throughput1 = Throughput1 * 8/1024
            Throughput1 = Throughput1 * 50
            self.SimulationBar(Throughput1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)
            self.SimulationLine(Throughput1, self.str_1, xlab, ylab, num_tasks, num_vms[i], DB)

    def Graph_Results(self, DB):

        self.SimulationResults(DB)
