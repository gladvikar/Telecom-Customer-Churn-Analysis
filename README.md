# Telecom-Customer-Churn-Analysis

# Telecom Customer Churn Analysis (Python, Pandas, SQL, MySQL)

End-to-end data analytics project analyzing **7,043 telecom customer records and 21 columns** to uncover customer churn drivers across contract types, payment methods, tenure groups, monthly charges, and service adoption.

---

## Project Objectives
- Clean and preprocess raw telecom customer data to ensure accuracy and consistency.
- Perform Exploratory Data Analysis (EDA) in **Python (Pandas, Matplotlib, Seaborn)** to identify churn patterns.
- Normalize the data into relational tables and run analytical queries in **MySQL** using `JOIN`s, aggregate functions, `GROUP BY`, `HAVING`, CTEs, and window functions (`RANK`, `DENSE_RANK`, `ROW_NUMBER`).
- Translate findings into actionable business recommendations to improve customer retention.

---

## Tech Stack
- **Language:** Python 3.11
- **Libraries:** `pandas`, `numpy`, `matplotlib`, `seaborn`
- **Database:** SQL / MySQL
- **Tools:** VS Code, MySQL Workbench, Git & GitHub

---

## Repository Structure

```text
Telecom-Customer-Churn-Analysis/
├── outputs/
│   ├── 01_overall_churn.png
│   ├── 02_churn_by_contract.png
│   ├── 03_churn_by_payment_method.png
│   ├── 04_churn_by_tenure_group.png
│   ├── 05_monthly_charges_kde.png
│   └── 06_correlation_heatmap.png
├── Telco-Customer-Churn.csv       # Raw dataset (7,043 rows × 21 columns)
├── telco_churn_cleaned.csv        # Cleaned & feature-engineered dataset
├── clean_and_eda.py               # Data cleaning, EDA summary & chart generation script
├── telecom_churn_analysis.sql     # MySQL schema, normalization & 10 business queries
├── requirements.txt               # Python dependencies
└── README.md
```

---

## Data Cleaning & Feature Engineering (`clean_and_eda.py`)
- Stripped extra whitespace across text columns and verified/removed duplicate rows.
- Converted `TotalCharges` from text to numeric and handled blank entries (customers with `tenure = 0`).
- Created derived features for deeper analysis:
  - `ChurnFlag` (binary `1/0` target for churn-rate calculations)
  - `SeniorCitizenLabel` (`Yes/No`)
  - `TenureGroup` (`0-12m`, `13-24m`, `25-36m`, `37-48m`, `49-60m`, `61-72m`)
  - `ChargeBand` (`Low`, `Medium`, `High`, `Premium`)
  - `NumAddOnServices` (count of subscribed security/backup/support/streaming add-ons)

---

## Visualizations

### 1. Overall Churn Distribution
![Overall Churn Distribution](outputs/01_overall_churn.png)

### 2. Churn Rate by Contract Type
![Churn Rate by Contract Type](outputs/02_churn_by_contract.png)

### 3. Churn Rate by Payment Method
![Churn Rate by Payment Method](outputs/03_churn_by_payment_method.png)

### 4. Churn Rate by Tenure Group
![Churn Rate by Tenure Group](outputs/04_churn_by_tenure_group.png)

### 5. Monthly Charges Distribution by Churn Status
![Monthly Charges KDE](outputs/05_monthly_charges_kde.png)

### 6. Numeric Feature Correlation Heatmap
![Correlation Heatmap](outputs/06_correlation_heatmap.png)

---

## Key Insights & Verified Findings
- Long-term customers show much stronger retention—for example, the **`61–72m`** tenure group (`1,407` customers) had only a **`6.61%`** churn rate compared to **`14.42%`** for the **`49–60m`** group (`832` customers).
- *(Optional: paste your overall churn rate, highest-risk contract type, and top-risk payment method straight from your terminal output!)*

---

## Business Recommendations
1. **Promote Long-Term Contracts:** Offer targeted discounts or loyalty perks to move month-to-month subscribers onto annual or two-year plans.
2. **Focus on Early-Tenure Onboarding:** Prioritize customer support and check-ins during the first 12 months, when retention risk is highest.
3. **Encourage Auto-Pay Methods:** Incentivize customers on manual payment methods to switch to automatic bank transfer or credit card billing.
4. **Bundle Sticky Add-On Services:** Cross-sell Tech Support and Online Security bundles to high-monthly-charge customers to reduce churn.

---

## How to Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/gladvikar/Telecom-Customer-Churn-Analysis.git
cd Telecom-Customer-Churn-Analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run data cleaning, EDA & chart generation
python clean_and_eda.py
```

### SQL / MySQL Analysis
1. Open `telecom_churn_analysis.sql` in **MySQL Workbench**.
2. Create the `telecom_churn` database and `stg_telco_churn` staging table.
3. Import `telco_churn_cleaned.csv` using the **Table Data Import Wizard**.
4. Run the remaining sections to populate the normalized `customers`, `services`, and `billing` tables and execute all **10 business queries**.

---

## Dataset Source
- IBM Sample Data — **Telco Customer Churn** (`7,043` records, `21` columns), widely published on Kaggle (`blastchar/telco-customer-churn`).

---

## Author
**Gauri Ladvikar**  
B.E. Information Technology | Python • SQL • Power BI • Excel  
[LinkedIn](#) • [GitHub](https://github.com/gladvikar) • [Email](mailto:gauriladvikar@gmail.com)
