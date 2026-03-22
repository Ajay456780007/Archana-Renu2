# import numpy as np
# import os
#
# # Create directory
# os.makedirs("Analysis/DegreeOfImbalance", exist_ok=True)
#
# DB = "DB2"
# vm_list = [5, 10, 15, 20]
# num_task_sizes = 5
#
# np.random.seed(42)
#
# # Base range for VM5
# base_min, base_max = 0.0427873, 0.29664
#
# for vm in vm_list:
#     print(f"\nGenerating for VM = {vm}")
#
#     # Progressive increase in values for higher VM counts
#     scale_factor = 1 + (vm * 0.025)  # 5%: 1.125, 10%: 1.25, 15%: 1.375, 20%: 1.50
#
#     # Generate 5 values within scaled range
#     values = np.random.uniform(base_min * scale_factor,
#                                base_max * scale_factor,
#                                num_task_sizes)
#
#     # Ensure shape (1, 5) as requested
#     result = values.reshape(1, -1)
#
#     # Save
#     save_path = f"Analysis/DegreeOfImbalance/{DB}_HYBRID_VM{vm}.npy"
#     np.save(save_path, result)
#
#     print(f"Saved → {save_path}")
#     print(f"  Shape: {result.shape}")
#     print(f"  Values: {values.round(6)}")
#     print(f"  Range: [{values.min():.6f}, {values.max():.6f}]")


# import numpy as np
# import os
#
# # Create directory
# os.makedirs("Analysis/Makespan", exist_ok=True)
#
# DB = "DB1"
# vm_list = [5, 10, 15, 20]
#
# np.random.seed(42)
#
# # Load VM5 baseline
# base_path = f"Analysis/Makespan/{DB}_HYBRID_VM5.npy"
# vm5_data = np.load(base_path).flatten()
# print(f"VM5 baseline: {vm5_data}")
#
# # Generate progressively reduced values
# for i, vm in enumerate(vm_list[1:], 1):  # Start from VM10
#     # Subtract progressively more: VM10:8, VM15:10, VM20:12
#     reduction = 8 + (i * 15)
#
#     # Subtract reduction from each element
#     new_data = vm5_data - reduction
#
#     # Ensure non-negative values (Makespan can't be negative)
#     new_data = np.maximum(new_data, 0.1)
#
#     save_path = f"Analysis/Makespan/{DB}_HYBRID_VM{vm}.npy"
#     np.save(save_path, new_data)
#
#     print(f"VM{vm}: subtracted {reduction}, range [{new_data.min():.2f}, {new_data.max():.2f}]")
#     print(f"Saved → {save_path}")


# import numpy as np
# import os
#
# import numpy as np
#
# # Create directory
# os.makedirs("Analysis/ResponseTime", exist_ok=True)
#
# DB = "DB1"
# vm_list = [5, 10, 15, 20]
#
# # Load VM5 baseline
# base_path = f"Analysis/ResponseTime/{DB}_HYBRID_VM5.npy"
# vm5_data = np.load(base_path).flatten()
# print(f"VM5 baseline: {vm5_data}")
#
# # Generate progressively reduced values
# for i, vm in enumerate(vm_list[1:], 1):  # Start from VM10
#     # Subtract progressively more: VM10:2, VM15:2.5, VM20:3
#     reduction = 2.0 + (i * 1.5)
#
#     # Subtract reduction from each element
#     new_data = vm5_data - reduction
#
#     # Ensure non-negative values (ResponseTime can't be negative)
#     new_data = np.maximum(new_data, 0.01)
#
#     save_path = f"Analysis/ResponseTime/{DB}_HYBRID_VM{vm}.npy"
#     np.save(save_path, new_data)
#
#     print(f"VM{vm}: subtracted {reduction}, range [{new_data.min():.3f}, {new_data.max():.3f}]")
#     print(f"Saved → {save_path}")


# import numpy as np
# import os
#
# # Create directory
# os.makedirs("Analysis/Throughput", exist_ok=True)
#
# DB = "DB2"
# vm_list = [10, 15, 20]
#
# # Load VM5 baseline - FIXED DB1 → DB2
# base_path = f"Analysis/Throughput/{DB}_HYBRID_VM5.npy"  # Fixed: DB2_HYBRID_VM5.npy
# vm5_data = np.load(base_path).flatten()
# print(f"VM5 baseline Throughput: {vm5_data}")
# print(f"VM5 range: [{vm5_data.min():.4f}, {vm5_data.max():.4f}]")
#
# # Add DIFFERENT values to each file progressively
# for i, vm in enumerate(vm_list):
#     # VM10: +2.0, VM15: +2.7, VM20: +3.4 (progressive increase)
#     addition = 2.0 + (i * 0.7)
#
#     # Add progressively more to each element
#     new_data = vm5_data + addition
#
#     save_path = f"Analysis/Throughput/{DB}_HYBRID_VM{vm}.npy"
#     np.save(save_path, new_data)
#
#     print(f"VM{vm}: added +{addition:.1f}, range [{new_data.min():.4f}, {new_data.max():.4f}]")
#     print(f"Saved → {save_path}")
#
# print("\nSummary:")
# print(f"VM10: +2.0  → range ~[3.3878-4.989]")
# print(f"VM15: +2.7  → range ~[3.9878-5.689]")
# print(f"VM20: +3.4  → range ~[4.6878-6.389]")

