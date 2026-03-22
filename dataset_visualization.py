# import os
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
#
# # ==============================
# # Professional styling
# # ==============================
# sns.set_theme(style="ticks", context="paper", font_scale=1.2)
# plt.rcParams["figure.dpi"] = 120
# plt.rcParams["savefig.dpi"] = 300
#
# # ==============================
# # Paths & Data
# # ==============================
# csv_path = "all_tasks_DB1.csv"
# save_dir = "ImageResults/DB1"
# os.makedirs(save_dir, exist_ok=True)
#
# df = pd.read_csv(csv_path)
#
# # Sort once for line plots
# df_sorted = df.sort_values("Task_Length").reset_index(drop=True)
#
# # ==============================
# # 1. Job Length Trend (Line)
# # ==============================
# plt.figure(figsize=(8, 5))
# plt.plot(df_sorted.index, df_sorted["Task_Length"], linewidth=2)
# plt.xlabel("Task Index (sorted)")
# plt.ylabel("Job Length")
# plt.title("Job Length Trend Across Tasks")
# plt.savefig(f"{save_dir}/01_Task_Length_trend.png")
# plt.close()
#
# # ==============================
# # 2. Latency Trend (Line)
# # ==============================
# plt.figure(figsize=(8, 5))
# plt.plot(df_sorted.index, df_sorted["Execution_delay_ms"], color="darkorange", linewidth=2)
# plt.xlabel("Task Index (sorted)")
# plt.ylabel("Latency (ms)")
# plt.title("Latency Variation Across Tasks")
# plt.savefig(f"{save_dir}/02_latency_trend.png")
# plt.close()
#
# # ==============================
# # 3. Job Length vs Deadline (Scatter)
# # ==============================
# plt.figure(figsize=(8, 5))
# plt.scatter(
#     df["Task_Length"],
#     df["Deadline_s"],
#     c=df["Deadline_s"],
#     cmap="coolwarm",
#     alpha=0.6
# )
# plt.colorbar(label="Deadline (s)")
# plt.xlabel("Job Length")
# plt.ylabel("Deadline (s)")
# plt.title("Job Length vs Deadline")
# plt.savefig(f"{save_dir}/03_job_vs_deadline.png")
# plt.close()
#
# # ==============================
# # 4. Job Length vs Latency (Bubble)
# # ==============================
# plt.figure(figsize=(8, 5))
# plt.scatter(
#     df["Task_Length"],
#     df["Execution_delay_ms"],
#     s=df["Energy_consumption_J"] * 50,
#     alpha=0.5
# )
# plt.xlabel("Job Length")
# plt.ylabel("Latency (ms)")
# plt.title("Job Length vs Latency (Bubble Size = Energy)")
# plt.savefig(f"{save_dir}/04_job_vs_latency_bubble.png")
# plt.close()
#
# # ==============================
# # 5. 2D KDE (Density Plot)
# # ==============================
# plt.figure(figsize=(8, 5))
# sns.kdeplot(
#     x=df["Task_Length"],
#     y=df["Energy_consumption_J"],
#     fill=True,
#     cmap="mako"
# )
# plt.xlabel("Job Length")
# plt.ylabel("Energy Consumption (J)")
# plt.title("Density of Job Length vs Energy")
# plt.savefig(f"{save_dir}/05_job_vs_energy_kde.png")
# plt.close()
#
# # ==============================
# # 6. Mean Energy per Job Length Bin
# # ==============================
# df["job_bin"] = pd.qcut(df["Task_Length"], q=5)
# energy_bin = df.groupby("job_bin")["Energy_consumption_J"].mean()
#
# plt.figure(figsize=(9, 5))
# energy_bin.plot(kind="bar", color="steelblue")
# plt.xlabel("Job Length Bins")
# plt.ylabel("Average Energy Consumption (J)")
# plt.title("Average Energy per Job Length Bin")
# plt.savefig(f"{save_dir}/06_energy_per_job_bin.png")
# plt.close()
#
# # ==============================
# # 7. Mean Latency per Deadline Bin
# # ==============================
# df["deadline_bin"] = pd.qcut(df["Deadline_s"], q=5)
# latency_bin = df.groupby("deadline_bin")["Execution_delay_ms"].mean()
#
# plt.figure(figsize=(9, 5))
# latency_bin.plot(kind="bar", color="seagreen")
# plt.xlabel("Deadline Bins")
# plt.ylabel("Average Latency (ms)")
# plt.title("Average Latency per Deadline Bin")
# plt.savefig(f"{save_dir}/07_latency_per_deadline_bin.png")
# plt.close()
#
# # ==============================
# # 8. CDF of Energy Consumption
# # ==============================
# energy_sorted = np.sort(df["Energy_consumption_J"])
# cdf = np.arange(1, len(energy_sorted) + 1) / len(energy_sorted)
#
# plt.figure(figsize=(8, 5))
# plt.plot(energy_sorted, cdf, linewidth=2)
# plt.xlabel("Energy Consumption (J)")
# plt.ylabel("Cumulative Probability")
# plt.title("CDF of Energy Consumption")
# plt.savefig(f"{save_dir}/08_energy_cdf.png")
# plt.close()
#
# # ==============================
# # 9. Cumulative Tasks Over Arrival Time
# # ==============================
# arrival_sorted = np.sort(df["Arrival_Time_s"])
# cumulative_tasks = np.arange(1, len(arrival_sorted) + 1)
#
# plt.figure(figsize=(8, 5))
# plt.fill_between(arrival_sorted, cumulative_tasks, alpha=0.6)
# plt.xlabel("Arrival Time (s)")
# plt.ylabel("Cumulative Number of Tasks")
# plt.title("Task Arrival Accumulation Over Time")
# plt.savefig(f"{save_dir}/09_cumulative_arrivals.png")
# plt.close()
#
# # ==============================
# # 10. Normalized MIPS vs Energy
# # ==============================
# df["MIPS_norm"] = (df["Required_Computational_MIPS"] - df["Required_Computational_MIPS"].min()) / \
#                   (df["Required_Computational_MIPS"].max() - df["Required_Computational_MIPS"].min())
#
# df["Energy_norm"] = (df["Energy_consumption_J"] - df["Energy_consumption_J"].min()) / \
#                     (df["Energy_consumption_J"].max() - df["Energy_consumption_J"].min())
#
# plt.figure(figsize=(8, 5))
# plt.scatter(df["MIPS_norm"], df["Energy_norm"], alpha=0.6)
# plt.xlabel("Normalized Required MIPS")
# plt.ylabel("Normalized Energy Consumption")
# plt.title("Normalized Compute Requirement vs Energy")
# plt.savefig(f"{save_dir}/10_normalized_mips_vs_energy.png")
# plt.close()
#
# print("✅ 10 NEW professional graphs saved successfully!")


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load your dataset (replace 'your_dataset.csv' with your actual file path)
df = pd.read_csv('Dataset/Dataset2/large_synthetic_tasks.csv')  # Adjust path as needed

