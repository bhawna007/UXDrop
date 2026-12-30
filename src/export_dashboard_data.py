import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "processed" / "sessions_features.csv"
OUTPUT_DIR = BASE_DIR / "dashboard"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_PATH)

# 1. Device performance
device = (
    df.groupby("device_type")
    .agg(
        sessions=("session_id", "count"),
        purchases=("purchase_conversion", "sum"),
        conversion_rate=("purchase_conversion", "mean"),
    )
    .reset_index()
)

device["conversion_rate"] *= 100
device.to_csv(OUTPUT_DIR / "device_analysis.csv", index=False)

# 2. Traffic performance
traffic = (
    df.groupby("traffic_source")
    .agg(
        sessions=("session_id", "count"),
        purchases=("purchase_conversion", "sum"),
        conversion_rate=("purchase_conversion", "mean"),
    )
    .reset_index()
)

traffic["conversion_rate"] *= 100
traffic.to_csv(OUTPUT_DIR / "traffic_analysis.csv", index=False)

# 3. Funnel analysis
funnel = pd.DataFrame(
    {
        "stage": ["Product Views", "Add to Cart", "Checkout", "Purchases"],
        "sessions": [
            df["product_viewed"].sum(),
            df["cart_conversion"].sum(),
            df["checkout_conversion"].sum(),
            df["purchase_conversion"].sum(),
        ],
    }
)

funnel.to_csv(OUTPUT_DIR / "funnel_analysis.csv", index=False)

# 4. Engagement analysis
engagement = (
    df.groupby("engagement_category", dropna=False)
    .agg(
        sessions=("session_id", "count"),
        purchases=("purchase_conversion", "sum"),
        conversion_rate=("purchase_conversion", "mean"),
    )
    .reset_index()
)

engagement["conversion_rate"] *= 100
engagement.to_csv(OUTPUT_DIR / "engagement_analysis.csv", index=False)

print("========== DASHBOARD EXPORT ==========")
print("Device analysis exported")
print("Traffic analysis exported")
print("Funnel analysis exported")
print("Engagement analysis exported")
print("Total source records:", len(df))
print("Output folder:", OUTPUT_DIR)
