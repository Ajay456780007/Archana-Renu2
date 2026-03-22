import numpy as np
import os
import matplotlib.pyplot as plt

# ---------------- SETTINGS ----------------
DB = "DB1"
vm_list = [5, 10, 15, 20]

metrics = {
    "Makespan": "MS",
    "Energy": "EN",
    "Utilization": "UT",
    "Throughput": "TH",
    "ResponseTime": "RT",
    "WaitingTime": "WT",
    "TurnaroundTime": "TT"
}

algorithms = ["PSO", "GA", "IGWO", "COA", "PDO", "HHO", "SSA", "HYBRID"]
task_sizes = [2000, 4000, 6000, 8000, 10000]

# Create output folders
os.makedirs("Plots/Bar", exist_ok=True)
os.makedirs("Plots/Line", exist_ok=True)


# -----------------------------------------
def plot_bar(data, metric, vm):
    plt.figure(figsize=(10, 6))
    bar_width = 0.1
    x = np.arange(len(task_sizes))

    for i in range(len(algorithms)):
        plt.bar(x + i * bar_width, data[i], width=bar_width, label=algorithms[i])

    plt.xticks(x + bar_width * 3, task_sizes)
    plt.xlabel("Number of Tasks")
    plt.ylabel(metric)
    plt.title(f"{metric} (VM = {vm})")
    plt.legend()
    plt.tight_layout()

    plt.savefig(f"Plots/Bar/{metric}_VM{vm}.png", dpi=300)
    plt.close()


def plot_line(data, metric, vm):
    plt.figure(figsize=(10, 6))

    for i in range(len(algorithms)):
        plt.plot(task_sizes, data[i], marker="o", label=algorithms[i])

    plt.xlabel("Number of Tasks")
    plt.ylabel(metric)
    plt.title(f"{metric} (VM = {vm})")
    plt.legend()
    plt.tight_layout()

    plt.savefig(f"Plots/Line/{metric}_VM{vm}.png", dpi=300)
    plt.close()


# -----------------------------------------
for vm in vm_list:
    print(f"\nPlotting for VM = {vm}")

    for metric, code in metrics.items():
        path = f"Analysis1/{metric}/{DB}_{code}{vm}.npy"
        data = np.load(path)  # shape (8,5)

        plot_bar(data, metric, vm)
        plot_line(data, metric, vm)

        print(f"Saved {metric} plots for VM {vm}")
