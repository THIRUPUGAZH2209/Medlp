
import pandas as pd

# Load original dataset
df = pd.read_csv("medicine_dataset.csv", low_memory=False)

print("Original Shape:", df.shape)

# Keep important columns
clean_df = df[
    ["id", "name", "Therapeutic Class",
     "Chemical Class", "Habit Forming"]
].copy()

# Combine all medicine uses
use_columns = [
    col for col in df.columns
    if col.startswith("use")
]

clean_df["Uses"] = df[use_columns].apply(
    lambda row: "; ".join(
        str(x).strip()
        for x in row
        if pd.notna(x) and str(x).strip()
    ),
    axis=1
)

# Combine all side effects
side_effect_columns = [
    col for col in df.columns
    if col.startswith("sideEffect")
]

clean_df["Side Effects"] = df[side_effect_columns].apply(
    lambda row: "; ".join(
        str(x).strip()
        for x in row
        if pd.notna(x) and str(x).strip()
    ),
    axis=1
)

# Clean medicine names
clean_df["name"] = clean_df["name"].str.strip().str.lower()

# Remove duplicate medicine IDs
clean_df = clean_df.drop_duplicates(subset=["id"])

# Save cleaned dataset
clean_df.to_csv("medicine_cleaned.csv", index=False)

print("\nDATA CLEANING COMPLETED!")

print("Cleaned Shape:", clean_df.shape)

print("\nCleaned Dataset:")
print(clean_df.head())

print("\nMissing Values:")
print(clean_df.isnull().sum())

print("\nSaved as medicine_cleaned.csv")
