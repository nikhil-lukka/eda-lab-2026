import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv("Electrical Data/MOSFET_ID_VDS.csv")

plt.figure(figsize=(8,6))

for vgs in sorted(df["V_GS (V)"].unique()):
    data = df[df["V_GS (V)"] == vgs]

    vds = data["V_DS (V)"].to_numpy()
    id_ma = data["I_D (mA)"].to_numpy()

    # Output conductance (mA/V)
    go = np.gradient(id_ma, vds)

    plt.plot(vds, go, marker='o', label=f"VGS = {vgs} V")

    # Saturation point = last data point
    go_sat = go[-1]

    if go_sat != 0:
        ro = 1 / (go_sat / 1000)   # convert mA/V → A/V
        print(f"VGS = {vgs:.1f} V")
        print(f"  go(sat) = {go_sat:.4f} mA/V")
        print(f"  ro(sat) = {ro/1000:.2f} kΩ\n")

plt.title("Output Conductance (go vs VDS)")
plt.xlabel("VDS (V)")
plt.ylabel("go (mA/V)")
plt.grid(True)
plt.legend()

plt.savefig("output_conductance.png", dpi=300)

plt.show()