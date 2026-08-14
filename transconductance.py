import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the data
df = pd.read_csv("Electrical Data/MOSFET_ID_VGS.csv")

# Group by VDS
vds_values = sorted(df["V_DS (V)"].unique())

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

for vds in vds_values:

    data = df[df["V_DS (V)"] == vds]

    vgs = data["V_GS (V)"].to_numpy()
    id_ma = data["I_D (mA)"].to_numpy()

    # Calculate gm
    gm = np.gradient(id_ma, vgs)

    # Plot ID–VGS
    ax[0].plot(vgs, id_ma, marker='o', label=f"VDS = {vds} V")

    # Plot gm–VGS
    ax[1].plot(vgs, gm, marker='o', label=f"VDS = {vds} V")

    # Peak gm
    peak_index = np.argmax(gm)

    ax[1].scatter(
        vgs[peak_index],
        gm[peak_index],
        s=60
    )

    print(f"VDS = {vds} V")
    print(f"Peak gm = {gm[peak_index]:.4f} mA/V")
    print(f"Occurs at VGS = {vgs[peak_index]:.2f} V\n")

# Left graph
ax[0].set_title("Transfer Characteristics")
ax[0].set_xlabel("VGS (V)")
ax[0].set_ylabel("ID (mA)")
ax[0].grid(True)
ax[0].legend()

# Right graph
ax[1].set_title("Transconductance")
ax[1].set_xlabel("VGS (V)")
ax[1].set_ylabel("gm (mA/V)")
ax[1].grid(True)
ax[1].legend()

plt.tight_layout()

plt.savefig("transconductance.png", dpi=300)

plt.show()