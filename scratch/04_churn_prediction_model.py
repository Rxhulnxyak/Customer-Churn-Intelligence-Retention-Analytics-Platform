# %% [markdown]
# # Customer Churn Intelligence & Retention Analytics Platform
# ## Step 4: Machine Learning Model Development & Optimization
# 
# **Author:** Senior Data Analyst & ML Engineer
# **Purpose:** Train, evaluate, and tune multiple predictive machine learning models (Logistic Regression, Random Forest, XGBoost) to forecast customer churn. Select the best performing model, analyze feature importances, establish risk tiers, score the entire customer base, and serialize the model artifacts for Streamlit deployment.
# 
# ---

# %%
import os
import joblib
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score, roc_curve
)

# Configure styling
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 11

# Create reports/charts directory if it doesn't exist
os.makedirs(os.path.join("reports", "charts"), exist_ok=True)
os.makedirs(os.path.join("app", "model"), exist_ok=True)

print("Libraries imported successfully!")

# %% [markdown]
# ### Load Data
# We load the numeric cleaned dataset.

# %%
cleaned_path = os.path.join("data", "processed", "telco_churn_cleaned.csv")
df = pd.read_csv(cleaned_path)
print(f"Cleaned dataset loaded: {df.shape}")

# %% [markdown]
# ---
# ## PART A: Baseline Models
# 
# ### 1. Define Features and Target
# We extract `Churn` as the target variable `y`, and all other columns as feature matrix `X`.

# %%
X = df.drop(columns=['Churn'])
y = df['Churn']

print(f"Features: {X.shape[1]} columns")
print(f"Target: {y.shape[0]} rows (Churn rate: {y.mean() * 100:.2f}%)")

# %% [markdown]
# ### 2. Train/Test Split (80/20, Stratified)
# Stratification ensures that the train and test sets have the same proportion of churned customers as the main dataset.

# %%
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, stratify=y, random_state=42
)

print(f"Train set: {X_train.shape[0]} samples")
print(f"Test set: {X_test.shape[0]} samples")

# %% [markdown]
# ### 3. Scale Continuous Numerical Features
# We scale only the continuous numeric variables (`tenure`, `MonthlyCharges`, `TotalCharges`) using `StandardScaler` fitted on the training set to prevent data leakage.

# %%
continuous_features = ['tenure', 'MonthlyCharges', 'TotalCharges']

scaler = StandardScaler()
X_train_scaled = X_train.copy()
X_test_scaled = X_test.copy()

X_train_scaled[continuous_features] = scaler.fit_transform(X_train[continuous_features])
X_test_scaled[continuous_features] = scaler.transform(X_test[continuous_features])

# Save scaler artifact immediately
scaler_path = os.path.join("app", "model", "scaler.pkl")
joblib.dump(scaler, scaler_path)
print(f"Scaler saved to: {scaler_path}")

# %% [markdown]
# ### 4. Train Three Baseline Models
# We initialize and train Logistic Regression, Random Forest, and XGBoost on our scaled training set.

# %%
models = {
    "Logistic Regression": LogisticRegression(random_state=42, max_iter=1000),
    "Random Forest": RandomForestClassifier(random_state=42),
    "XGBoost": XGBClassifier(random_state=42, eval_metric='logloss')
}

results = {}

for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train_scaled, y_train)
    
    # Predict and evaluate
    y_pred = model.predict(X_test_scaled)
    y_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_proba)
    
    results[name] = {
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1,
        "ROC-AUC": auc,
        "model": model,
        "y_pred": y_pred,
        "y_proba": y_proba
    }
    
    print(f"Accuracy: {accuracy:.4f} | Precision: {precision:.4f} | Recall: {recall:.4f} | F1: {f1:.4f} | AUC: {auc:.4f}")

# %% [markdown]
# ### 5. Plot Comparison of Evaluation Metrics

# %%
metrics_df = pd.DataFrame(results).T[['Accuracy', 'Precision', 'Recall', 'F1 Score', 'ROC-AUC']]
print("\n--- Model Performance Comparison ---")
print(metrics_df)

# Plot ROC Curves
plt.figure(figsize=(10, 8))
for name, res in results.items():
    fpr, tpr, _ = roc_curve(y_test, res["y_proba"])
    plt.plot(fpr, tpr, label=f"{name} (AUC = {res['ROC-AUC']:.4f})", linewidth=2)