# Create output directory
output_dir = 'ImageResults/DB2'
os.makedirs(output_dir, exist_ok=True)

# Set style for better plots
plt.style.use('default')
sns.set_palette("husl")

# Graph 1: Histogram of Task_Length distribution
plt.figure(figsize=(10, 6))
plt.hist(df['Task_Length'], bins=30, alpha=0.7, color='skyblue', edgecolor='black')
plt.title('Distribution of JOB Length')
plt.xlabel('JOB Length')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(output_dir, '1_Task_Length_distribution.png'), dpi=300, bbox_inches='tight')
plt.close()

# Graph 2: Box plot of Required_Computational_MIPS
plt.figure(figsize=(10, 6))
df.boxplot(column='Required_Computational_MIPS', ax=plt.gca())
plt.title('Box Plot of Required Computational MIPS')
plt.ylabel('MIPS')
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(output_dir, '2_Computational_MIPS_boxplot.png'), dpi=300, bbox_inches='tight')
plt.close()

# Graph 3: Scatter plot Arrival_Time_s vs Deadline_s
plt.figure(figsize=(10, 6))
plt.scatter(df['Arrival_Time_s'], df['Deadline_s'], alpha=0.6, color='green')
plt.title('Arrival Time vs Deadline')
plt.xlabel('Arrival Time (s)')
plt.ylabel('Deadline (s)')
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(output_dir, '3_Arrival_vs_Deadline_scatter.png'), dpi=300, bbox_inches='tight')
plt.close()

# Graph 4: Histogram of Execution_delay_ms
plt.figure(figsize=(10, 6))
plt.hist(df['Execution_delay_ms'], bins=30, alpha=0.7, color='orange', edgecolor='black')
plt.title('Distribution of Latency')
plt.xlabel('Latency (ms)')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(output_dir, '4_latency_distribution.png'), dpi=300, bbox_inches='tight')
plt.close()

# Graph 5: Scatter plot Task_Length vs Energy_consumption_J colored by Execution_delay_ms
plt.figure(figsize=(12, 8))
scatter = plt.scatter(df['Task_Length'], df['Energy_consumption_J'],
                      c=df['Execution_delay_ms'], cmap='viridis', alpha=0.7, s=50)
plt.colorbar(scatter, label='Latency (ms)')
plt.title('JOB Length vs Energy Consumption (colored by Latency)')
plt.xlabel('JOB Length')
plt.ylabel('Energy Consumption (J)')
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(output_dir, '5_JOB_Energy_Latency_scatter.png'), dpi=300, bbox_inches='tight')
plt.close()

print(f"All 5 graphs saved successfully in {output_dir}/")
print("Files created:")
for i in range(1, 6):
    print(f"  {i}_*.png")
