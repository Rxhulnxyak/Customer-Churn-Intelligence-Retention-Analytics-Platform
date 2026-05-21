# %% [markdown]
# # Customer Churn Intelligence & Retention Analytics Platform
# ## Step 2: Exploratory Data Analysis (EDA)
# 
# **Author:** Senior Data Analyst & ML Engineer
# **Purpose:** Perform a deep exploratory data analysis on the Telco Churn dataset to uncover insights, visual trends, correlation patterns, and calculate financial impact metrics (Revenue at Risk) that drive business decisions.
# 
# ---

# %%
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# Configure styling
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 11

# Define our premium custom color palette
# #E74C3C is Churn Red, #2ECC71 is Retained Green
palette = {1: "#E74C3C", 0: "#2ECC71", "Yes": "#E74C3C", "No": "#2ECC71"}
color_churn = "#E74C3C"
color_retained = "#2ECC71"

# %% [markdown]
# ### Load Data
# We'll load both the raw dataset (for plotting text-based categories easily) and the cleaned dataset (for correlation analyses).

# %%
raw_path = os.path.join("data", "raw", "telco_churn_raw.csv")
cleaned_path = os.path.join("data", "processed", "telco_churn_cleaned.csv")

df_raw = pd.read_csv(raw_path)
df_clean = pd.read_csv(cleaned_path)

# Coerce TotalCharges to numeric for raw dataset as well to ensure accurate calculations
df_raw['TotalCharges'] = pd.to_numeric(df_raw['TotalCharges'].replace(r'^\s*$', np.nan, regex=True))
df_raw['TotalCharges'] = df_raw['TotalCharges'].fillna(df_raw['TotalCharges'].median())

print("Datasets loaded successfully!")

# %% [markdown]
# ### 1. Overall Churn Distribution (Pie Chart + Bar Chart)

# %%
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Pie Chart
churn_counts = df_raw['Churn'].value_counts()
axes[0].pie(churn_counts, labels=['Retained', 'Churned'], autopct='%1.1f%%', 
           startangle=90, colors=[color_retained, color_churn], explode=(0, 0.08),
           textprops={'fontsize': 12, 'weight': 'bold'})
axes[0].set_title("Proportion of Customer Churn", fontsize=14, weight='bold')

# Bar Chart
sns.barplot(x=churn_counts.index, y=churn_counts.values, ax=axes[1], palette=[color_retained, color_churn], hue=churn_counts.index, legend=False)
axes[1].set_title("Volume of Customer Churn", fontsize=14, weight='bold')
axes[1].set_xlabel("Customer Status", fontsize=12)
axes[1].set_ylabel("Number of Customers", fontsize=12)
axes[1].set_xticklabels(['Retained (No)', 'Churned (Yes)'])

for p in axes[1].patches:
    axes[1].annotate(f"{int(p.get_height())}", (p.get_x() + p.get_width() / 2., p.get_height() - 300),
                ha='center', va='center', color='white', fontweight='bold', fontsize=12, xytext=(0, 5),
                textcoords='offset points')

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "02_overall_churn_distribution.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Approximately 26.5% (1,869 out of 7,043) of our customer base has churned. This represents severe churn pressure and implies that for every four customers we acquire, more than one is leaving. Immediate customer retention interventions are required to stabilize the subscriber base.

# %% [markdown]
# ### 2. Churn by Contract Type (Grouped Bar Chart)

# %%
plt.figure(figsize=(10, 6))
# Calculate percentage of churn within each contract type for labeling
contract_churn = df_raw.groupby(['Contract', 'Churn']).size().unstack()
contract_churn_pct = contract_churn.div(contract_churn.sum(axis=1), axis=0) * 100

ax = sns.countplot(data=df_raw, x='Contract', hue='Churn', palette=['#2ECC71', '#E74C3C'])
plt.title("Customer Churn Volume by Contract Type", fontsize=14, weight='bold')
plt.xlabel("Contract Type", fontsize=12)
plt.ylabel("Customer Count", fontsize=12)
plt.legend(title="Churn", labels=['Retained (No)', 'Churned (Yes)'])

# Add percentage labels
print("\nContract Churn Rates:")
for contract in contract_churn_pct.index:
    pct = contract_churn_pct.loc[contract, 'Yes']
    print(f"- {contract}: {pct:.2f}% Churn Rate")

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "03_churn_by_contract_type.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Month-to-month contracts exhibit an astronomical churn rate of 42.71%, compared to only 11.27% for one-year and 2.83% for two-year contracts. This clearly indicates that month-to-month agreements lack customer stickiness. Transitioning customers from monthly billing to annual contracts must be our top strategic priority.

# %% [markdown]
# ### 3. Churn by Internet Service Type (Bar Chart)

