import pandas as pd

df = pd.read_csv("datasets/ventas.csv")

print(df.head())
df.info()
print(df.describe())
