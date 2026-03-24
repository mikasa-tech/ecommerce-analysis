import sqlite3
import pandas as pd

def run_sqlite_analysis():
    print("Loading ecommerce_sales.csv into SQLite Memory Database...")
    
    # Load the cleaned dataset
    try:
        df = pd.read_csv('ecommerce_sales.csv')
    except FileNotFoundError:
        print("Please ensure 'ecommerce_sales.csv' is generated first.")
        return

    # Create an in-memory SQLite database
    conn = sqlite3.connect(':memory:')
    
    # Write the data to a sqlite table named 'sales'
    df.to_sql('sales', conn, index=False, if_exists='replace')
    
    # ---------------------------------------------------------
    # QUERY 1: Monthly Revenue Trend
    # ---------------------------------------------------------
    print("\n--- 1. Monthly Revenue Trend ---")
    q1 = """
    SELECT 
        strftime('%Y-%m', InvoiceDate) AS RevenueMonth,
        ROUND(SUM(Quantity * UnitPrice), 2) AS TotalRevenue,
        COUNT(DISTINCT InvoiceNo) AS TotalOrders,
        COUNT(DISTINCT CustomerID) AS UniqueCustomers
    FROM sales
    WHERE Quantity > 0
    GROUP BY strftime('%Y-%m', InvoiceDate)
    ORDER BY RevenueMonth;
    """
    print(pd.read_sql_query(q1, conn))

    # ---------------------------------------------------------
    # QUERY 2: Top 10 Customers by Revenue
    # ---------------------------------------------------------
    print("\n--- 2. Top 10 Customers by Revenue ---")
    q2 = """
    SELECT 
        CustomerID,
        ROUND(SUM(Quantity * UnitPrice), 2) AS TotalSpend,
        COUNT(DISTINCT InvoiceNo) AS OrderCount
    FROM sales
    WHERE Quantity > 0
    GROUP BY CustomerID
    ORDER BY TotalSpend DESC
    LIMIT 10;
    """
    print(pd.read_sql_query(q2, conn))

    # ---------------------------------------------------------
    # QUERY 3: Repeat vs New Customers
    # ---------------------------------------------------------
    print("\n--- 3. Repeat vs New Customers Pipeline ---")
    q3 = """
    WITH CustomerFirstPurchase AS (
        SELECT 
            CustomerID,
            MIN(strftime('%Y-%m', InvoiceDate)) AS FirstPurchaseMonth
        FROM sales
        WHERE Quantity > 0
        GROUP BY CustomerID
    )
    SELECT 
        strftime('%Y-%m', s.InvoiceDate) AS SaleMonth,
        ROUND(SUM(CASE WHEN strftime('%Y-%m', s.InvoiceDate) = cfp.FirstPurchaseMonth THEN (s.Quantity * s.UnitPrice) ELSE 0 END), 2) AS NewCustomerRevenue,
        ROUND(SUM(CASE WHEN strftime('%Y-%m', s.InvoiceDate) > cfp.FirstPurchaseMonth THEN (s.Quantity * s.UnitPrice) ELSE 0 END), 2) AS RepeatCustomerRevenue,
        COUNT(DISTINCT CASE WHEN strftime('%Y-%m', s.InvoiceDate) = cfp.FirstPurchaseMonth THEN s.CustomerID END) AS NewCustomersCount,
        COUNT(DISTINCT CASE WHEN strftime('%Y-%m', s.InvoiceDate) > cfp.FirstPurchaseMonth THEN s.CustomerID END) AS RepeatCustomersCount
    FROM sales s
    JOIN CustomerFirstPurchase cfp ON s.CustomerID = cfp.CustomerID
    WHERE s.Quantity > 0
    GROUP BY strftime('%Y-%m', s.InvoiceDate)
    ORDER BY SaleMonth;
    """
    print(pd.read_sql_query(q3, conn))

    # ---------------------------------------------------------
    # QUERY 4: Customer Segmentation (Window Functions)
    # ---------------------------------------------------------
    print("\n--- 4. Customer Segmentation (High, Medium, Low Value) ---")
    # Note: SQLite supports Window Functions (PERCENT_RANK) from version 3.25.0+
    q4 = """
    WITH CustomerValue AS (
        SELECT 
            CustomerID,
            SUM(Quantity * UnitPrice) AS TotalSpend
        FROM sales
        WHERE Quantity > 0
        GROUP BY CustomerID
    ),
    RankedCustomers AS (
        SELECT 
            CustomerID,
            TotalSpend,
            PERCENT_RANK() OVER (ORDER BY TotalSpend ASC) AS SpendPercentile
        FROM CustomerValue
    )
    SELECT 
        CustomerID,
        ROUND(TotalSpend, 2) AS TotalSpend,
        CASE
            WHEN SpendPercentile >= 0.80 THEN 'High Value (Top 20%)'
            WHEN SpendPercentile >= 0.50 THEN 'Medium Value (Middle 30%)'
            ELSE 'Low Value (Bottom 50%)'
        END AS CustomerSegment
    FROM RankedCustomers
    ORDER BY TotalSpend DESC
    LIMIT 15; -- Showing top 15 rows for brevity
    """
    print(pd.read_sql_query(q4, conn))

    # ---------------------------------------------------------
    # QUERY 5: Cohort Analysis (Monthly Retention)
    # ---------------------------------------------------------
    print("\n--- 5. Cohort Analysis (Monthly Retention) ---")
    q5 = """
    WITH CohortSummary AS (
        SELECT 
            CustomerID,
            MIN(InvoiceDate) AS CohortDate
        FROM sales
        WHERE Quantity > 0
        GROUP BY CustomerID
    ),
    TransactionActivity AS (
        SELECT 
            s.CustomerID,
            strftime('%Y-%m', cs.CohortDate) AS CohortMonth,
            (CAST(strftime('%Y', s.InvoiceDate) AS INTEGER) - CAST(strftime('%Y', cs.CohortDate) AS INTEGER)) * 12 + 
            (CAST(strftime('%m', s.InvoiceDate) AS INTEGER) - CAST(strftime('%m', cs.CohortDate) AS INTEGER)) AS MonthIndex
        FROM sales s
        JOIN CohortSummary cs ON s.CustomerID = cs.CustomerID
        WHERE s.Quantity > 0
    )
    SELECT 
        CohortMonth,
        MonthIndex,
        COUNT(DISTINCT CustomerID) AS ActiveCustomers
    FROM TransactionActivity
    GROUP BY CohortMonth, MonthIndex
    ORDER BY CohortMonth, MonthIndex
    LIMIT 20; -- Showing subset for brevity
    """
    try:
        print(pd.read_sql_query(q5, conn))
    except sqlite3.OperationalError as e:
        print(f"Cohort Analysis SQLite error (could be version related): {e}")

    conn.close()
    print("\nSQLite Analysis complete!")

if __name__ == "__main__":
    run_sqlite_analysis()
