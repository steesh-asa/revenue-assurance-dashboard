import pandas as pd
import numpy as np
import os

np.random.seed(42)

n = 3000

revenue_types = [
    "Prepaid",
    "Postpaid",
    "Hybrid MRC",
    "ADSL",
    "Interconnect",
    "Vodafone Cash"
]

df = pd.DataFrame({
    "record_id": range(1, n+1),
    "customer_id": np.random.randint(1, 2000, n),
    "revenue_type": np.random.choice(revenue_types, n),
    "region": np.random.choice(["Accra", "Tema", "Kumasi", "Takoradi"], n),
    "system_source": np.random.choice(["BillingSystem", "LegacySystem", "MobileMoneyAPI"], n),
    "expected_amount": np.round(np.random.uniform(10, 500, n), 2)
})

# simulate real billing behavior
error = np.random.normal(0, 0.2, n)
df["billed_amount"] = np.round(df["expected_amount"] * (1 + error), 2)

# ensure no negative values
df["billed_amount"] = df["billed_amount"].apply(lambda x: max(x, 0))

# variance
df["variance"] = df["expected_amount"] - df["billed_amount"]

# leakage flag
df["leakage_flag"] = (df["variance"] > 10).astype(int)

# risk classification
df["risk_level"] = np.where(
    df["variance"] > 50, "HIGH",
    np.where(df["variance"] > 20, "MEDIUM", "LOW")
)

# save path
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

os.makedirs(data_dir, exist_ok=True)

file_path = os.path.join(data_dir, "revenue_records.csv")
df.to_csv(file_path, index=False)

print(f"Dataset created at: {file_path}")
