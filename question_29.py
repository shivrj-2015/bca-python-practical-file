import pandas as pd

df = pd.read_csv("data.csv")

# Filter
print(df[df['column'] > 10])

# Group
print(df.groupby('column').sum())