import pandas as pd
import matplotlib.pyplot as plt

# Read the diode I-V data
df = pd.read_csv("Electrical Data/Diode_IV_Temperature.csv")

# Find all different temperatures in the data
temperatures = sorted(df["T (C)"].unique())

# Create the figure
plt.figure(figsize=(8, 6))

# Plot one I-V curve for each temperature
for temp in temperatures:
    data = df[df["T (C)"] == temp]

    plt.plot(
        data["V (V)"],
        data["I (mA)"],
        marker="o",
        label=f"T = {temp} °C"
    )

# Add title and axis labels
plt.title("Diode I-V Characteristics at Different Temperatures")
plt.xlabel("Voltage (V)")
plt.ylabel("Current (mA)")

# Add grid and legend
plt.grid(True)
plt.legend()

# Adjust the layout
plt.tight_layout()

# Save the graph at 350 dpi
plt.savefig("diode_iv_temperature.png", dpi=350)

# Display the graph
plt.show()