# %%
plt.figure(figsize=(10, 6))
service_churn_pct = df_raw.groupby('InternetService')['Churn'].value_counts(normalize=True).unstack() * 100

ax = sns.countplot(data=df_raw, x='InternetService', hue='Churn', palette=['#2ECC71', '#E74C3C'])
plt.title("Customer Churn by Internet Service Type", fontsize=14, weight='bold')
plt.xlabel("Internet Service Type", fontsize=12)
plt.ylabel("Customer Count", fontsize=12)
plt.legend(title="Churn", labels=['Retained (No)', 'Churned (Yes)'])

print("\nInternet Service Churn Rates:")
for service in service_churn_pct.index:
    pct = service_churn_pct.loc[service, 'Yes']
    print(f"- {service}: {pct:.2f}% Churn Rate")

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "04_churn_by_internet_service.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Fiber Optic customers show a massive churn rate of 41.89%, while DSL is at 18.96% and No Internet is 7.40%. This is highly alarming since Fiber Optic is our premium high-speed offering. This indicates potential quality issues, pricing mismatches, or poor tech support for Fiber Optic subscribers.

# %% [markdown]
# ### 4. Churn by Tenure (Histogram of Churned vs Retained)

# %%
plt.figure(figsize=(12, 6))
sns.histplot(data=df_raw, x='tenure', hue='Churn', element='step', stat='count',
             common_norm=False, palette=['#2ECC71', '#E74C3C'], kde=True, bins=36)
plt.title("Distribution of Customer Tenure: Churned vs Retained", fontsize=14, weight='bold')
plt.xlabel("Tenure (Months)", fontsize=12)
plt.ylabel("Customer Count", fontsize=12)
plt.legend(title="Churn", labels=['Churned (Yes)', 'Retained (No)'])

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "05_churn_by_tenure.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > New customers (tenure < 12 months) are at the highest risk, with churn heavily concentrated in the very first 1-5 months. As tenure increases, churn drops dramatically, highlighting that customer relationship stability spikes once a subscriber crosses the 12-month milestone.

# %% [markdown]
# ### 5. Churn by Monthly Charges (Boxplot Comparing Statuses)

# %%
plt.figure(figsize=(10, 6))
sns.boxplot(data=df_raw, x='Churn', y='MonthlyCharges', palette=['#2ECC71', '#E74C3C'], hue='Churn', legend=False)
plt.title("Monthly Charges Distribution: Retained vs Churned", fontsize=14, weight='bold')
plt.xlabel("Customer Churn Status", fontsize=12)
plt.ylabel("Monthly Charges ($)", fontsize=12)
plt.xticks([0, 1], ['Retained', 'Churned'])

# Print descriptive stats
print("\nDescriptive statistics for Monthly Charges by Churn Status:")
print(df_raw.groupby('Churn')['MonthlyCharges'].describe())

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "06_churn_by_monthly_charges.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Churned customers have a significantly higher median monthly charge ($79.65) compared to retained customers ($64.43). This strongly suggests that high-cost plans trigger financial fatigue or represent a price-to-value mismatch, prompting customers to look for cheaper competitors.

# %% [markdown]
# ### 6. Churn by Payment Method (Bar Chart)

# %%
plt.figure(figsize=(12, 6))
payment_churn_pct = df_raw.groupby('PaymentMethod')['Churn'].value_counts(normalize=True).unstack() * 100

ax = sns.countplot(data=df_raw, y='PaymentMethod', hue='Churn', palette=['#2ECC71', '#E74C3C'])
plt.title("Customer Churn by Payment Method", fontsize=14, weight='bold')
plt.xlabel("Customer Count", fontsize=12)
plt.ylabel("Payment Method", fontsize=12)
plt.legend(title="Churn", labels=['Retained (No)', 'Churned (Yes)'])

print("\nPayment Method Churn Rates:")
for method in payment_churn_pct.index:
    pct = payment_churn_pct.loc[method, 'Yes']
    print(f"- {method}: {pct:.2f}% Churn Rate")

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "07_churn_by_payment_method.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Customers paying via "Electronic check" display a massive churn rate of 45.29%, far exceeding other payment options (Credit card, Bank transfer, and Mailed check which are all under 17%). Electronic check represents manual billing friction; encouraging automated autopay methods will drive retention.

# %% [markdown]
# ### 7. Correlation Heatmap of Cleaned Features

# %%
# We select a subset of highly interpretable features for the heatmap to avoid a cluttered visual.
numerical_cols = ['tenure', 'MonthlyCharges', 'TotalCharges', 'Churn', 'Partner', 'Dependents', 
                  'PhoneService', 'PaperlessBilling', 'OnlineSecurity', 'TechSupport']

