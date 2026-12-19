
import pandas as pd

# Load dataset
df = pd.read_csv("medicine_dataset.csv", low_memory=False)

# Dataset information
print("DATASET SHAPE:", df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST 5 RECORDS:")
print(df.head())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\nDATASET INFORMATION:")
df.info()