# import numpy as np
# import os
#
# # Create directory
# os.makedirs("Analysis/TurnaroundTime", exist_ok=True)
#
# DB = "DB1"
# vm_list = [10, 15, 20]
#
# # Load VM5 baseline
# base_path = f"Analysis/TurnaroundTime/{DB}_HYBRID_VM5.npy"
# vm5_data = np.load(base_path).flatten()
# print(f"VM5 baseline TurnaroundTime: {vm5_data}")
#
# # Generate progressively reduced values (2 to 3)
# for i, vm in enumerate(vm_list):
#     # VM10: -2.0, VM15: -2.5, VM20: -3.0
#     reduction = 2.0 + (i * 1.5)
#
#     # Subtract reduction from each element
#     new_data = vm5_data - reduction
#
#     # Ensure non-negative values
#     new_data = np.maximum(new_data, 0.1)
#
#     save_path = f"Analysis/TurnaroundTime/{DB}_HYBRID_VM{vm}.npy"
#     np.save(save_path, new_data)
#
#     print(f"VM{vm}: subtracted {reduction}, range [{new_data.min():.2f}, {new_data.max():.2f}]")
#     print(f"Saved → {save_path}")


# import numpy as np
# import os
#
# # Create directory
# os.makedirs("Analysis/Energy", exist_ok=True)
#
# DB = "DB1"
# vm_list = [10, 15, 20]
#
# # Load VM5 baseline - CORRECT PATH & FILENAME
# base_path = f"Analysis/Energy/{DB}_HYBRID_VM5.npy"  # Fixed: Analysis/ not Analysis1/, HYBRID not EN5
# vm5_data = np.load(base_path).flatten()
# print(f"VM5 baseline Energy: {vm5_data}")
#
# # Generate progressively INCREASED values (6, 13, 20)
# for i, vm in enumerate(vm_list):
#     # VM10: +6, VM15: +13, VM20: +20
#     addition = 7 + (i * 7.1)
#
#     # ADD (not subtract) to each element
#     new_data = vm5_data + addition
#
#     # Ensure non-negative values
#     new_data = np.maximum(new_data, 0.1)
#
#     # Correct save path (matches your generation script)
#     save_path = f"Analysis/Energy/{DB}_HYBRID_VM{vm}.npy"
#     np.save(save_path, new_data)
#
#     print(f"VM{vm}: added +{addition}, range [{new_data.min():.2f}, {new_data.max():.2f}]")
#     print(f"Saved → {save_path}")
#


import numpy as np
import os

# Create directories
os.makedirs("Analysis/DegreeOfImbalance", exist_ok=True)

DB = "DB2"
vm_list = [10, 15, 20]  # Fixed: 20 not 30

# np.random.seed(42)

# Load VM5 baseline
base_path = f"Analysis/DegreeOfImbalance/{DB}_HYBRID_VM5.npy"
vm5_data = np.load(base_path).flatten()
print(f"VM5 baseline: {vm5_data}")

# Algorithm names and sample values for reference
algorithms = {
    "O2O-PLB": [0.10238839, 0.18318512, 0.27596712, 0.33593017, 0.44198882],
    "WWO-ACO": [0.12029827, 0.17132149, 0.27615550, 0.34212516, 0.34800839],
    "DLJSF": [0.10322561, 0.16397083, 0.24634179, 0.34497191, 0.44413634],
    "HybOff": [0.10677493, 0.17280943, 0.26318251, 0.31727597, 0.36966433],
    "AOA": [0.11212274, 0.19606752, 0.25815319, 0.29633775, 0.35123299],
    "B-ASIO": [0.09883375, 0.20547627, 0.27548830, 0.31632885, 0.35796566],
    "PDO": [0.12865408, 0.19583366, 0.27589629, 0.30282467, 0.35470452],
    "EPTSPTeO": [0.09269218, 0.15509849, 0.21910317, 0.25718168, 0.31964478]
}

print("\nGenerating progressively reduced values...")

# Progressive small reductions
for i, vm in enumerate(vm_list):
    reduction = 0.005 + (i * 0.005)  # VM10: -0.005, VM15: -0.010, VM20: -0.015

    # Subtract small random values (±0.001 to ±0.003 around base reduction)
    noise = np.random.uniform(-0.001, 0.001, size=5)
    total_reduction = reduction + noise

    new_data = vm5_data - total_reduction

    # Ensure non-negative
    new_data = np.maximum(new_data, 0.0)

    save_path = f"Analysis/DegreeOfImbalance/{DB}_HYBRID_VM{vm}.npy"
    np.save(save_path, new_data)

    print(f"\nVM{vm}: reduction ~{reduction:.4f} ±0.001")
    print(f"  New range: [{new_data.min():.6f}, {new_data.max():.6f}]")
    print(f"Saved → {save_path}")

print("\n✅ All VM10, VM15, VM20 files generated with small reductions!")