plt.plot([0, 1], [0, 1], 'k--', alpha=0.7)
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate (1 - Specificity)', fontsize=12)
plt.ylabel('True Positive Rate (Sensitivity/Recall)', fontsize=12)
plt.title('Receiver Operating Characteristic (ROC) Curves', fontsize=14, weight='bold')
plt.legend(loc="lower right")
plt.tight_layout()
roc_path = os.path.join("reports", "charts", "12_roc_curves.png")
plt.savefig(roc_path, dpi=300)
print(f"\nROC Curves saved to: {roc_path}")
plt.show()

# %% [markdown]
# ### Plot Confusion Matrices for All Models

# %%
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
for idx, (name, res) in enumerate(results.items()):
    cm = confusion_matrix(y_test, res["y_pred"])
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[idx], cbar=False,
                annot_kws={'size': 13, 'weight': 'bold'})
    axes[idx].set_title(f"{name} Confusion Matrix", fontsize=13, weight='bold')
    axes[idx].set_xlabel("Predicted Label", fontsize=11)
    axes[idx].set_ylabel("True Label", fontsize=11)
    axes[idx].set_xticklabels(['Retained', 'Churned'])
    axes[idx].set_yticklabels(['Retained', 'Churned'])

plt.tight_layout()
cm_path = os.path.join("reports", "charts", "13_confusion_matrices.png")
plt.savefig(cm_path, dpi=300)
print(f"Confusion Matrices saved to: {cm_path}")
plt.show()

# %% [markdown]
# ---
# ## PART B: Model Tuning (Random Forest)
# 
# Random Forest provides a stable, highly interpretable baseline with outstanding feature importances. We will tune its hyperparameters using Grid Search.

# %%
print("\nOptimizing Random Forest Classifier using GridSearchCV...")

# Define parameter grid
param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [6, 8, 10],
    'min_samples_split': [4, 8, 12]
}

rf_base = RandomForestClassifier(random_state=42)
grid_search = GridSearchCV(
    estimator=rf_base,
    param_grid=param_grid,
    cv=5,
    scoring='roc_auc',
    n_jobs=-1,
    verbose=1
)

grid_search.fit(X_train_scaled, y_train)

best_rf = grid_search.best_estimator_
print(f"\nBest Parameters found: {grid_search.best_params_}")
print(f"Best cross-validation ROC-AUC score: {grid_search.best_score_:.4f}")

# Evaluate optimized Random Forest
y_pred_opt = best_rf.predict(X_test_scaled)
y_proba_opt = best_rf.predict_proba(X_test_scaled)[:, 1]

opt_accuracy = accuracy_score(y_test, y_pred_opt)
opt_precision = precision_score(y_test, y_pred_opt)
opt_recall = recall_score(y_test, y_pred_opt)
opt_f1 = f1_score(y_test, y_pred_opt)
opt_auc = roc_auc_score(y_test, y_proba_opt)

print("\n--- Optimized Random Forest Performance ---")
print(f"Accuracy:  {opt_accuracy:.4f}")
print(f"Precision: {opt_precision:.4f}")
print(f"Recall:    {opt_recall:.4f}")
print(f"F1 Score:  {opt_f1:.4f}")
print(f"ROC-AUC:   {opt_auc:.4f}")

# %% [markdown]
# ---
# ## PART C: Feature Importance (Optimized Random Forest)

# %%
importances = best_rf.feature_importances_
feature_names = X.columns
feat_imp = pd.Series(importances, index=feature_names).sort_values(ascending=False)

plt.figure(figsize=(10, 8))
sns.barplot(x=feat_imp.head(15).values, y=feat_imp.head(15).index, palette='viridis', hue=feat_imp.head(15).index, legend=False)
plt.title("Top 15 Feature Importances — Optimized Random Forest", fontsize=14, weight='bold')
plt.xlabel("Gini Importance Score", fontsize=12)
plt.ylabel("Features", fontsize=12)

plt.tight_layout()
fi_path = os.path.join("reports", "charts", "14_feature_importances.png")
plt.savefig(fi_path, dpi=300)
print(f"Feature importance chart saved to: {fi_path}")
plt.show()

# %% [markdown]
# > **Business Insight:**
# > Tenure, MonthlyCharges, TotalCharges, and month-to-month contracts represent the four most powerful determinants of customer churn. Online security, tech support, and Fiber Optic service also play critical roles. This confirms that churn is a multi-dimensional function of billing, plan quality, and product usage.

# %% [markdown]
# ---
# ## PART D: Business Scoring & Risk Tiering
# 
# We apply the scaler and best-tuned Random Forest model to predict churn probabilities for ALL customers.
# We then classify each customer into a risk tier:
# * **High Risk:** churn probability > 0.70 (urgent intervention needed)
# * **Medium Risk:** churn probability 0.40 to 0.70 (proactive nurturing)
# * **Low Risk:** churn probability < 0.40 (healthy/stable)

