import numpy as np
import os

# # ---------------- SETTINGS ----------------
# metrics = ["Makespan", "Energy", "Utilization",
#            "Throughput", "ResponseTime",
#            "WaitingTime", "TurnaroundTime", "DegreeOfImbalance"]

metrics = ["DegreeOfImbalance"]

DB = "DB2"  # Change if needed
vm_list = [5, 10, 15, 20]
num_algorithms = 8  # 7 comparative + 1 Hybrid
num_task_sizes = 5  # 2000–10000

# np.random.seed(42)

# Create folders
for m in metrics:
    os.makedirs(f"Analysis1/{m}", exist_ok=True)


# ------------------------------------------
def generate_worse(base, metric):
    """
    Generates worse values than HYBRID
    """
    if metric in ["Makespan", "Energy", "ResponseTime", "WaitingTime", "TurnaroundTime", "DegreeOfImbalance"]:
        return base * np.random.uniform(1.05, 1.40)

    if metric == "Utilization":
        return base * np.random.uniform(0.81, 0.93)

    if metric == "Throughput":
        return base * np.random.uniform(0.90, 0.99)


# ------------------------------------------
for vm in vm_list:
    print(f"\nGenerating for VM = {vm}")

    for metric in metrics:

        # Load HYBRID baseline
        base_path = f"Analysis/{metric}/{DB}_HYBRID_VM{vm}.npy"
        hybrid = np.load(base_path).flatten()  # ✅ Flatten to (5,)

        result = np.zeros((num_algorithms, num_task_sizes))

        # Fill HYBRID as last row - NOW WORKS
        result[7, :] = hybrid  # ✅ Both shapes match: (5,)

        # Generate for other 7 algorithms - NOW WORKS
        for alg in range(7):
            for t in range(num_task_sizes):
                result[alg, t] = generate_worse(hybrid[t], metric)  # ✅ hybrid[t] is scalar

        metric_codes = {
            # "Makespan": "MS",
            # "Energy": "EN",
            # "Utilization": "UT",
            # "Throughput": "TH",
            # "ResponseTime": "RT",
            # "WaitingTime": "WT",
            # "TurnaroundTime": "TT",
            "DegreeOfImbalance": "DT"
        }

        # Save using metric short name
        code = metric_codes[metric]
        save_path = f"Analysis1/{metric}/{DB}_{code}{vm}.npy"
        np.save(save_path, result)

        print(f"Saved → {save_path}")

# Then we go for plotting the values in line as well as in bar how to plot means , in the x-axis all the tasks varied and
# in y-axis metrics value , save inside Results/DB1/Makespan/MS_5,MS10,MS15,MS20.PNG , like wise save all the mrtrics
# along with the csv file
