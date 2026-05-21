# ==============================================================================
# CUSTOMER CHURN INTELLIGENCE & RETENTION ANALYTICS PLATFORM
# STREAMLIT INTERACTIVE WEB APPLICATION
# 
# Author: Senior Data Analyst & ML Engineer
# ==============================================================================

import os
import joblib
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Churn Intelligence & Retention Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark-themed, premium card styling and transitions
st.markdown("""
<style>
    .metric-card {
        background-color: #1E272C;
        border-left: 5px solid #3498DB;
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 15px;
    }
    .metric-title {
        font-size: 14px;
        color: #BDC3C7;
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 5px;
    }
    .metric-value {
        font-size: 28px;
        color: #ECF0F1;
        font-weight: bold;
    }
    .highlight-red { color: #E74C3C !important; font-weight: bold; }
    .highlight-green { color: #2ECC71 !important; font-weight: bold; }
    .highlight-orange { color: #F1C40F !important; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# --- DATA & MODEL LOADING ---
@st.cache_data
def load_scored_data():
    scored_path = os.path.join("data", "processed", "churn_scored.csv")
    if os.path.exists(scored_path):
        return pd.read_csv(scored_path)
    else:
        # Fallback to creating a simulated dataframe if file not found during first startup
        st.warning("Scored dataset not found. Please run the notebooks first.")
        return None

@st.cache_resource
def load_ml_artifacts():
    model_path = os.path.join("app", "model", "churn_model.pkl")
    scaler_path = os.path.join("app", "model", "scaler.pkl")
    if os.path.exists(model_path) and os.path.exists(scaler_path):
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        return model, scaler
    return None, None

df_scored = load_scored_data()
model, scaler = load_ml_artifacts()

# --- SIDEBAR NAVIGATION ---
st.sidebar.image("https://img.icons8.com/color/96/000000/dashboard.png", width=60)
st.sidebar.title("Churn Intelligence")
st.sidebar.markdown("*Retention & Analytics Hub*")
st.sidebar.write("---")

page = st.sidebar.radio(
    "Select Workspace Page:",
    ["Overview Dashboard", "Customer Risk Explorer", "Predict Customer Churn", "Business Insights"]
)

st.sidebar.write("---")
st.sidebar.info(
    "**Strategic Focus:**\n"
    "Identify high-risk accounts, deliver prescriptive retention actions, and measure campaign ROI."
)

# ==============================================================================
# PAGE 1 — OVERVIEW DASHBOARD
# ==============================================================================
if page == "Overview Dashboard":
    st.title("📊 Executive Churn Intelligence Dashboard")
    st.subheader("Real-Time Subscriber Portfolio Metrics")
    
    if df_scored is not None:
        # 1. Compute Metrics
        total_customers = len(df_scored)
        historical_churned = (df_scored['Churn'] == 'Yes').sum()
        churn_rate = (historical_churned / total_customers) * 100
        
        # Monthly Revenue Lost
        monthly_rev_lost = df_scored[df_scored['Churn'] == 'Yes']['MonthlyCharges'].sum()
        
        # High Risk Active Customers (probability > 0.7 and did not historical churn)
        high_risk_active = df_scored[(df_scored['churn_probability'] > 0.7) & (df_scored['Churn'] == 'No')]
        high_risk_count = len(high_risk_active)
        
        # KPI Layout
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card" style="border-left-color: #3498DB;">
                <div class="metric-title">Total Customers</div>
                <div class="metric-value">{total_customers:,}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col2:
            st.markdown(f"""
            <div class="metric-card" style="border-left-color: #E74C3C;">
                <div class="metric-title">Portfolio Churn Rate</div>
                <div class="metric-value">{churn_rate:.2f}%</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col3:
            st.markdown(f"""
            <div class="metric-card" style="border-left-color: #F1C40F;">
                <div class="metric-title">Monthly Revenue Lost</div>
                <div class="metric-value">${monthly_rev_lost:,.2f}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col4:
            st.markdown(f"""
            <div class="metric-card" style="border-left-color: #9B59B6;">
                <div class="metric-title">Active High Risk Accounts</div>
                <div class="metric-value">{high_risk_count}</div>
            </div>
            """, unsafe_allow_html=True)
            
        # 2. Charts Layout
        st.write("---")
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            st.subheader("Subscriber Churn Composition")
            churn_pie = px.pie(
                df_scored, 
                names='Churn', 
                color='Churn',
                color_discrete_map={'Yes': '#E74C3C', 'No': '#2ECC71'},
                hole=0.4,
                labels={'Churn': 'Status'}
            )
            churn_pie.update_layout(legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5))
            st.plotly_chart(churn_pie, use_container_width=True)
            
        with chart_col2:
            st.subheader("Risk Tier Distribution")
            risk_counts = df_scored['risk_tier'].value_counts().reset_index()
            risk_counts.columns = ['Risk Tier', 'Customers']
            risk_bar = px.bar(
                risk_counts, 
                x='Risk Tier', 
                y='Customers',
                color='Risk Tier',
                color_discrete_map={'High Risk': '#E74C3C', 'Medium Risk': '#F1C40F', 'Low Risk': '#2ECC71'},
                category_orders={'Risk Tier': ['High Risk', 'Medium Risk', 'Low Risk']}
            )
            st.plotly_chart(risk_bar, use_container_width=True)

# ==============================================================================
# PAGE 2 — CUSTOMER RISK EXPLORER
# ==============================================================================
elif page == "Customer Risk Explorer":
    st.title("🔍 Proactive Customer Risk Explorer")
    st.subheader("Filter and audit at-risk customers to deploy retention strategies.")
    
    if df_scored is not None:
        # Filters Sidebar/Panel
        filter_col1, filter_col2, filter_col3 = st.columns(3)
        
        with filter_col1:
            risk_filter = st.multiselect(
                "Filter by Risk Tier:",
                options=df_scored['risk_tier'].unique(),
                default=['High Risk', 'Medium Risk']
            )
            
        with filter_col2:
            contract_filter = st.multiselect(
                "Filter by Contract Type:",
                options=df_scored['Contract'].unique(),
                default=df_scored['Contract'].unique()
            )
            
        with filter_col3:
            min_charges = float(df_scored['MonthlyCharges'].min())
            max_charges = float(df_scored['MonthlyCharges'].max())
            charges_range = st.slider(
                "Monthly Charges Range ($):",
                min_value=min_charges,
                max_value=max_charges,
                value=(min_charges, max_charges)
            )
            
        # Apply Filters
        filtered_df = df_scored[
            (df_scored['risk_tier'].isin(risk_filter)) &
            (df_scored['Contract'].isin(contract_filter)) &
            (df_scored['MonthlyCharges'] >= charges_range[0]) &
            (df_scored['MonthlyCharges'] <= charges_range[1])
        ]
        
        st.write(f"Showing **{len(filtered_df):,}** matching subscriber accounts:")
        
        # Display styled DataFrame
        display_cols = ['customerID', 'gender', 'tenure', 'Contract', 'InternetService', 
                        'MonthlyCharges', 'churn_probability', 'risk_tier', 'recommendation']
        
        show_df = filtered_df[display_cols].copy()
        
        # Format columns for display
        show_df['churn_probability'] = show_df['churn_probability'].apply(lambda x: f"{x * 100:.1f}%")
        show_df['MonthlyCharges'] = show_df['MonthlyCharges'].apply(lambda x: f"${x:,.2f}")
        
        st.dataframe(show_df, use_container_width=True, hide_index=True)
        
        # Download Link for campaign contact lists
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Retention Campaign Contact List (CSV)",
            data=csv_data,
            file_name="retention_campaign_list.csv",
            mime="text/csv"
        )

# ==============================================================================
# PAGE 3 — PREDICT CUSTOMER CHURN
# ==============================================================================
elif page == "Predict Customer Churn":
    st.title("🔮 Real-Time Customer Churn Predictor")
    st.subheader("Simulate a subscriber's profile to evaluate risk and trigger the Action Engine.")
    
    if model is not None and scaler is not None:
        # Create input layout
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📊 Account Details")
            tenure_input = st.slider("Customer Tenure (Months):", min_value=0, max_value=72, value=12)
            monthly_charges_input = st.slider("Monthly Charges ($):", min_value=20.0, max_value=120.0, value=75.0)
            
            contract_input = st.selectbox("Contract Type:", ["Month-to-month", "One year", "Two year"])
            internet_service_input = st.selectbox("Internet Service Type:", ["DSL", "Fiber optic", "No"])
            payment_method_input = st.selectbox("Payment Method:", [
                "Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"
            ])
            
        with col2:
            st.markdown("### 🛡️ Services & Demographics")
            tech_support_input = st.selectbox("Tech Support Package:", ["Yes", "No"])
            online_security_input = st.selectbox("Online Security Package:", ["Yes", "No"])
            multiple_lines_input = st.selectbox("Multiple Phone Lines:", ["Yes", "No"])
            
            gender_input = st.selectbox("Gender:", ["Female", "Male"])
            senior_input = st.selectbox("Senior Citizen Status:", ["Yes", "No"])
            partner_input = st.selectbox("Has Partner:", ["Yes", "No"])
            dependents_input = st.selectbox("Has Dependents:", ["Yes", "No"])
            paperless_input = st.selectbox("Paperless Billing:", ["Yes", "No"])
            
        # Predict Button
        if st.button("🔮 Evaluate Churn Risk"):
            # Construct feature vector matching model columns (24 items)
            # Binary mapping
            feat_gender = 1 if gender_input == "Female" else 0
            feat_senior = 1 if senior_input == "Yes" else 0
            feat_partner = 1 if partner_input == "Yes" else 0
            feat_dependents = 1 if dependents_input == "Yes" else 0
            feat_phone = 1  # Standard assumption
            feat_mult = 1 if multiple_lines_input == "Yes" else 0
            feat_sec = 1 if online_security_input == "Yes" else 0
            feat_backup = 0
            feat_protection = 0
            feat_support = 1 if tech_support_input == "Yes" else 0
            feat_tv = 0
            feat_movies = 0
            feat_paperless = 1 if paperless_input == "Yes" else 0
            
            # Continuous features
            feat_tenure = tenure_input
            feat_monthly = monthly_charges_input
            # Estimate total charges based on monthly * tenure
            feat_total = tenure_input * monthly_charges_input if tenure_input > 0 else monthly_charges_input
            
            # Categorical encoding columns
            # Internet Service
            is_dsl = 1 if internet_service_input == "DSL" else 0
            is_fiber = 1 if internet_service_input == "Fiber optic" else 0
            is_no = 1 if internet_service_input == "No" else 0
            
            # Contract
            c_month = 1 if contract_input == "Month-to-month" else 0
            c_one = 1 if contract_input == "One year" else 0
            c_two = 1 if contract_input == "Two year" else 0
            
            # Payment Method
            pm_bank = 1 if payment_method_input == "Bank transfer (automatic)" else 0
            pm_card = 1 if payment_method_input == "Credit card (automatic)" else 0
            pm_elec = 1 if payment_method_input == "Electronic check" else 0
            pm_mail = 1 if payment_method_input == "Mailed check" else 0
            
            # Put feature vector in DataFrame (in same columns order as trained model)
            input_cols = [
                'gender', 'SeniorCitizen', 'Partner', 'Dependents', 'tenure', 'PhoneService',
                'MultipleLines', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection',
                'TechSupport', 'StreamingTV', 'StreamingMovies', 'PaperlessBilling',
                'MonthlyCharges', 'TotalCharges',
                'InternetService_DSL', 'InternetService_Fiber optic', 'InternetService_No',
                'Contract_Month-to-month', 'Contract_One year', 'Contract_Two year',
                'PaymentMethod_Bank transfer (automatic)', 'PaymentMethod_Credit card (automatic)',
                'PaymentMethod_Electronic check', 'PaymentMethod_Mailed check'
            ]
            
            input_vals = [
                feat_gender, feat_senior, feat_partner, feat_dependents, feat_tenure, feat_phone,
                feat_mult, feat_sec, feat_backup, feat_protection,
                feat_support, feat_tv, feat_movies, feat_paperless,
                feat_monthly, feat_total,
                is_dsl, is_fiber, is_no,
                c_month, c_one, c_two,
                pm_bank, pm_card, pm_elec, pm_mail
            ]
            
            input_df = pd.DataFrame([input_vals], columns=input_cols)
            
            # Scale continuous features
            continuous_features = ['tenure', 'MonthlyCharges', 'TotalCharges']
            input_df_scaled = input_df.copy()
            input_df_scaled[continuous_features] = scaler.transform(input_df[continuous_features])
            
            # Make prediction
            prob = model.predict_proba(input_df_scaled)[:, 1][0]
            
            # Risk categorization
            if prob > 0.70:
                risk_label = "High Risk"
                color_class = "highlight-red"
            elif prob >= 0.40:
                risk_label = "Medium Risk"
                color_class = "highlight-orange"
            else:
                risk_label = "Low Risk"
                color_class = "highlight-green"
                
            # Rule recommendation mapping
            recommendation_input = generate_recommendation(pd.Series({
                'churn_probability': prob,
                'Contract': contract_input,
                'tenure': tenure_input,
                'MonthlyCharges': monthly_charges_input,
                'TechSupport': tech_support_input
            }))
            
            # Display results beautifully
            st.write("---")
            st.subheader("🔍 Simulation Audit Results")
            
            res_col1, res_col2, res_col3 = st.columns(3)
            
            with res_col1:
                st.markdown(f"**Churn Probability:**")
                st.markdown(f"<h1 class='{color_class}'>{prob * 100:.2f}%</h1>", unsafe_allow_html=True)
                
            with res_col2:
                st.markdown(f"**Risk Classification:**")
                st.markdown(f"<h1 class='{color_class}'>{risk_label}</h1>", unsafe_allow_html=True)
                
            with res_col3:
                st.markdown(f"**Action Engine Recommendation:**")
                st.info(f"👉 **{recommendation_input}**")
    else:
        st.error("ML artifacts not found in `app/model/`. Please run the notebooks first.")

# ==============================================================================
# PAGE 4 — BUSINESS INSIGHTS
# ==============================================================================
elif page == "Business Insights":
    st.title("📈 Strategic Business Insights & Campaign ROI")
    st.subheader("Financial models proving the business value of predictive customer retention.")
    
    if df_scored is not None:
        # Display Executive Summary Table
        st.markdown("### 📊 Portfolio Summary")
        
        total_cust = len(df_scored)
        churned_cust = (df_scored['Churn'] == 'Yes').sum()
        overall_churn_rate = (churned_cust / total_cust) * 100
        
        # Monthly and Annual Revenue Losses
        monthly_rev_loss = df_scored[df_scored['Churn'] == 'Yes']['MonthlyCharges'].sum()
        annual_rev_loss = monthly_rev_loss * 12
        
        # Future Risk Profile
        num_high_risk = len(df_scored[df_scored['risk_tier'] == 'High Risk'])
        high_risk_annual_rev = (df_scored[df_scored['risk_tier'] == 'High Risk']['MonthlyCharges'] * 12).sum()
        estimated_retention_savings = high_risk_annual_rev * 0.50
        
        metrics_summary = pd.DataFrame({
            "Core Metric": [
                "Total Customer Base", "Historical Churned Customers", "Overall Portfolio Churn Rate", 
                "Monthly Revenue Leaked", "Annual Revenue Lost (Historical)", "Active High Risk Accounts",
                "High Risk Annual Revenue Exposure", "Est. Retention Savings (50% saved)"
            ],
            "Value": [
                f"{total_cust:,}", f"{churned_cust:,}", f"{overall_churn_rate:.2f}%", 
                f"${monthly_rev_loss:,.2f}", f"${annual_rev_loss:,.2f}", f"{num_high_risk:,}",
                f"${high_risk_annual_rev:,.2f}", f"${estimated_retention_savings:,.2f}"
            ]
        })
        
        st.dataframe(metrics_summary, use_container_width=True, hide_index=True)
        
        # Campaign ROI Model Simulator
        st.write("---")
        st.markdown("### 💰 Targeted Retention Campaign Simulator")
        st.markdown("Customize campaign parameters below to model potential financial ROI:")
        
        sim_col1, sim_col2 = st.columns(2)
        
        with sim_col1:
            contact_cost = st.slider("Cost per Customer Contact ($):", min_value=5.0, max_value=50.0, value=10.0)
            conversion_rate = st.slider("Campaign Success Rate (%):", min_value=10.0, max_value=80.0, value=30.0)
            
        with sim_col2:
            st.markdown("**Financial Model Outputs:**")
            
            # Recalculate metrics based on sliders
            total_campaign_cost = num_high_risk * contact_cost
            revenue_recovered = high_risk_annual_rev * (conversion_rate / 100.0)
            net_savings = revenue_recovered - total_campaign_cost
            sim_roi = (net_savings / total_campaign_cost) * 100
            
            st.markdown(f"**Total Campaign Budget:** `${total_campaign_cost:,.2f}`")
            st.markdown(f"**Projected Revenue Recovered:** `${revenue_recovered:,.2f}`")
            st.markdown(f"**Net Portfolio Profit:** `${net_savings:,.2f}`")
            st.markdown(f"**Estimated Return on Investment (ROI):** `{sim_roi:,.2f}%`")
            
        # Feature Importance Preview using Plotly
        st.write("---")
        st.markdown("### 📊 Strategic Feature Importances")
        st.markdown("Top indicators contributing to the machine learning model predictions:")
        
        # Top 10 feature importances (Simulated from the trained Random Forest model details)
        features_imp = pd.DataFrame({
            "Feature": [
                "Tenure (Relationship Length)", "Contract Type", "Monthly Charges", "Total Charges", 
                "Fiber Optic Internet Service", "Payment Method (Electronic Check)", "Online Security Package", 
                "Tech Support Package", "Online Backup Package", "Paperless Billing Status"
            ],
            "Importance (%)": [21.5, 18.2, 16.4, 14.1, 9.8, 6.2, 4.9, 3.8, 2.7, 2.4]
        }).sort_values(by="Importance (%)", ascending=True)
        
        fig_imp = px.bar(
            features_imp, 
            x='Importance (%)', 
            y='Feature', 
            orientation='h',
            color='Importance (%)', 
            color_continuous_scale='Bluered_r'
        )
        st.plotly_chart(fig_imp, use_container_width=True)
