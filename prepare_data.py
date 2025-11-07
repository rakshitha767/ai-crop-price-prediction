import pandas as pd
from pathlib import Path

# -----------------------------
# Step 1: Set data root folder
# -----------------------------
data_root = Path("C:/BATCH16-1/ai-crop-price-prediction/data")

# -----------------------------
# Step 2: Find all CSV files
# -----------------------------
all_files = list(data_root.rglob("*.csv"))
print(f"Found {len(all_files)} CSV files.")

dfs = []

# -----------------------------
# Step 3: Load and clean each CSV
# -----------------------------
for file in all_files:
    try:
        df = pd.read_csv(file)
        df.columns = df.columns.str.strip().str.lower()
        if 'price' in df.columns:
            df = df.dropna(subset=['price'])
        df['district'] = file.parent.name
        dfs.append(df)
        print(f"Loaded {file.name} with {len(df)} rows.")
    except Exception as e:
        print(f"Error loading {file.name}: {e}")

# -----------------------------
# Step 4: Combine all districts
# -----------------------------
if dfs:
    combined_df = pd.concat(dfs, ignore_index=True)
    print(f"Combined dataset has {len(combined_df)} rows and {len(combined_df.columns)} columns.")
    combined_df.to_csv(data_root / "combined_crop_prices.csv", index=False)
    print("Saved combined dataset to combined_crop_prices.csv")
else:
    print("No data loaded!")
