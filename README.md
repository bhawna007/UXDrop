# UXDrop
### User Experience & Behaviour Analytics Platform

**Turning E-commerce Behaviour Data into Actionable Business Insights**

UXDrop is an end-to-end data analytics project designed to analyse e-commerce user behaviour, understand conversion patterns, identify user experience friction points, and generate actionable business recommendations.

The project combines Python, Pandas, SQL, SQLite and Power BI to transform raw e-commerce session data into meaningful business insights.

---

## Project Overview

UXDrop analyses user sessions across an e-commerce platform to understand how users interact with products, add items to carts, proceed to checkout, and complete purchases.

The platform focuses on four key analytical areas:

- User Engagement Analysis
- E-commerce Conversion Analysis
- Device & Traffic Source Analysis
- Business Insights & Recommendations

## Dashboard Preview

### Main Dashboard

![UXDrop Main Dashboard](reports/uxdrop_main_dashboard.png)

### Business Insights

![UXDrop Business Insights](reports/uxdrop_business_insights.png)

---

## Key Features

- Data cleaning and preprocessing using Python.
- Feature engineering for user behaviour analysis.
- SQL-based analytical queries using SQLite.
- E-commerce KPI and conversion analysis.
- Device-wise performance analysis.
- Traffic source analysis.
- User engagement segmentation.
- Business insights and actionable recommendations.
- Interactive Power BI dashboard with two report pages.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| SQL | Analytical queries |
| SQLite | Database management |
| Power BI | Interactive dashboard and visualization |
| Git & GitHub | Version control |

---

## Dataset

**Source:** Google Analytics 4 (GA4) public e-commerce sample dataset from Google BigQuery.

The project contains approximately 78,042 session records.

Key dataset attributes include:

- Session ID
- User ID
- Session Start
- Page Views
- Product Views
- Add to Cart
- Checkout
- Purchases
- Engagement Time
- Device Type
- Traffic Source
- Traffic Medium

---

## Key Business Insights

### 1. Overall Purchase Performance

- Total Sessions: 78,042
- Total Purchases: 1,434
- Purchase Conversion Rate: 1.84%

### 2. Device Performance

- Desktop Sessions: 45,379
- Mobile Sessions: 30,971
- Tablet Sessions: 1,692

Mobile conversion is approximately 1.87%, while desktop conversion is approximately 1.82%.

### 3. Engagement Analysis

High-engagement sessions recorded an approximately 8.56% purchase rate.

This highlights the importance of understanding engagement patterns when analysing e-commerce performance.

### 4. Product Discovery

The add-to-cart rate among product-view records is approximately 21.77%.

This provides an opportunity to investigate product presentation, pricing clarity, descriptions and CTA visibility.

### 5. Checkout Opportunity

1,473 records contained checkout activity without a recorded purchase.

This represents an opportunity to investigate possible checkout friction, payment issues and unexpected costs.

---

## Business Recommendations

Based on the analytical findings, UXDrop identifies opportunities in:

- Checkout optimization
- Improving user engagement
- Enhancing product discovery
- Monitoring mobile user experience
- Improving purchase conversion opportunities

**Note:** These recommendations are analytical hypotheses based on observed patterns, not proven causal relationships.

---

## Project Structure

```text
UXDrop/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── uxdrop.db
│
├── notebooks/
│
├── reports/
│   ├── uxdrop_main_dashboard.png
│   └── uxdrop_business_insights.png
│
├── sql/
│   └── analysis_queries.sql
│
├── src/
│   ├── data_analysis.py
│   ├── data_cleaning.py
│   ├── funnel_analysis.py
│   ├── recommendations.py
│   └── export_dashboard_data.py
│
├── dashboard/
│   ├── device_analysis.csv
│   ├── traffic_analysis.csv
│   ├── funnel_analysis.csv
│   └── engagement_analysis.csv
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Analytical Workflow

1. Dataset collection and exploration.
2. Data quality assessment.
3. Data cleaning and preprocessing.
4. Feature engineering.
5. SQL-based analysis.
6. KPI calculation and business analysis.
7. Power BI dashboard development.
8. Business insights and recommendations.

---

## Project Objective

The objective of UXDrop is to demonstrate how data analytics can help businesses understand user behaviour, identify potential conversion barriers, and make informed decisions to improve e-commerce performance.

---

## Author

**Bhawna K.**

GitHub: [@bhawna007](https://github.com/bhawna007)

Portfolio: [bhawnakamal.netlify.app](https://bhawnakamal.netlify.app/)

LinkedIn: [Connect on LinkedIn](https://www.linkedin.com/in/bhawna-k-b2683922b/)

---

*UXDrop — From User Behaviour to Business Intelligence.*
