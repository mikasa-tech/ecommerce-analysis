-- E-commerce Data Analysis Queries
-- Assuming the table is named `sales` and data is already cleaned

-- -------------------------------------------------------------------
-- 1. Monthly Revenue Trend
-- -------------------------------------------------------------------
-- Returns the total revenue, total orders, and unique customers per month.
SELECT 
    DATE_TRUNC('month', InvoiceDate) AS RevenueMonth,
    SUM(Quantity * UnitPrice) AS TotalRevenue,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    COUNT(DISTINCT CustomerID) AS UniqueCustomers
FROM 
    sales
WHERE 
    Quantity > 0 -- Excluding returns
GROUP BY 
    DATE_TRUNC('month', InvoiceDate)
ORDER BY 
    RevenueMonth;

-- -------------------------------------------------------------------
-- 2. Top 10 Customers by Revenue
-- -------------------------------------------------------------------
-- Identifies the most valuable customers based on total spend.
SELECT 
    CustomerID,
    SUM(Quantity * UnitPrice) AS TotalSpend,
    COUNT(DISTINCT InvoiceNo) AS OrderCount
FROM 
    sales
WHERE 
    Quantity > 0
GROUP BY 
    CustomerID
ORDER BY 
    TotalSpend DESC
LIMIT 10;

-- -------------------------------------------------------------------
-- 3. Repeat vs New Customers (Using Window Functions)
-- -------------------------------------------------------------------
-- Classifies transactions into 'New' or 'Repeat' based on customer's first purchase date.
WITH CustomerFirstPurchase AS (
    SELECT 
        CustomerID,
        MIN(DATE_TRUNC('month', InvoiceDate)) AS FirstPurchaseMonth
    FROM sales
    WHERE Quantity > 0
    GROUP BY CustomerID
)
SELECT 
    DATE_TRUNC('month', s.InvoiceDate) AS SaleMonth,
    SUM(CASE WHEN DATE_TRUNC('month', s.InvoiceDate) = cfp.FirstPurchaseMonth THEN (s.Quantity * s.UnitPrice) ELSE 0 END) AS NewCustomerRevenue,
    SUM(CASE WHEN DATE_TRUNC('month', s.InvoiceDate) > cfp.FirstPurchaseMonth THEN (s.Quantity * s.UnitPrice) ELSE 0 END) AS RepeatCustomerRevenue,
    COUNT(DISTINCT CASE WHEN DATE_TRUNC('month', s.InvoiceDate) = cfp.FirstPurchaseMonth THEN s.CustomerID END) AS NewCustomersCount,
    COUNT(DISTINCT CASE WHEN DATE_TRUNC('month', s.InvoiceDate) > cfp.FirstPurchaseMonth THEN s.CustomerID END) AS RepeatCustomersCount
FROM 
    sales s
JOIN 
    CustomerFirstPurchase cfp ON s.CustomerID = cfp.CustomerID
WHERE 
    s.Quantity > 0
GROUP BY 
    DATE_TRUNC('month', s.InvoiceDate)
ORDER BY 
    SaleMonth;

-- -------------------------------------------------------------------
-- 4. Customer Segmentation (High, Medium, Low Value)
-- -------------------------------------------------------------------
-- Segments customers using Percent_Rank Window Function based on their monetary value.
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
    TotalSpend,
    CASE
        WHEN SpendPercentile >= 0.80 THEN 'High Value (Top 20%)'
        WHEN SpendPercentile >= 0.50 THEN 'Medium Value (Middle 30%)'
        ELSE 'Low Value (Bottom 50%)'
    END AS CustomerSegment
FROM 
    RankedCustomers
ORDER BY 
    TotalSpend DESC;

-- -------------------------------------------------------------------
-- 5. Cohort Analysis (Monthly Retention using Window Functions)
-- -------------------------------------------------------------------
-- Calculates customer retention by cohort (month of first purchase).
WITH CohortSummary AS (
    -- Get the first purchase month for each customer
    SELECT 
        CustomerID,
        MIN(DATE_TRUNC('month', InvoiceDate)) AS CohortMonth
    FROM sales
    WHERE Quantity > 0
    GROUP BY CustomerID
),
TransactionActivity AS (
    -- Join transactions back to cohort info to get the specific month of each transaction
    SELECT 
        s.CustomerID,
        cs.CohortMonth,
        DATE_TRUNC('month', s.InvoiceDate) AS ActivityMonth,
        -- Calculate the difference in months between cohort month and activity month
        EXTRACT(MONTH FROM AGE(DATE_TRUNC('month', s.InvoiceDate), cs.CohortMonth)) + 
        EXTRACT(YEAR FROM AGE(DATE_TRUNC('month', s.InvoiceDate), cs.CohortMonth)) * 12 AS MonthIndex
    FROM sales s
    JOIN CohortSummary cs ON s.CustomerID = cs.CustomerID
    WHERE s.Quantity > 0
)
-- Aggregate unique customers per cohort and month index
SELECT 
    CohortMonth,
    MonthIndex,
    COUNT(DISTINCT CustomerID) AS ActiveCustomers
FROM 
    TransactionActivity
GROUP BY 
    CohortMonth,
    MonthIndex
ORDER BY 
    CohortMonth, 
    MonthIndex;
