import pandas as pd
import matplotlib.pyplot as plt

# Read the data
df = pd.read_csv("Electrical Data/MOSFET_ID_VDS.csv")

# Find all available gate voltages
vgs_values = sorted(df["V_GS (V)"].unique())

# Plot one curve for each gate voltage
for vgs in vgs_values:
    data = df[df["V_GS (V)"] == vgs]
    plt.plot(
        data["V_DS (V)"],
        data["I_D (mA)"],
        marker='o',
        label=f"VGS = {vgs} V"
    )

# Labels and title
plt.title("MOSFET Output Characteristics (ID-VDS)")
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")

# Grid and legend
plt.grid(True)
plt.legend()

# Save figure (300 dpi)
plt.savefig("output_characteristics.png", dpi=300)

# Display graph
plt.show()