import os
import urllib.request

def download_dataset():
    url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
    raw_dir = os.path.join("data", "raw")
    os.makedirs(raw_dir, exist_ok=True)
    raw_path = os.path.join(raw_dir, "telco_churn_raw.csv")
    
    print(f"Downloading dataset from {url}...")
    try:
        urllib.request.urlretrieve(url, raw_path)
        print(f"Dataset successfully saved to: {raw_path}")
        print(f"File size: {os.path.getsize(raw_path)} bytes")
    except Exception as e:
        print(f"Error downloading dataset: {e}")

if __name__ == "__main__":
    download_dataset()
