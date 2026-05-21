# 📊 Customer Churn Intelligence & Retention Analytics Platform

> An enterprise-grade, end-to-end data science and machine learning ecosystem that predicts customer churn, identifies strategic risk drivers, and delivers targeted business recommendations to maximize marketing ROI.

### 🌐 [Live Interactive Dashboard Demo](https://customer-churn-intelligence-retention-analytics-platform-j5ma8.streamlit.app/)

[![Python Version](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)](https://www.python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.4-orange?style=for-the-badge&logo=scikit-learn)](https://scikit-learn.org)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0-red?style=for-the-badge)](https://xgboost.readthedocs.io)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.34-red?style=for-the-badge&logo=streamlit)](https://streamlit.io)
[![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-yellow?style=for-the-badge&logo=power-bi)](https://powerbi.microsoft.com)
[![SQL](https://img.shields.io/badge/SQL-Advanced_Queries-lightgrey?style=for-the-badge&logo=mysql)]()

---

## 🎯 Project Objective (Why this project stands out)

In contractual business models, customer acquisition costs are recovered over time. When subscribers leave prematurely, profitability is severely impacted. **This project solves a real-world corporate challenge:** transitioning analytics from standard retrospective reporting to proactive predictive modeling.

By analyzing the IBM Telco Customer Churn dataset (7,043 accounts), I built a robust machine learning pipeline and a custom rule-based recommendation engine. This framework establishes a targeted retention outreach program that yields an estimated **2,869% marketing ROI**, proving the direct financial value of Data Science to business stakeholders.

---

## 🛠️ Technical Architecture & Skills Demonstrated

This repository demonstrates my ability to build **end-to-end data products**, from raw data ingestion to an interactive web application.

| Skill Domain | Technologies & Techniques Applied |
|---|---|
| **Data Engineering & Preprocessing** | `Pandas`, `NumPy`, One-Hot Encoding, Outlier Handling, Missing Value Imputation |
| **Exploratory Data Analysis (EDA)** | `Matplotlib`, `Seaborn`, Custom premium visualizations, Correlation matrices |
| **Advanced Analytics** | Cohort Survival Analysis, RFM-Style Customer Segmentation |
| **Machine Learning Pipeline** | `Scikit-Learn`, `XGBoost`, `StandardScaler`, `GridSearchCV` (Hyperparameter Tuning) |
| **Predictive Modeling** | Logistic Regression, Random Forest, XGBoost, ROC-AUC, Precision/Recall optimization |
| **Business Intelligence (BI)** | Executive Dashboards, Advanced SQL Queries (CTEs, Window Functions), Power BI DAX |
| **Web Development & Deployment** | `Streamlit`, `Plotly`, Real-time model inference, Interactive UI/UX design |

---

## 🚀 Key Features

1. **Automated ML Pipeline:** Complete data cleaning, feature engineering, and model training workflow with hyperparameter tuning. The final optimized **Random Forest** model achieves an **84.48% ROC-AUC score**.
2. **Business Action Engine:** Translates raw ML probabilities into actionable strategies. A rule-based system maps customer profiles (e.g., tenure, contract, billing) to specific retention actions (e.g., "Offer 20% annual discount", "Free Tech Support Trial").
3. **Financial ROI Simulator:** Calculates the direct financial impact of the ML model by estimating the cost of marketing campaigns vs. the premium revenue recovered from saving high-risk customers.
4. **Interactive Web Application:** A beautifully designed Streamlit app featuring an Executive Dashboard, a Customer Risk Explorer, and a Real-Time Churn Predictor.
5. **Data Warehouse SQL Analytics:** 15 advanced SQL queries designed for a modern data warehouse, answering complex business questions regarding LTV (Lifetime Value), cohort survival, and service bundling.

---

## 📈 Key Business Insights Discovered

* **Contract Vulnerability:** Month-to-month contracts have a severe churn rate of **42.71%**, compared to just **2.83%** for two-year contracts.
* **Service Friction:** Premium Fiber Optic internet customers churn at a high rate of **41.89%**, indicating a massive price-to-value mismatch or quality-of-service issue.
* **Onboarding Crisis:** Customers in their first 12 months show a high churn rate of **47.68%**. Establishing a first-year customer success program is critical.
* **Payment Method Attrition:** Manual Electronic Check payments carry a **45.29%** churn rate. Transitioning these users to Autopay significantly reduces churn.

---

## 💻 Project Structure

```text
Customer-Churn-Analytics/
│
├── data/
│   ├── raw/                # Raw IBM dataset (Downloaded via script)
│   └── processed/          # Cleaned data, RFM segmented data, ML scored data
│
├── notebooks/              # Jupyter Notebooks for step-by-step review
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda_analysis.ipynb
│   ├── 03_cohort_rfm_analysis.ipynb
│   ├── 04_churn_prediction_model.ipynb
│   └── 05_business_insights.ipynb
│
├── sql/
│   └── churn_analysis_queries.sql    # 15 advanced analytics SQL queries
│
├── dashboard/
│   └── power_bi_instructions.md      # Blueprint and DAX for PowerBI
│
├── app/
│   ├── streamlit_app.py              # The interactive web dashboard application
│   └── model/                        # Serialized ML artifacts (.pkl files)
│
├── reports/
│   ├── business_insights_report.md   # Executive markdown report
│   └── charts/                       # 14 high-impact visual plots generated by EDA
│
├── README.md
└── requirements.txt
```

---

## ⚙️ How to Run the Project Locally

### 1. Clone the Repository
```bash
git clone https://github.com/Rxhulnxyak/Customer-Churn-Intelligence-Retention-Analytics-Platform.git
cd Customer-Churn-Intelligence-Retention-Analytics-Platform
```

### 2. Configure Virtual Environment & Install Dependencies
```bash
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Generate Data and Train Models
The repository includes automated scripts in the `scratch/` folder that were compiled into the Jupyter notebooks. To regenerate the datasets and ML models, run the notebooks in order `01` through `05` or execute the Python scripts.

### 4. Launch the Interactive Web Dashboard
```bash
streamlit run app/streamlit_app.py
```

The app will instantly launch in your browser at `http://localhost:8501`.

---

## 👨‍💻 About Me

This project was built to showcase my ability to solve **end-to-end business problems** using advanced data science, machine learning, and software engineering principles. I specialize in turning raw data into interactive, actionable tools that drive revenue and operational efficiency.

**Open to Data Science, Machine Learning, and Data Analytics opportunities.**

* [GitHub Profile](https://github.com/Rxhulnxyak)
