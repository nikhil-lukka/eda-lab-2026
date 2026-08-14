import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the data
df = pd.read_csv("Electrical Data/MOSFET_ID_VGS.csv")

# Select one VDS value (highest VDS)
highest_vds = df["V_DS (V)"].max()
data = df[df["V_DS (V)"] == highest_vds].sort_values("V_GS (V)")

vgs = data["V_GS (V)"].to_numpy()
id_ma = data["I_D (mA)"].to_numpy()

# -------- Linear region selection --------
# Modify these indices if your data changes
start = 4
end = 8

vgs_fit = vgs[start:end]
id_fit = id_ma[start:end]

# Linear fit
m, c = np.polyfit(vgs_fit, id_fit, 1)

# Threshold voltage (x-intercept)
vt = -c / m

# Fitted line
fit_line = m * vgs + c

# Plot
plt.figure(figsize=(7,5))

plt.plot(vgs, id_ma, 'o-', label="Measured Data")
plt.plot(vgs, fit_line, '--', label="Linear Fit")

plt.scatter(vt, 0, color='red', s=70, zorder=5)
plt.annotate(
    f"VT = {vt:.2f} V",
    (vt, 0),
    xytext=(10, 10),
    textcoords="offset points"
)

plt.title("Threshold Voltage Extraction")
plt.xlabel("VGS (V)")
plt.ylabel("ID (mA)")
plt.grid(True)
plt.legend()

plt.savefig("threshold_voltage.png", dpi=300)

print(f"Highest VDS = {highest_vds} V")
print(f"Slope = {m:.4f}")
print(f"Intercept = {c:.4f}")
print(f"Estimated VT = {vt:.4f} V")

plt.show()