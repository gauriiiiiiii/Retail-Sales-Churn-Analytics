import sqlite3
import pandas as pd

# 1. Load raw Kaggle CSV
df = pd.read_csv('data/online_retail_II.csv', encoding='ISO-8859-1')

# 2. Connect to local SQLite database
conn = sqlite3.connect('retail_analytics.db')
df.to_sql('raw_retail', conn, if_exists='replace', index=False)

# 3. Execute SQL Cleaning & RFM Churn Queries
sql_script = """
DROP TABLE IF EXISTS fact_sales;
CREATE TABLE fact_sales AS
SELECT DISTINCT
    Invoice AS InvoiceNo,
    StockCode,
    TRIM(Description) AS ProductName,
    Quantity,
    InvoiceDate,
    Price AS UnitPrice,
    ROUND(Quantity * Price, 2) AS TotalRevenue,
    CAST(REPLACE("Customer ID", '.0', '') AS INTEGER) AS CustomerID,
    Country
FROM raw_retail
WHERE "Customer ID" IS NOT NULL 
  AND "Customer ID" != ''
  AND Invoice NOT LIKE 'C%'
  AND Quantity > 0
  AND Price > 0;

DROP VIEW IF EXISTS vw_customer_churn;
CREATE VIEW vw_customer_churn AS
WITH dataset_max_date AS (
    SELECT MAX(InvoiceDate) AS max_date FROM fact_sales
),
customer_metrics AS (
    SELECT 
        CustomerID,
        MAX(Country) AS Country,
        MIN(InvoiceDate) AS FirstPurchaseDate,
        MAX(InvoiceDate) AS LastPurchaseDate,
        COUNT(DISTINCT InvoiceNo) AS Frequency,
        ROUND(SUM(TotalRevenue), 2) AS MonetaryValue,
        ROUND(AVG(TotalRevenue), 2) AS AvgOrderLineValue,
        CAST(julianday((SELECT max_date FROM dataset_max_date)) - julianday(MAX(InvoiceDate)) AS INTEGER) AS RecencyDays
    FROM fact_sales
    GROUP BY CustomerID
)
SELECT 
    CustomerID,
    Country,
    FirstPurchaseDate,
    LastPurchaseDate,
    RecencyDays,
    Frequency,
    MonetaryValue,
    AvgOrderLineValue,
    CASE WHEN RecencyDays > 90 THEN 1 ELSE 0 END AS IsChurned,
    CASE 
        WHEN RecencyDays <= 30 AND Frequency >= 5 THEN 'Champions'
        WHEN RecencyDays <= 60 AND Frequency >= 3 THEN 'Loyal Customers'
        WHEN RecencyDays BETWEEN 61 AND 90 THEN 'At Risk'
        ELSE 'Churned'
    END AS CustomerSegment
FROM customer_metrics;
"""

conn.executescript(sql_script)

# 4. Export clean tables as CSVs for instant Power BI import
pd.read_sql("SELECT * FROM fact_sales", conn).to_csv('data/clean_fact_sales.csv', index=False)
pd.read_sql("SELECT * FROM vw_customer_churn", conn).to_csv('data/clean_customer_churn.csv', index=False)

print("Done! Exported clean_fact_sales.csv and clean_customer_churn.csv")
conn.close()