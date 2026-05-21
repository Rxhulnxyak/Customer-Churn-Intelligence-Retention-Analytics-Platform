# %% [markdown]
# # Customer Churn Intelligence & Retention Analytics Platform
# ## Step 1: Data Cleaning and Preprocessing
# 
# **Author:** Senior Data Analyst & ML Engineer
# **Purpose:** Load the raw IBM Telco Customer Churn dataset, analyze its schema, handle missing values, encode categorical variables, and save a clean, high-quality version of the dataset for downstream EDA and machine learning.
# 
# ---

# %%
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# %% [markdown]
# ### 1. Load the IBM Telco Churn CSV Dataset

# %%
raw_data_path = os.path.join("data", "raw", "telco_churn_raw.csv")
print(f"Loading raw dataset from {raw_data_path}...")
df = pd.read_csv(raw_data_path)

# %% [markdown]
# ### 2. Inspect Dataset Properties (Shape, dtypes, and Head)

# %%
print(f"Dataset Shape: {df.shape}")
print("\n--- Columns and Data Types ---")
print(df.info())
print("\n--- First 10 Rows of the Dataset ---")
print(df.head(10))

# %% [markdown]
# ### 3. Check for Missing Values & Save Missingness Heatmap

# %%
print("Checking for explicit missing values:")
missing_values = df.isnull().sum()
print(missing_values[missing_values > 0] if missing_values.sum() > 0 else "No explicit missing values found.")

# Let's check for implicit missing values like blank spaces in string columns.
# We'll print how many rows have whitespace in each string column.
print("\nChecking for implicit missing values (blank strings):")
for col in df.select_dtypes(include=['object']).columns:
    blank_count = df[col].apply(lambda x: str(x).strip() == '').sum()
    if blank_count > 0:
        print(f"Column '{col}' has {blank_count} blank strings.")

# Save a missingness heatmap (visualizing nulls or blank values)
plt.figure(figsize=(10, 6))
# Create a mask highlighting blanks/nulls in TotalCharges (the only column with blank values)
null_mask = df.isnull() | (df['TotalCharges'].apply(lambda x: str(x).strip() == ''))
sns.heatmap(null_mask, cbar=False, cmap='viridis', yticklabels=False)
plt.title("Missing Values Heatmap (Purple = Present, Yellow = Missing)", fontsize=14)
plt.tight_layout()

# Create reports/charts directory if it doesn't exist
os.makedirs(os.path.join("reports", "charts"), exist_ok=True)
heatmap_path = os.path.join("reports", "charts", "01_missing_values_heatmap.png")
plt.savefig(heatmap_path, dpi=300)
print(f"\nMissingness heatmap saved to: {heatmap_path}")
plt.close()

# %% [markdown]
# ### 4. Handle Missing Values in TotalCharges
# * `TotalCharges` has 11 blank spaces where `tenure` is 0 (new customers).
# * We convert the column to float, forcing errors to `NaN`, then fill them with the median of the column.

# %%
print("Converting 'TotalCharges' to float and handling blank strings...")
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'].replace(r'^\s*$', np.nan, regex=True))

# Calculate median
total_charges_median = df['TotalCharges'].median()
print(f"Median of 'TotalCharges': {total_charges_median}")

# Fill nulls with median
df['TotalCharges'] = df['TotalCharges'].fillna(total_charges_median)

# Verify nulls are handled
print(f"Nulls remaining in 'TotalCharges': {df['TotalCharges'].isnull().sum()}")

# %% [markdown]
# ### 5. Convert Target Column 'Churn' from Yes/No to 1/0

# %%
print("Encoding target column 'Churn' (Yes -> 1, No -> 0)...")
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})
print(df['Churn'].value_counts())

# %% [markdown]
# ### 6. Convert Binary Yes/No Columns to 1/0
# Columns to convert: `Partner`, `Dependents`, `PhoneService`, `PaperlessBilling`.
# We will also convert service columns that have "Yes" and map other options ("No", "No internet service", "No phone service") to 0. This makes it extremely easy to compute the `services_count` for RFM analysis in Phase 3.

