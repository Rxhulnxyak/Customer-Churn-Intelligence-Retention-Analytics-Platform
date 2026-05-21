# Power BI Dashboard Blueprint — Executive Retention Intelligence

This document provides exact, step-by-step instructions to build an enterprise-grade, 4-page executive-facing dashboard in **Power BI Desktop** using the generated `churn_scored.csv` dataset.

---

## 🎨 Color Palette & Visual Theme
To maintain a high-end, premium aesthetic, configure a Custom Theme in Power BI with these specifications:
* **Background:** Deep dark slate / charcoal (`#1E272C` or `#0F172A`)
* **Retained (No Churn):** Emerald Green (`#2ECC71`)
* **Churned / High Risk:** Vibrant Coral Red (`#E74C3C`)
* **Medium Risk / Secondary Indicators:** Warm Amber (`#F1C40F`)
* **Text / Headers:** Soft White / Gray (`#F8FAFC` and `#94A3B8`)
* **Typography:** Inter, Segoe UI, or Din

---

## 📐 Data Modeling & DAX Measures

First, import `churn_scored.csv` via Power Query. Ensure `TotalCharges` is parsed as a decimal number, `MonthlyCharges` as decimal, and `tenure` as whole integer.

Navigate to **Modeling > New Measure** and implement the following standard portfolio metrics:

### 1. Total Subscriber Base
```dax
Total Customers = COUNTROWS('churn_scored')
```

### 2. Churn Volume
```dax
Churned Customers = CALCULATE(
    COUNTROWS('churn_scored'),
    'churn_scored'[Churn] = "Yes"
)
```

### 3. Portfolio Churn Rate
```dax
Churn Rate % = DIVIDE([Churned Customers], [Total Customers], 0)
```

### 4. Monthly Leaked Revenue
```dax
Monthly Revenue Lost = CALCULATE(
    SUM('churn_scored'[MonthlyCharges]),
    'churn_scored'[Churn] = "Yes"
)
```

### 5. Annual Revenue at Risk (Historical)
```dax
Annual Revenue Lost = [MonthlyRevenueLost] * 12
```

### 6. Active High Risk Accounts Count
```dax
Active High Risk Count = CALCULATE(
    COUNTROWS('churn_scored'),
    'churn_scored'[risk_tier] = "High Risk"
)
```

### 7. Active High Risk Annual Exposure
```dax
Active High Risk Exposure = CALCULATE(
    SUM('churn_scored'[MonthlyCharges]) * 12,
    'churn_scored'[risk_tier] = "High Risk"
)
```

### 8. Estimated Retention Savings (assuming 50% campaign conversion success)
```dax
Estimated Retention Savings = [Active High Risk Exposure] * 0.50
```

---

## 📑 Page-by-Page Layout Guide

### PAGE 1 — Executive Overview
*Focus: Overall portfolio health, baseline metrics, and early high-level trends.*

1. **Top Row KPI Cards (4 visual containers):**
   - **Card 1:** `[Total Customers]`
   - **Card 2:** `[Churn Rate %]` (Format as Percentage, e.g., `26.54%`)
   - **Card 3:** `[Monthly Revenue Lost]` (Format as Currency, e.g., `$139,130.85`)
   - **Card 4:** `[Active High Risk Count]` (Format as Whole Number, e.g., `970`)
2. **Main Visuals (Left Column):**
   - **Donut Chart:** *Churn Composition*
     - Legend: `Churn` (Yes / No)
     - Values: `[Total Customers]`
     - Colors: `No` = `#2ECC71` (Green), `Yes` = `#E74C3C` (Red)
3. **Main Visuals (Right Column):**
   - **Line Chart:** *Churn Rate over Customer Lifecycle (Tenure)*
     - Axis (X): `tenure` (or a group bucket of `tenure`)
     - Values (Y): `[Churn Rate %]`
     - Line Color: `#E74C3C` (Red)
