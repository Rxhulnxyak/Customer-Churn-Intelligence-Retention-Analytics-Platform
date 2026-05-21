# Executive Business Intelligence & Targeted Retention Report

**Prepared by:** Senior Data Analyst & ML Engineer  
**Date:** May 21, 2026  
**Subject:** Predictive Portfolio Churn Audit & Retention ROI Framework

---

## 📈 Executive Summary

A comprehensive portfolio review of our 7,043 active and historical subscriber accounts reveals a critical exposure: **26.54% of our subscribers have churned historically**. This churn leakage drains **$139,130.85 per month** from our recurring revenue stream, representing an annualized revenue leak of **$1.67 Million**. 

To mitigate this loss, we have developed a predictive machine learning platform that scores every customer's churn risk, segments them using an adapted RFM (Recency, Frequency, Monetary) framework, and deploys targeted retention recommendations. 

Through proactive retention outreach directed at our highest-risk subscribers, we project a **2,711.23% campaign ROI**, recovering **$271,787.97 in annualized revenue** from our high-risk accounts with a modest $9,700 marketing budget.

---

## 🔍 Key Portfolio Insights

### 1. The Billing Friction: Month-to-Month Contracts
> [!IMPORTANT]
> **Subscribers on Month-to-Month contracts exhibit a staggering 42.71% churn rate**, compared to just 11.27% for One-Year contracts and 2.83% for Two-Year contracts. Month-to-month accounts represent transaction instability. Transitioning these subscribers to annual agreements is our highest-priority retention tactic.

### 2. High-Speed fiber Optic Risk
> [!WARNING]
> **Fiber Optic customers display an alarming churn rate of 41.89%**, while DSL is stable at 18.96%. Since Fiber Optic represents our premium tier, high churn here indicates price-to-value friction, connection stability issues, or competitor poaching.

### 3. Electronic Check Payment manual friction
> [!NOTE]
> **Customers paying via Electronic Check churn at 45.29%**, compared to under 17% for Credit Card, Bank Transfer, or Mailed Check. Manual payment models introduce monthly billing friction. Transitioning customers to automatic billing will immediately reduce churn.

### 4. Vulnerability in First 12 Months
> [!TIP]
> **New customers (tenure < 12 months) show a severe churn rate of 47.68%**. Relationship stability dramatically improves after the first year. A structured customer onboarding experience is crucial during the first 90 days.

---

## ⚙️ The Action Recommendation Engine

We have built a rule-based expert recommendation engine that evaluates each customer's specific subscription profile to generate prescriptive operational actions:

```
                  +-----------------------------------------+
                  |         Evaluate Customer Risk          |
                  +-----------------------------------------+
                                       |
                   Is Risk > 70% and Month-to-Month?
                                  /         \
                             [YES]           [NO]
                             /                  \
              "Offer annual contract       Is Risk > 70% & Tenure < 12?
              upgrade with 20% disc"       /                      \
                                      [YES]                       [NO]
                                      /                              \
                           "Assign dedicated             Is Risk > 50% & Monthly Charges > $70?
                           onboarding support"           /                                  \
                                                    [YES]                                   [NO]
                                                    /                                          \
                                         "Offer loyalty pricing or                 Is Risk > 40% & No Tech Support?
                                         service bundle discount"                  /                              \
                                                                              [YES]                               [NO]
                                                                              /                                      \
                                                                 "Offer free TechSupport            "Send re-engagement
                                                                 trial for 3 months"                email campaign"
```

---

## 💰 Targeted Campaign Financial ROI Model

Rather than executing expensive, blanket marketing campaigns, we utilize our ML model's risk scores to direct campaigns only toward customers classified as **High Risk** (churn probability > 70%).

### Financial Projections:
* **Target Audience Size (High Risk Accounts):** 970 subscribers
* **Unit Marketing Cost (Administrative + Incentive):** $10.00 / account
* **Total Direct Campaign Budget:** **$9,700.00**
* **Target Success Rate (Conversion):** 30.0%
* **Projected Customers Retained:** 291 subscribers
* **Annualized High Risk Revenue Recovered:** **$281,487.97**
* **Net Financial Value (Net Campaign Profit):** **$271,787.97**
* **Targeted Campaign ROI:** **2,711.23%**

---

## 🛠️ Strategic Recommendations for Leadership

1. **Strategic Contract Upgrades:** Implement an automated prompt offering month-to-month subscribers a 20% discount if they upgrade to an annual agreement.
2. **Fiber Optic Service Quality Audit:** Direct product and tech teams to execute a comprehensive diagnostic review of Fiber Optic services to resolve connection dropouts and support lag.
3. **Autopay Incentives:** Deliver a one-time $5 bill credit to any customer transitioning from Manual Electronic Checks to Autopay (Credit Card or Bank Transfer).
4. **Onboarding Support Playbook:** Define a specialized onboarding playbook for new subscribers in their first 90 days, assigning a dedicated support team to check in during months 1, 3, and 6.
5. **Utility Bundling:** Bundle online security, tech support, and backup services into standard packages, as subscribers with 4+ utilities exhibit a churn rate of less than 5%.
