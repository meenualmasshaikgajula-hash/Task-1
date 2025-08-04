import pandas as pd
# === 1. Load the CSV ===
df = pd.read_csv("Mall_Customers.csv")

# === 2. Display basic info ===
print("✅ Initial shape:", df.shape)
print("🧾 Column names:", list(df.columns))
print("🔍 Null values:\n", df.isnull().sum())

# === 3. Clean column names ===
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# === 4. Drop duplicates ===
df.drop_duplicates(inplace=True)

# === 5. Handle missing values ===
# Fill or drop nulls (if any)
if df.isnull().values.any():
    df = df.fillna(method='ffill')  # or df.dropna()

# === 6. Convert data types (if needed) ===
# Example: Age should be int
if 'age' in df.columns:
    df['age'] = pd.to_numeric(df['age'], errors='coerce')

# === 7. Standardize text columns ===
if 'gender' in df.columns:
    df['gender'] = df['gender'].str.strip().str.lower()

# === 8. Save cleaned CSV ===
df.to_csv("mall_customers_cleaned.csv", index=False)
print("✅ Cleaned data saved as mall_customers_cleaned.csv")