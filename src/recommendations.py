import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "sessions_features.csv"

df = pd.read_csv(DATA_PATH)


def generate_recommendations(data):

    recommendations = []

    # 1. Device performance
    device_stats = data.groupby("device_type").agg(
        sessions=("session_id", "count"), conversion=("purchase_conversion", "mean")
    )

    if "mobile" in device_stats.index:
        mobile_rate = device_stats.loc["mobile", "conversion"]

        if mobile_rate < data["purchase_conversion"].mean():
            recommendations.append(
                {
                    "area": "Mobile Experience",
                    "issue": "Mobile conversion is below the overall average.",
                    "recommendation": (
                        "Review mobile navigation, page loading, "
                        "product presentation and checkout usability."
                    ),
                    "priority": "High",
                }
            )

    # 2. Checkout abandonment
    abandoned = data["checkout_without_purchase"].sum()

    if abandoned > 0:
        recommendations.append(
            {
                "area": "Checkout Experience",
                "issue": f"{abandoned} sessions reached checkout without purchasing.",
                "recommendation": (
                    "Audit checkout friction, unexpected costs, "
                    "form complexity and payment failures."
                ),
                "priority": "High",
            }
        )

    # 3. Product discovery
    product_sessions = data["product_viewed"].sum()
    cart_sessions = data["cart_conversion"].sum()

    if product_sessions > 0:
        cart_rate = cart_sessions / product_sessions

        if cart_rate < 0.30:
            recommendations.append(
                {
                    "area": "Product Discovery",
                    "issue": "Relatively few product-view sessions contain add-to-cart events.",
                    "recommendation": (
                        "Review product information, CTA visibility, "
                        "pricing clarity and product imagery."
                    ),
                    "priority": "Medium",
                }
            )

    # 4. Engagement
    high_engagement = data[data["engagement_category"] == "High"][
        "purchase_conversion"
    ].mean()

    low_engagement = data[data["engagement_category"] == "Low"][
        "purchase_conversion"
    ].mean()

    if pd.notna(high_engagement) and pd.notna(low_engagement):
        recommendations.append(
            {
                "area": "User Engagement",
                "issue": (
                    f"High-engagement conversion: {high_engagement:.2%}; "
                    f"low-engagement conversion: {low_engagement:.2%}."
                ),
                "recommendation": (
                    "Investigate which product and content experiences "
                    "are associated with stronger engagement and test "
                    "ways to improve low-engagement sessions."
                ),
                "priority": "Medium",
            }
        )

    return recommendations


if __name__ == "__main__":

    results = generate_recommendations(df)

    print("\n========== UXDROP UX RECOMMENDATIONS ==========")

    for index, item in enumerate(results, start=1):
        print(f"\nRecommendation {index}")
        print("Area:", item["area"])
        print("Issue:", item["issue"])
        print("Action:", item["recommendation"])
        print("Priority:", item["priority"])