# %%
binary_cols = ['Partner', 'Dependents', 'PhoneService', 'PaperlessBilling']
print(f"Encoding binary Yes/No columns to 1/0: {binary_cols}")
for col in binary_cols:
    df[col] = df[col].map({'Yes': 1, 'No': 0})

# Also encode gender: Female -> 1, Male -> 0
df['gender'] = df['gender'].map({'Female': 1, 'Male': 0})

# Let's map service columns to 1/0 where Yes = 1, and any other value is 0.
# This keeps the binary nature clean and prepares them for summing in Step 3.
service_cols = ['OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']
print(f"Mapping service columns to 1/0 (Yes -> 1, others -> 0): {service_cols}")
for col in service_cols:
    df[col] = df[col].apply(lambda x: 1 if str(x).strip() == 'Yes' else 0)

# Also handle MultipleLines (Yes -> 1, others -> 0)
df['MultipleLines'] = df['MultipleLines'].apply(lambda x: 1 if str(x).strip() == 'Yes' else 0)

print("Encoding complete.")

# %% [markdown]
# ### 7. One-Hot Encode Multi-Category Columns
# Multi-category columns to encode: `InternetService`, `Contract`, `PaymentMethod`.
# We want to keep the original values for analysis inside notebooks/dashboards, but for modeling and SQL-like structured storage we'll perform one-hot encoding or preserve clean categories. Let's perform one-hot encoding using `pd.get_dummies` with prefixing and integer values (1/0).

# %%
categorical_cols = ['InternetService', 'Contract', 'PaymentMethod']
print(f"One-hot encoding categorical columns: {categorical_cols}")

# Let's check original values
for col in categorical_cols:
    print(f"\nUnique values in '{col}': {df[col].unique()}")

# We will apply one-hot encoding to the dataset, prefixing with column names.
df_clean = pd.get_dummies(df, columns=categorical_cols, prefix=categorical_cols, dtype=int)
print(f"Shape after one-hot encoding: {df_clean.shape}")

# %% [markdown]
# ### 8. Drop customerID Column (Not useful for predictive modeling)
# We will keep a backup of the original `customerID` in the cleaned CSV just in case it is needed for matching, or we can drop it. The instructions say "Drop customerID column (not useful for modeling)". Let's drop it from the final cleaned dataframe, but we can write a version with and without it, or simply drop it. Let's drop it to match the instructions perfectly.

# %%
print("Dropping 'customerID' column...")
if 'customerID' in df_clean.columns:
    df_clean = df_clean.drop(columns=['customerID'])

# %% [markdown]
# ### 9. Save Cleaned Dataframe to data/processed/telco_churn_cleaned.csv

# %%
processed_dir = os.path.join("data", "processed")
os.makedirs(processed_dir, exist_ok=True)
clean_data_path = os.path.join(processed_dir, "telco_churn_cleaned.csv")

print(f"Saving cleaned dataframe to {clean_data_path}...")
df_clean.to_csv(clean_data_path, index=False)
print("Dataframe saved successfully!")

# %% [markdown]
# ### 10. Print Final Shape and Confirm No Nulls Remain

# %%
print(f"Final shape of cleaned dataframe: {df_clean.shape}")
print("\nMissing values remaining in cleaned dataframe:")
print(df_clean.isnull().sum())

# %% [markdown]
# ---
# ## ✅ Notebook Complete
# 
# **Summary of Accomplishments:**
# 1. Successfully loaded raw dataset (7043 rows, 21 columns).
# 2. Inspected data types, shape, and detected implicit missing values (blank strings) in `TotalCharges`.
# 3. Created and saved a missingness heatmap to `reports/charts/01_missing_values_heatmap.png`.
# 4. Handled missing values by coercing `TotalCharges` to float and filling the 11 blank entries with the column median.
# 5. Mapped binary categorical variables (`Churn`, `Partner`, `Dependents`, `PhoneService`, `PaperlessBilling`, `gender`) and service subscriptions to 1/0.
# 6. One-hot encoded multi-category fields (`InternetService`, `Contract`, `PaymentMethod`).
# 7. Dropped the `customerID` column.
# 8. Saved the fully preprocessed, numeric-only dataset to `data/processed/telco_churn_cleaned.csv` containing zero nulls.