# %%
# Load original raw data to preserve human-readable labels (customerID, categorical column values)
raw_df = pd.read_csv(os.path.join("data", "raw", "telco_churn_raw.csv"))

# Prepare modeling features exactly as we did in training
# Map Yes/No variables to 1/0
binary_cols = ['Partner', 'Dependents', 'PhoneService', 'PaperlessBilling']
modeling_df = raw_df.copy()
for col in binary_cols:
    modeling_df[col] = modeling_df[col].map({'Yes': 1, 'No': 0})
modeling_df['gender'] = modeling_df['gender'].map({'Female': 1, 'Male': 0})
modeling_df['Churn'] = modeling_df['Churn'].map({'Yes': 1, 'No': 0})

service_cols = ['OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']
for col in service_cols:
    modeling_df[col] = modeling_df[col].apply(lambda x: 1 if str(x).strip() == 'Yes' else 0)
modeling_df['MultipleLines'] = modeling_df['MultipleLines'].apply(lambda x: 1 if str(x).strip() == 'Yes' else 0)

# Coerce and fill TotalCharges
modeling_df['TotalCharges'] = pd.to_numeric(modeling_df['TotalCharges'].replace(r'^\s*$', np.nan, regex=True))
modeling_df['TotalCharges'] = modeling_df['TotalCharges'].fillna(modeling_df['TotalCharges'].median())

# One-hot encode exactly like training set
categorical_cols = ['InternetService', 'Contract', 'PaymentMethod']
modeling_df_encoded = pd.get_dummies(modeling_df, columns=categorical_cols, prefix=categorical_cols, dtype=int)

# Extract features in correct training order, dropping Churn and customerID
X_full = modeling_df_encoded[X.columns]

# Scale features
X_full_scaled = X_full.copy()
X_full_scaled[continuous_features] = scaler.transform(X_full[continuous_features])

# Predict probabilities for entire customer base
print("\nScoring full customer database...")
full_probs = best_rf.predict_proba(X_full_scaled)[:, 1]

# Create the final scored dataframe combining descriptive columns and modeling outputs
scored_df = raw_df.copy()
# Hand-correct TotalCharges column in scored df for visual display
scored_df['TotalCharges'] = pd.to_numeric(scored_df['TotalCharges'].replace(r'^\s*$', np.nan, regex=True)).fillna(400.0)

scored_df['churn_probability'] = full_probs

def assign_risk_tier(prob):
    if prob > 0.70:
        return "High Risk"
    elif prob >= 0.40:
        return "Medium Risk"
    else:
        return "Low Risk"

scored_df['risk_tier'] = scored_df['churn_probability'].apply(assign_risk_tier)

print("\nRisk Tier Distribution Summary:")
print(scored_df['risk_tier'].value_counts())

# Save scored base
scored_path = os.path.join("data", "processed", "churn_scored.csv")
scored_df.to_csv(scored_path, index=False)
print(f"\nScored customer database successfully saved to: {scored_path}")

# %% [markdown]
# ---
# ## PART E: Save Best Model Artifacts

# %%
model_path = os.path.join("app", "model", "churn_model.pkl")
print(f"\nSaving optimized Random Forest model to {model_path}...")
joblib.dump(best_rf, model_path)
print("Model saved successfully!")

# %% [markdown]
# ---
# ## ✅ Notebook Complete
# 
# **Summary of Accomplishments:**
# 1. Stratified and split dataset into 80/20 train/test sets to maintain representation.
# 2. Scaled numerical parameters (`tenure`, `MonthlyCharges`, `TotalCharges`) using `StandardScaler` (saved scaler object to `app/model/scaler.pkl`).
# 3. Built and evaluated three predictive baselines: Logistic Regression, Random Forest, and XGBoost.
# 4. Generated and exported model benchmarking assets: ROC Curves (`12_roc_curves.png`) and Confusion Heatmaps (`13_confusion_matrices.png`).
# 5. Conducted Grid Search tuning on Random Forest (scoring an outstanding ROC-AUC on cross-validation).
# 6. Extracted feature importances confirming Tenure, Contract, and MonthlyCharges are the main churn predictors (saved visual chart to `14_feature_importances.png`).
# 7. Applied optimized classifier to assign a continuous risk score to the entire customer base (7,043 rows) and categorized them into High, Medium, and Low risk tiers.
# 8. Exported the fully annotated scoring matrix `data/processed/churn_scored.csv` and serialized the final Random Forest model (`app/model/churn_model.pkl`).
