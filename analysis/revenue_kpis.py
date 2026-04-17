import pandas as pd
import os

# ----------------------------
# LOAD DATA
# ----------------------------
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(base_dir, "data", "revenue_records.csv")

df = pd.read_csv(file_path)

# ----------------------------
# CORE KPIs
# ----------------------------
total_expected = df["expected_amount"].sum()
total_billed = df["billed_amount"].sum()
total_variance = df["variance"].sum()

leakage_rate = df["leakage_flag"].mean() * 100
billing_accuracy = (total_billed / total_expected) * 100

print("\n=== REVENUE ASSURANCE KPI REPORT ===")
print(f"Total Expected Revenue: {total_expected:.2f}")
print(f"Total Billed Revenue: {total_billed:.2f}")
print(f"Total Variance (Leakage): {total_variance:.2f}")
print(f"Leakage Rate: {leakage_rate:.2f}%")
print(f"Billing Accuracy: {billing_accuracy:.2f}%")

# ----------------------------
# REVENUE TYPE ANALYSIS
# ----------------------------
print("\n=== LEAKAGE BY REVENUE TYPE ===")
print(df.groupby("revenue_type")[
      "leakage_flag"].mean().sort_values(ascending=False))

# ----------------------------
# REGION ANALYSIS
# ----------------------------
print("\n=== REGIONAL RISK PROFILE ===")
print(df.groupby("region")["variance"].mean().sort_values(ascending=False))

# ----------------------------
# SYSTEM ANALYSIS
# ----------------------------
print("\n=== SYSTEM SOURCE PERFORMANCE ===")
print(df.groupby("system_source")[
      "leakage_flag"].mean().sort_values(ascending=False))

# ----------------------------
# HIGH RISK RECORDS
# ----------------------------
print("\n=== TOP HIGH RISK RECORDS ===")
print(df.sort_values("variance", ascending=False).head(10))
