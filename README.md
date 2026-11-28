# Retail Sales & Customer Churn Analytics (SQL + Power BI)

End-to-end business intelligence and customer retention project analyzing **1M+ transactional records** from the **UCI Online Retail II** dataset to uncover revenue drivers, seasonal trends, and high-value churn risks.

## Dashboard Preview

### 1. Executive Sales Overview
![Sales Overview](images/sales_overview.png)

### 2. Customer Churn & RFM Segmentation
![Customer Churn & RFM](images/customer_churn_rfm.png)

---

## Tech Stack & Architecture
* **SQL (SQLite / MySQL):** Cleaned raw transactional logs (removed cancelled `C`-prefixed invoices, null customer IDs, and non-positive quantities/prices), engineered revenue columns, and built a reusable `vw_customer_churn` view using CTEs and RFM (Recency, Frequency, Monetary) logic.
* **Power BI & DAX:** Modeled a 1-to-Many star schema (`clean_customer_churn` $\rightarrow$ `clean_fact_sales`) and authored custom DAX measures (`Total Revenue`, `Total Orders`, `Avg Order Value`, `Churn Rate %`, `Avg Customer Lifetime Value`).
* **Python (Pandas):** Automated CSV-to-SQLite ingestion and clean dataset exports.

---

## Key Business Findings
* **Net Validated Revenue:** **£17.37M** generated across **37,000+ orders** and **~5,878 unique customers** (Average Order Value: **£469.98**).
* **Churn & Retention Dynamics:** **50.8%** of customers have not purchased in over 90 days (`Churned`), representing **£3.82M** in historical spend.
* **Revenue Concentration:** **1,091 `Champions`** (Recency $\le$ 30 days, Frequency $\ge$ 5) drive **£10.47M** (over 60% of total revenue), while **471 `At Risk` customers** hold **£971K** in immediate win-back potential.

---

## Repository Structure
* `sql/Retail-Sales-Churn-Analytics.sql` — Production SQL cleaning script, RFM segmentation, and churn cohort queries
* `powerbi/Retail_Sales_Churn_Dashboard.pbix` — Interactive 2-page Power BI report file
* `images/` — Exported dashboard views