import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "sessions.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_PATH = PROCESSED_DIR / "sessions_cleaned.csv"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_PATH)

print("Original rows:", len(df))

# Remove exact duplicate rows
df = df.drop_duplicates()

# Check missing engagement values
missing_before = df["engagement_time_ms"].isna().sum()

# Preserve missingness information
df["engagement_time_missing"] = df["engagement_time_ms"].isna().astype(int)

# Keep missing engagement values as NaN for now
# Validate numeric columns
numeric_columns = [
    "page_views",
    "product_views",
    "add_to_cart",
    "checkout",
    "purchases",
    "engagement_time_ms",
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\n========== CLEANING SUMMARY ==========")
print("Rows after cleaning:", len(df))
print("Missing engagement values:", missing_before)
print("Exact duplicates remaining:", df.duplicated().sum())
print("Saved to:", OUTPUT_PATH)
