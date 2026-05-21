import os
from make_notebooks import convert_py_to_ipynb

def run_conversion():
    base_dir = "scratch"
    out_dir = "notebooks"
    os.makedirs(out_dir, exist_ok=True)
    
    conversions = [
        ("01_data_cleaning.py", "01_data_cleaning.ipynb"),
        ("02_eda_analysis.py", "02_eda_analysis.ipynb"),
        ("03_cohort_rfm_analysis.py", "03_cohort_rfm_analysis.ipynb"),
        ("04_churn_prediction_model.py", "04_churn_prediction_model.ipynb"),
        ("05_business_insights.py", "05_business_insights.ipynb")
    ]
    
    for py_file, ipynb_file in conversions:
        py_path = os.path.join(base_dir, py_file)
        ipynb_path = os.path.join(out_dir, ipynb_file)
        convert_py_to_ipynb(py_path, ipynb_path)

if __name__ == "__main__":
    run_conversion()