4. **Interactive Controls:**
   - **Slicer:** `Contract` (List/Buttons for Month-to-month, One year, Two year)

---

### PAGE 2 — Churn Deep Dive
*Focus: Isolating structural product and billing risk vectors.*

1. **Left Row Visuals (2 bar charts):**
   - **Stacked Bar Chart:** *Churn Rate by Contract Type*
     - Axis (Y): `Contract`
     - Values (X): `[Churn Rate %]`
   - **Stacked Bar Chart:** *Churn Rate by Internet Service*
     - Axis (Y): `InternetService`
     - Values (X): `[Churn Rate %]`
2. **Right Row Visuals (1 bar chart + 1 scatter plot):**
   - **Stacked Bar Chart:** *Churn Rate by Payment Method*
     - Axis (Y): `PaymentMethod`
     - Values (X): `[Churn Rate %]`
   - **Scatter Plot:** *Monthly Charges vs Tenure*
     - X-Axis: `tenure`
     - Y-Axis: `MonthlyCharges`
     - Legend (Color): `Churn`
     - Insight: Visualizes how high-paying month-to-month users cluster in the high-churn top-left region.
3. **Matrix Heatmap (Bottom Center):**
   - **Matrix Table:** *Contract × Internet Service Churn Matrix*
     - Rows: `Contract`
     - Columns: `InternetService`
     - Values: `[Churn Rate %]`
     - Conditional Formatting: Background color scales from light gray to dark red (`#E74C3C`) based on value.

---

### PAGE 3 — Customer Segments (RFM Cohorts)
*Focus: Deep-dive RFM segment analysis.*

1. **Left Row Visuals:**
   - **Donut Chart:** *RFM Customer Segment Distribution*
     - Legend: `RFM_Segment` (High Value, At Risk, Loyal, Inactive, New Customer, Standard)
     - Values: `[Total Customers]`
2. **Right Row Visuals:**
   - **Clustered Bar Chart:** *Churn Rate per RFM Segment*
     - Axis (Y): `RFM_Segment`
     - Values (X): `[Churn Rate %]`
     - Highlight: Focus on the "At Risk" segment (`64.91%` churn).
3. **Audit Matrix Table (Bottom):**
   - **Table Visual:** *Top 20 At-Risk Customer Details*
     - Columns: `customerID`, `tenure`, `Contract`, `MonthlyCharges`, `churn_probability`, `risk_tier`
     - Filter: `risk_tier` = "High Risk"
     - Sort: `churn_probability` (Descending)

---

### PAGE 4 — Action Center
*Focus: Operations, campaigns, prescriptive actions, and financial justifications.*

1. **Left KPI & Metrics:**
   - **KPI Card:** `[Estimated Retention Savings]` (Format as Currency, e.g., `$453,248.50`)
   - **Stacked Bar Chart:** *Revenue at Risk by RFM Segment*
     - Axis (Y): `RFM_Segment`
     - Values (X): `SUM(MonthlyCharges)` for Churned/At-Risk customers.
2. **Operations Recommendation Table (Main Centerpiece):**
   - **Table Visual:** *Action Engine Deployment Matrix*
     - Columns: `customerID`, `Contract`, `MonthlyCharges`, `churn_probability`, `risk_tier`, `recommendation`
     - Sort: `churn_probability` (Descending)
     - Slicer Filter: `risk_tier` (Multi-select)
     - Purpose: Serves as the master lead contact list for out-call teams to retrieve retention scripts.

---

## 📈 Strategic Design Standards
* **Visual Borders:** Enable visual borders with rounded corners (8px) and set their color to a subtle slate gray.
* **Tooltips:** Create custom report tooltips showing a customer's service details when hovering over scatter plot nodes.
* **Sync Slicers:** Sync the `Contract` and `Risk Tier` slicers across all four pages so that clicking a segment updates the entire report experience.
