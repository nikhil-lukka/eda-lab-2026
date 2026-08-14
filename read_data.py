import pandas as pd

# Read the MOSFET ID-VDS data
df = pd.read_csv("Electrical Data/MOSFET_ID_VDS.csv")

print("Columns:")
print(df.columns)

print("\nShape:")
print(df.shape)

print("\nDescription:")
print(df.describe())