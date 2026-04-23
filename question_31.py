import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Create data
arr = np.array([10,20,30])

df = pd.DataFrame(arr, columns=["Values"])

print(df)

# Plot
plt.plot(df["Values"])
plt.show()