corr_matrix = df_clean[numerical_cols].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=.5, vmin=-1, vmax=1)
plt.title("Correlation Matrix of Key Customer Features", fontsize=14, weight='bold')

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "08_correlation_heatmap.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Tenure has a strong negative correlation with churn (-0.35), meaning longer-term customers are much less likely to leave. Conversely, MonthlyCharges and PaperlessBilling are positively correlated with churn, while OnlineSecurity and TechSupport show negative correlations (highly protective services).

# %% [markdown]
# ### 8. Feature Importance Preview (Correlation with Churn)

# %%
# Calculate correlation of all features with the target column 'Churn' and sort them
churn_corr = df_clean.corr()['Churn'].sort_values()
# Exclude the 'Churn' self-correlation itself
churn_corr_filtered = churn_corr.drop('Churn')

plt.figure(figsize=(12, 8))
colors = ['#E74C3C' if val > 0 else '#2ECC71' for val in churn_corr_filtered.values]
sns.barplot(x=churn_corr_filtered.values, y=churn_corr_filtered.index, palette=colors, hue=churn_corr_filtered.index, legend=False)
plt.title("Feature Correlation with Customer Churn Status", fontsize=14, weight='bold')
plt.xlabel("Pearson Correlation Coefficient", fontsize=12)
plt.ylabel("Features", fontsize=12)

plt.tight_layout()
chart_path = os.path.join("reports", "charts", "09_feature_correlation_with_churn.png")
plt.savefig(chart_path, dpi=300)
print(f"Chart saved to: {chart_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Month-to-month contracts and Electronic check are the strongest positive indicators of churn risk. On the other hand, long tenure, two-year contracts, and security/backup/tech support packages are the strongest indicators of retention.

# %% [markdown]
# ### 9. Revenue at Risk Analysis

# %%
# Monthly revenue calculations
total_monthly_rev = df_raw['MonthlyCharges'].sum()
churned_monthly_rev = df_raw[df_raw['Churn'] == 'Yes']['MonthlyCharges'].sum()
churn_rev_percentage = (churned_monthly_rev / total_monthly_rev) * 100
annual_loss_proj = churned_monthly_rev * 12

print("\n==================================================")
print("              REVENUE AT RISK REPORT              ")
print("==================================================")
print(f"Total Portfolio Monthly Revenue:          ${total_monthly_rev:,.2f}")
print(f"Monthly Revenue Lost to Churned:          ${churned_monthly_rev:,.2f} ({churn_rev_percentage:.2f}%)")
print(f"Annual Revenue Loss Projection:           ${annual_loss_proj:,.2f}")
print("==================================================")
print(f"Churn is causing an estimated ${churned_monthly_rev:,.2f} loss per month.")
print("==================================================")

# %% [markdown]
# > **Business Insight:**
# > Churn represents a severe financial drain, leaking $139,130.85 per month which scales to an annual revenue loss projection of $1.67 Million. Every 1% reduction in churn will recover approximately $16,700 in annual revenue.

# %% [markdown]
# ### 10. Customer Segments Summary (Contract × Churn Status)

# %%
segment_summary = df_raw.groupby(['Contract', 'Churn']).agg(
    CustomerCount=('customerID', 'count'),
    TotalMonthlyCharges=('MonthlyCharges', 'sum'),
    AverageMonthlyCharges=('MonthlyCharges', 'mean')
).reset_index()

# Add percentage of contract type
contract_totals = df_raw['Contract'].value_counts()
segment_summary['ContractTotal'] = segment_summary['Contract'].map(contract_totals)
segment_summary['SegmentPercentage'] = (segment_summary['CustomerCount'] / segment_summary['ContractTotal']) * 100

print("\n--- Customer Segment Summary (Contract x Churn) ---")
print(segment_summary.to_string(index=False))

# %% [markdown]
# > **Business Insight:**
# > High-paying monthly contract customers account for the bulk of churned revenue. Month-to-month churners pay an average of $73.02/month, representing premium tier losses. Retaining even a fraction of this segment using contract upgrades will yield immediate top-line growth.

# %% [markdown]
# ---
# ## ✅ Notebook Complete
# 
# **Summary of Accomplishments:**
# 1. Loaded raw and preprocessed datasets.
# 2. Generated 8 custom-styled visual charts using HSL-equivalent red/green color codes (#E74C3C and #2ECC71).
# 3. Exported all plots to the `reports/charts/` directory as publication-quality PNGs.
# 4. Computed precise billing and contract-specific churn rates showing monthly billing (42.71% churn) and Fiber optic service (41.89% churn) as primary critical exposure areas.
# 5. Conducted a financial Revenue at Risk audit identifying $139,130.85/month ($1.67M annually) leaking due to churned subscribers.
# 6. Built a contract-level segment audit showing the average monthly value of lost customers is $73.02.
