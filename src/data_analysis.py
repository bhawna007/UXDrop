import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "processed" / "sessions_cleaned.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "sessions_features.csv"

df = pd.read_csv(INPUT_PATH)

# Conversion indicators
df["cart_conversion"] = (df["add_to_cart"] > 0).astype(int)
df["checkout_conversion"] = (df["checkout"] > 0).astype(int)
df["purchase_conversion"] = (df["purchases"] > 0).astype(int)

# Engagement indicators
df["high_page_views"] = (df["page_views"] >= 5).astype(int)
df["product_viewed"] = (df["product_views"] > 0).astype(int)

# Funnel drop-off indicators
df["cart_without_checkout"] = ((df["add_to_cart"] > 0) & (df["checkout"] == 0)).astype(
    int
)

df["checkout_without_purchase"] = (
    (df["checkout"] > 0) & (df["purchases"] == 0)
).astype(int)

# Engagement category

df["engagement_category"] = pd.cut(
    df["engagement_time_ms"],
    bins=[-1, 10000, 60000, float("inf")],
    labels=["Low", "Medium", "High"],
)

df["engagement_category"] = (
    df["engagement_category"].cat.add_categories(["Unknown"]).fillna("Unknown")
)


# Save feature dataset
df.to_csv(OUTPUT_PATH, index=False)

print("========== FEATURE ENGINEERING ==========")
print("Total sessions:", len(df))
print("\nNew features:")
print(
    [
        "cart_conversion",
        "checkout_conversion",
        "purchase_conversion",
        "high_page_views",
        "product_viewed",
        "cart_without_checkout",
        "checkout_without_purchase",
        "engagement_category",
    ]
)

print(
    "\nPurchase conversion rate:", round(df["purchase_conversion"].mean() * 100, 2), "%"
)

print("\nSaved:", OUTPUT_PATH)


# ==============================
# EXPLORATORY DATA ANALYSIS
# ==============================

print("\n========== DEVICE ANALYSIS ==========")

device_analysis = df.groupby("device_type").agg(
    sessions=("session_id", "count"),
    purchases=("purchase_conversion", "sum"),
    conversion_rate=("purchase_conversion", "mean"),
)

device_analysis["conversion_rate"] *= 100
print(device_analysis.round(2))


print("\n========== TRAFFIC SOURCE ANALYSIS ==========")

traffic_analysis = df.groupby("traffic_source").agg(
    sessions=("session_id", "count"),
    purchases=("purchase_conversion", "sum"),
    conversion_rate=("purchase_conversion", "mean"),
)

traffic_analysis["conversion_rate"] *= 100
print(traffic_analysis.sort_values("conversion_rate", ascending=False).round(2))


print("\n========== FUNNEL ANALYSIS ==========")

funnel = {
    "Product Views": df["product_viewed"].sum(),
    "Add to Cart": df["cart_conversion"].sum(),
    "Checkout": df["checkout_conversion"].sum(),
    "Purchases": df["purchase_conversion"].sum(),
}

for stage, count in funnel.items():
    print(f"{stage}: {count}")


print("\n========== ENGAGEMENT ANALYSIS ==========")

engagement_analysis = df.groupby("engagement_category", observed=True).agg(
    sessions=("session_id", "count"),
    purchases=("purchase_conversion", "sum"),
    conversion_rate=("purchase_conversion", "mean"),
)

engagement_analysis["conversion_rate"] *= 100
print(engagement_analysis.round(2))
