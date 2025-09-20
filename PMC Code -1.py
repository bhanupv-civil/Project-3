import matplotlib.pyplot as plt
import sys  # Needed for sys.exit()

# === INPUT SECTION ===
num_samples = int(input("Enter number of samples: "))
target_compaction = float(input("Enter required compaction percentage (e.g. 92): "))
max_air_voids = 100 - target_compaction  # Threshold for pass/fail

# Input Gmb and Gmm values for each sample
Gmb_values = []
Gmm_values = []

print("\nEnter Gmb and Gmm for each sample:")
for i in range(num_samples):
    Gmb = float(input(f"  Sample {i+1} - Gmb: "))
    Gmm = float(input(f"  Sample {i+1} - Gmm: "))
    if Gmm < Gmb:
        print(f"  Error: Gmm should not be less than Gmb for Sample {i+1}.")
        sys.exit(1)  # Stop the program immediately
    Gmb_values.append(Gmb)
    Gmm_values.append(Gmm)

# === CALCULATION SECTION ===
air_voids = [((Gmm - Gmb) * 100) / Gmm for Gmb, Gmm in zip(Gmb_values, Gmm_values)]
status = ["Pass" if void <= max_air_voids else "Fail" for void in air_voids]

# === OUTPUT SECTION ===
print("\nRESULTS:")
for i in range(num_samples):
    print(f"Sample {i+1}: Gmb = {Gmb_values[i]}, Gmm = {Gmm_values[i]}, Air Voids = {air_voids[i]:.2f}%, Status = {status[i]}")

# === PLOTTING SECTION ===
colors = ["green" if s == "Pass" else "red" for s in status]
plt.figure(figsize=(10, 6))
plt.bar(range(1, num_samples+1), air_voids, color=colors)
plt.axhline(y=max_air_voids, color='blue', linestyle='--', label=f"Max Allowed Voids ({max_air_voids:.2f}%)")
plt.xlabel("Sample Number")
plt.ylabel("Air Voids (%)")
plt.title("Air Voids with Pass/Fail Status")
plt.xticks(range(1, num_samples+1))
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
