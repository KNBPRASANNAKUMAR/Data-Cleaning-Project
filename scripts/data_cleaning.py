import pandas as pd
import numpy as np
import os

# Create cleaned folder automatically
os.makedirs("data/cleaned", exist_ok=True)

# Load dataset with encoding fix
df = pd.read_csv(
    "data/raw/customers.csv",
    encoding='latin1'
)

print("Dataset Loaded Successfully")

# Remove duplicates
df = df.drop_duplicates()

# Fill numeric missing values
numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].mean())

# Fill categorical missing values
categorical_cols = df.select_dtypes(include='object').columns

for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Convert text columns
for col in categorical_cols:
    df[col] = df[col].str.lower().str.strip()

# Save cleaned dataset
output_path = "data/cleaned/cleaned_customers.csv"

df.to_csv(output_path, index=False)

print(f"Cleaned dataset saved at: {output_path}")