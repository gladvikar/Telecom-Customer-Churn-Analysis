"""
Telecom Customer Churn Analysis — Cleaning, Preprocessing, EDA & Visualization
Dataset: IBM Telco Customer Churn (WA_Fn-UseC_-Telco-Customer-Churn.csv, 7,043 rows x 21 cols)

Usage:
    1. Place WA_Fn-UseC_-Telco-Customer-Churn.csv inside the data/ folder.
    2. Run: python src/clean_and_eda.py
Outputs:
    - data/telco_churn_cleaned.csv  (ready for MySQL import & BI tools)
    - outputs/*.png                 (6 clean EDA charts for GitHub / portfolio)
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
RAW_PATH = BASE_DIR / "Telco-Customer-Churn.csv"
CLEAN_PATH = BASE_DIR / "telco_churn_cleaned.csv"
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def load_data(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at:\n  {path}\n\n"
            "Download 'Telco Customer Churn' (WA_Fn-UseC_-Telco-Customer-Churn.csv) "
            "from Kaggle and place it in the data/ folder."
        )
    df = pd.read_csv(path)
    print(f"Loaded raw dataset: {df.shape[0]:,} rows x {df.shape[1]} columns")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 1. Strip whitespace from string columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # 2. Remove exact duplicates (if any)
    dup_count = df.duplicated().sum()
    if dup_count > 0:
        df = df.drop_duplicates()
    print(f"Duplicate rows removed: {dup_count}")

    # 3. Fix TotalCharges (stored as text; 11 rows are blank when tenure == 0)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    blank_total_charges = df["TotalCharges"].isna().sum()
    print(f"Blank TotalCharges converted to NaN: {blank_total_charges}")
    # When tenure is 0, total amount billed so far is 0.0
    df["TotalCharges"] = df["TotalCharges"].fillna(0.0)

    # 4. Standardize SeniorCitizen to readable label alongside binary flag
    df["SeniorCitizenLabel"] = df["SeniorCitizen"].map({0: "No", 1: "Yes"})

    # 5. Binary numeric target for easy churn-rate aggregation
    df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0})

    # 6. Feature engineering: tenure groups & monthly charge bands
    df["TenureGroup"] = pd.cut(
        df["tenure"],
        bins=[-1, 12, 24, 36, 48, 60, 72],
        labels=["0-12m", "13-24m", "25-36m", "37-48m", "49-60m", "61-72m"],
    )
    df["ChargeBand"] = pd.cut(
        df["MonthlyCharges"],
        bins=[0, 35, 65, 95, 130],
        labels=["Low (<$35)", "Medium ($35-$65)", "High ($65-$95)", "Premium (>$95)"],
    )

    # 7. Count how many add-on security/support/streaming services a customer uses
    addon_cols = [
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
    ]
    df["NumAddOnServices"] = (df[addon_cols] == "Yes").sum(axis=1)

    print("Missing values after cleaning:", int(df.isna().sum().sum()))
    return df


def print_summary(df: pd.DataFrame) -> None:
    churn_rate = df["ChurnFlag"].mean() * 100
    print("\n================ KEY EDA SUMMARY ================")
    print(f"Total Customers : {len(df):,}")
    print(f"Churned         : {df['ChurnFlag'].sum():,} ({churn_rate:.2f}%)")
    print(f"Retained        : {(df['ChurnFlag'] == 0).sum():,} ({100 - churn_rate:.2f}%)")
    print(f"Avg Tenure      : {df['tenure'].mean():.1f} months")
    print(f"Avg Monthly Chg : ${df['MonthlyCharges'].mean():.2f}")

    for col in ["Contract", "PaymentMethod", "InternetService", "TenureGroup"]:
        print(f"\n--- Churn Rate by {col} ---")
        summary = (
            df.groupby(col, observed=False)
            .agg(
                Customers=("customerID", "count"),
                Churned=("ChurnFlag", "sum"),
                ChurnRatePct=("ChurnFlag", lambda s: round(s.mean() * 100, 2)),
                AvgMonthlyCharges=("MonthlyCharges", lambda s: round(s.mean(), 2)),
            )
            .sort_values("ChurnRatePct", ascending=False)
        )
        print(summary.to_string())


def save_charts(df: pd.DataFrame) -> None:
    # Chart 1: Overall Churn Distribution
    plt.figure(figsize=(6, 4.5))
    ax = sns.countplot(data=df, x="Churn", hue="Churn", palette=["#2e7d32", "#d32f2f"], legend=False)
    for container in ax.containers:
        ax.bar_label(container, fmt="%d")
    plt.title("Overall Customer Churn Distribution")
    plt.xlabel("Churn Status")
    plt.ylabel("Number of Customers")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "01_overall_churn.png", dpi=150)
    plt.close()

    # Chart 2: Churn Rate by Contract Type
    contract_rates = (
        df.groupby("Contract")["ChurnFlag"].mean().mul(100).sort_values(ascending=False)
    )
    plt.figure(figsize=(7, 4.5))
    ax = sns.barplot(x=contract_rates.index, y=contract_rates.values, hue=contract_rates.index, palette="viridis", legend=False)
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%")
    plt.title("Churn Rate (%) by Contract Type")
    plt.xlabel("Contract Type")
    plt.ylabel("Churn Rate (%)")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "02_churn_by_contract.png", dpi=150)
    plt.close()

    # Chart 3: Churn Rate by Payment Method
    pay_rates = (
        df.groupby("PaymentMethod")["ChurnFlag"].mean().mul(100).sort_values(ascending=True)
    )
    plt.figure(figsize=(8.5, 4.5))
    ax = sns.barplot(x=pay_rates.values, y=pay_rates.index, hue=pay_rates.index, palette="coolwarm", legend=False)
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%", padding=3)
    plt.title("Churn Rate (%) by Payment Method")
    plt.xlabel("Churn Rate (%)")
    plt.ylabel("Payment Method")
    plt.xlim(0, pay_rates.max() + 8)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "03_churn_by_payment_method.png", dpi=150)
    plt.close()

    # Chart 4: Churn Rate by Tenure Group
    tenure_rates = (
        df.groupby("TenureGroup", observed=False)["ChurnFlag"].mean().mul(100)
    )
    plt.figure(figsize=(7.5, 4.5))
    sns.lineplot(x=tenure_rates.index.astype(str), y=tenure_rates.values, marker="o", color="#1565c0", linewidth=2.5)
    for idx, val in enumerate(tenure_rates.values):
        plt.text(idx, val + 1.5, f"{val:.1f}%", ha="center", fontsize=9)
    plt.title("Churn Rate (%) by Tenure Group")
    plt.xlabel("Tenure Group")
    plt.ylabel("Churn Rate (%)")
    plt.ylim(0, tenure_rates.max() + 8)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "04_churn_by_tenure_group.png", dpi=150)
    plt.close()

    # Chart 5: Monthly Charges Distribution by Churn Status
    plt.figure(figsize=(8, 4.5))
    sns.kdeplot(data=df, x="MonthlyCharges", hue="Churn", fill=True, palette=["#2e7d32", "#d32f2f"], common_norm=False)
    plt.title("Monthly Charges Distribution by Churn Status")
    plt.xlabel("Monthly Charges ($)")
    plt.ylabel("Density")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "05_monthly_charges_kde.png", dpi=150)
    plt.close()

    # Chart 6: Correlation Heatmap (Numeric Features)
    num_cols = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges", "NumAddOnServices", "ChurnFlag"]
    plt.figure(figsize=(7.5, 5.5))
    sns.heatmap(df[num_cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Numeric Feature Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "06_correlation_heatmap.png", dpi=150)
    plt.close()

    print(f"\nSaved 6 charts to: {OUT_DIR}")


def main() -> None:
    df_raw = load_data(RAW_PATH)
    df_clean = clean_data(df_raw)
    print_summary(df_clean)
    df_clean.to_csv(CLEAN_PATH, index=False)
    print(f"\nSaved cleaned CSV to: {CLEAN_PATH}")
    save_charts(df_clean)


if __name__ == "__main__":
    main()
