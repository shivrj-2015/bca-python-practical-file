# Import pandas library
import pandas as pd
# Step 1: Read CSV file

# Make sure "data.csv" exists in same folder
df = pd.read_csv("data.csv")


# Step 2: Display data

print("First 5 rows of data:")
print(df.head())


# Step 3: Basic Information

print("\nInformation about dataset:")
print(df.info())

# Step 4: Statistical Summary

print("\nStatistical Summary:")
print(df.describe())


# Step 5: Column-wise operations

# Example: Show column names
print("\nColumn Names:", df.columns)

# Example: Mean of a column (change 'column_name')
# print(df['column_name'].mean())