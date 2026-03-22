# import os
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
#
# # ==============================
# # Professional Styling
# # ==============================
# sns.set_theme(style="whitegrid", context="paper", font_scale=1.2)
# plt.rcParams["figure.dpi"] = 120
# plt.rcParams["savefig.dpi"] = 300
#
# # ==============================
# # Paths & Data
# # ==============================
# csv_path = "Dataset/Dataset2/large_synthetic_tasks.csv"   # change if needed
# save_dir = "ImageResults/DB2"
# os.makedirs(save_dir, exist_ok=True)
#
# df = pd.read_csv(csv_path)
#
# # ==============================
# # 1. Task Length vs Execution Delay
# # ==============================
# plt.figure(figsize=(8, 5))
# plt.scatter(
#     df["Task_Length_MIns"],
#     df["Execution_Delay_ms"],
#     alpha=0.6
# )
# plt.xlabel("Task Length (MIns)")
# plt.ylabel("Execution Delay (ms)")
# plt.title("Task Length vs Execution Delay")
# plt.savefig(f"{save_dir}/01_task_length_vs_delay.png")
# plt.close()
#
# # ==============================
# # 2. Execution Delay by Task Allocation
# # ==============================
# plt.figure(figsize=(8, 5))
# sns.boxplot(
#     x="Task_Allocation",
#     y="Execution_Delay_ms",
#     data=df,
#     palette="Set2"
# )
# plt.xlabel("Task Allocation")
# plt.ylabel("Execution Delay (ms)")
# plt.title("Execution Delay Across Allocation Strategies")
# plt.savefig(f"{save_dir}/02_delay_by_allocation.png")
# plt.close()
#
# # ==============================
# # 3. Required MIPS vs Energy Consumption
# # ==============================
# plt.figure(figsize=(8, 5))
# plt.scatter(
#     df["Required_Computation_MIPS"],
#     df["Energy_Consumption_J"],
#     c=df["Required_Computation_MIPS"],
#     cmap="viridis",
#     alpha=0.6
# )
# plt.colorbar(label="Required Computation (MIPS)")
# plt.xlabel("Required Computation (MIPS)")
# plt.ylabel("Energy Consumption (J)")
# plt.title("Compute Requirement vs Energy Consumption")
# plt.savefig(f"{save_dir}/03_mips_vs_energy.png")
# plt.close()
#
# # ==============================
# # 4. Average Energy per Allocation
# # ==============================
# energy_alloc = df.groupby("Task_Allocation")["Energy_Consumption_J"].mean()
#
# plt.figure(figsize=(8, 5))
# energy_alloc.plot(kind="bar", color="steelblue")
# plt.xlabel("Task Allocation")
# plt.ylabel("Average Energy Consumption (J)")
# plt.title("Average Energy Consumption per Allocation")
# plt.savefig(f"{save_dir}/04_avg_energy_by_allocation.png")
# plt.close()
#
# # ==============================
# # 5. CDF of Execution Delay
# # ==============================
# delay_sorted = np.sort(df["Execution_Delay_ms"])
# cdf = np.arange(1, len(delay_sorted) + 1) / len(delay_sorted)
#
# plt.figure(figsize=(8, 5))
# plt.plot(delay_sorted, cdf, linewidth=2)
# plt.xlabel("Execution Delay (ms)")
# plt.ylabel("Cumulative Probability")
# plt.title("CDF of Execution Delay")
# plt.savefig(f"{save_dir}/05_execution_delay_cdf.png")
# plt.close()
#
# print("✅ 5 professional graphs for Dataset-2 saved successfully!")


import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# Professional Styling
# ==============================
sns.set_theme(style="ticks", context="paper", font_scale=1.2)
plt.rcParams["figure.dpi"] = 120
plt.rcParams["savefig.dpi"] = 300

# ==============================
# Paths & Data
# ==============================
csv_path = "Dataset/Dataset2/large_synthetic_tasks.csv"   # update if needed
save_dir = "ImageResults/DB2"
os.makedirs(save_dir, exist_ok=True)

df = pd.read_csv(csv_path)

# ==============================
# 1. Arrival Time Trend
# ==============================
df_arrival_sorted = df.sort_values("Arrival_Time_s").reset_index(drop=True)

plt.figure(figsize=(8, 5))
plt.plot(
    df_arrival_sorted.index,
    df_arrival_sorted["Arrival_Time_s"],
    linewidth=2
)
plt.xlabel("Task Index (sorted)")
plt.ylabel("Arrival Time (s)")
plt.title("Arrival Time Trend Across Tasks")
plt.savefig(f"{save_dir}/06_arrival_time_trend.png")
plt.close()

# ==============================
# 2. Deadline vs Execution Delay
# ==============================
plt.figure(figsize=(8, 5))
sns.regplot(
    x="Deadline_s",
    y="Execution_Delay_ms",
    data=df,
    scatter_kws={"alpha": 0.5},
    line_kws={"color": "red"}
)
plt.xlabel("Deadline (s)")
plt.ylabel("Execution Delay (ms)")
plt.title("Deadline vs Execution Delay")
plt.savefig(f"{save_dir}/07_deadline_vs_delay.png")
plt.close()

# ==============================
# 3. Energy Consumption by Allocation
# ==============================
plt.figure(figsize=(8, 5))
sns.violinplot(
    x="Task_Allocation",
    y="Energy_Consumption_J",
    data=df,
    palette="Set3"
)
plt.xlabel("Task Allocation")
plt.ylabel("Energy Consumption (J)")
plt.title("Energy Distribution Across Allocations")
plt.savefig(f"{save_dir}/08_energy_violin_allocation.png")
plt.close()

# ==============================
# 4. Task Allocation Frequency
# ==============================
allocation_counts = df["Task_Allocation"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
allocation_counts.plot(
    kind="bar",
    color="slateblue"
)
plt.xlabel("Task Allocation")
plt.ylabel("Number of Tasks")
plt.title("Task Distribution Across Allocations")
plt.savefig(f"{save_dir}/09_allocation_frequency.png")
plt.close()

# ==============================
# 5. Delay vs Energy (Bubble Plot)
# ==============================
plt.figure(figsize=(8, 5))
plt.scatter(
    df["Execution_Delay_ms"],
    df["Energy_Consumption_J"],
    s=df["Task_Length_MIns"] * 20,
    alpha=0.5
)
plt.xlabel("Execution Delay (ms)")
plt.ylabel("Energy Consumption (J)")
plt.title("Execution Delay vs Energy (Bubble = Task Length)")
plt.savefig(f"{save_dir}/10_delay_vs_energy_bubble.png")
plt.close()

print("✅ 5 NEW professional plots for Dataset-2 saved successfully!")

