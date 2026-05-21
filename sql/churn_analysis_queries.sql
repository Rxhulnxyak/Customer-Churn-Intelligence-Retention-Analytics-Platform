-- ==============================================================================
-- 📊 Customer Churn Intelligence & Retention Analytics Platform
-- SQL Analytics & Data Warehouse Queries
-- ==============================================================================

-- 1. OVERALL CHURN METRICS
-- Calculate the top-level churn rate, total customers, and revenue lost
SELECT 
    COUNT(customerID) as Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as Churned_Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 2) as Monthly_Revenue_Lost
FROM telco_churn_raw;

-- 2. CHURN BY CONTRACT TYPE
-- Identify churn vulnerability across contract lengths
SELECT 
    Contract,
    COUNT(customerID) as Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as Churned,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM telco_churn_raw
GROUP BY Contract
ORDER BY Churn_Rate_Pct DESC;

-- 3. INTERNET SERVICE VULNERABILITY
-- Fiber optic vs DSL churn rates
SELECT 
    InternetService,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct,
    ROUND(AVG(MonthlyCharges), 2) as Avg_Monthly_Bill
FROM telco_churn_raw
GROUP BY InternetService
ORDER BY Churn_Rate_Pct DESC;

-- 4. TENURE COHORT ANALYSIS
-- Using CASE to create cohorts and evaluate churn in early lifecycle vs mature customers
SELECT 
    CASE 
        WHEN tenure <= 12 THEN '01. Year 1 (0-12m)'
        WHEN tenure <= 24 THEN '02. Year 2 (13-24m)'
        WHEN tenure <= 36 THEN '03. Year 3 (25-36m)'
        WHEN tenure <= 48 THEN '04. Year 4 (37-48m)'
        WHEN tenure <= 60 THEN '05. Year 5 (49-60m)'
        ELSE '06. Year 5+ (60m+)'
    END AS Tenure_Cohort,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM telco_churn_raw
GROUP BY 
    CASE 
        WHEN tenure <= 12 THEN '01. Year 1 (0-12m)'
        WHEN tenure <= 24 THEN '02. Year 2 (13-24m)'
        WHEN tenure <= 36 THEN '03. Year 3 (25-36m)'
        WHEN tenure <= 48 THEN '04. Year 4 (37-48m)'
        WHEN tenure <= 60 THEN '05. Year 5 (49-60m)'
        ELSE '06. Year 5+ (60m+)'
    END
ORDER BY Tenure_Cohort;

-- 5. PAYMENT FRICTION
-- Evaluate churn based on payment method (manual vs auto)
SELECT 
    PaymentMethod,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM telco_churn_raw
GROUP BY PaymentMethod
ORDER BY Churn_Rate_Pct DESC;

-- 6. VALUE SENSITIVITY (HIGH BILLING CHURN)
-- Compare average monthly charges between churned and retained customers
SELECT 
    Churn,
    ROUND(AVG(MonthlyCharges), 2) as Avg_Monthly_Charge,
    ROUND(MIN(MonthlyCharges), 2) as Min_Charge,
    ROUND(MAX(MonthlyCharges), 2) as Max_Charge
FROM telco_churn_raw
GROUP BY Churn;

-- 7. TECH SUPPORT DEFICIT
-- Impact of lacking technical support on churn
SELECT 
    TechSupport,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM telco_churn_raw
WHERE InternetService != 'No'
GROUP BY TechSupport
ORDER BY Churn_Rate_Pct DESC;

-- 8. MONTH-TO-MONTH & FIBER OPTIC "DANGER ZONE"
-- Isolating the highest risk segment
SELECT 
    COUNT(customerID) as Danger_Zone_Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 2) as Revenue_Lost_This_Segment
FROM telco_churn_raw
WHERE Contract = 'Month-to-month' AND InternetService = 'Fiber optic';

-- 9. SERVICE BUNDLING IMPACT
-- Calculate number of services and map to churn
WITH CustomerServices AS (
    SELECT 
        customerID,
        Churn,
        (CASE WHEN PhoneService = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN MultipleLines = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN InternetService != 'No' THEN 1 ELSE 0 END) +
        (CASE WHEN OnlineSecurity = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN OnlineBackup = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN DeviceProtection = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN TechSupport = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN StreamingTV = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN StreamingMovies = 'Yes' THEN 1 ELSE 0 END) as Total_Services
    FROM telco_churn_raw
)
SELECT 
    Total_Services,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM CustomerServices
GROUP BY Total_Services
ORDER BY Total_Services;

-- 10. SENIOR CITIZEN VULNERABILITY
SELECT 
    SeniorCitizen,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM telco_churn_raw
GROUP BY SeniorCitizen;

-- 11. DEPENDENTS & PARTNERS (FAMILY EFFECT)
SELECT 
    Partner,
    Dependents,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM telco_churn_raw
GROUP BY Partner, Dependents
ORDER BY Churn_Rate_Pct DESC;

-- 12. HIGH-VALUE CHURNERS (TOP 10% MONTHLY BILL)
WITH RankedCustomers AS (
    SELECT 
        customerID, 
        Churn, 
        MonthlyCharges,
        PERCENT_RANK() OVER(ORDER BY MonthlyCharges DESC) as charge_percentile
    FROM telco_churn_raw
)
SELECT 
    COUNT(customerID) as Top_10_Percent_Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM RankedCustomers
WHERE charge_percentile <= 0.10;

-- 13. RETENTION LTV (LIFETIME VALUE)
-- Total charges recovered from retained customers vs churned
SELECT 
    Churn,
    COUNT(customerID) as Customers,
    ROUND(AVG(CAST(NULLIF(TotalCharges, ' ') AS FLOAT)), 2) as Avg_LTV,
    ROUND(SUM(CAST(NULLIF(TotalCharges, ' ') AS FLOAT)), 2) as Total_LTV_Segment
FROM telco_churn_raw
GROUP BY Churn;

-- 14. PAPERLESS BILLING EFFECT
SELECT 
    PaperlessBilling,
    COUNT(customerID) as Customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customerID) * 100, 2) as Churn_Rate_Pct
FROM telco_churn_raw
GROUP BY PaperlessBilling;

-- 15. CUSTOMER ATTRITION WINDOW (SURVIVAL PROBABILITY)
-- What % of all churners leave within the first X months?
WITH ChurnedOnly AS (
    SELECT tenure FROM telco_churn_raw WHERE Churn = 'Yes'
)
SELECT 
    tenure as Months_Before_Churn,
    COUNT(*) as Customers_Lost,
    SUM(COUNT(*)) OVER (ORDER BY tenure) as Cumulative_Loss,
    ROUND(CAST(SUM(COUNT(*)) OVER (ORDER BY tenure) AS FLOAT) / (SELECT COUNT(*) FROM ChurnedOnly) * 100, 2) as Cumulative_Pct_Of_Total_Churn
FROM ChurnedOnly
GROUP BY tenure
ORDER BY tenure;
