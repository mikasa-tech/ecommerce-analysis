import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set plotting style
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

def load_and_clean_data(filepath='ecommerce_sales.csv'):
    """Loads and performs necessary data cleaning steps."""
    print("--- DATA CLEANING ---")
    
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found. Please run 'generate_sample_data.py' first.")
        return None

    df = pd.read_csv(filepath)
    print(f"Initial shape: {df.shape}")

    # 1. Convert date columns to datetime format
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    print("Converted InvoiceDate to datetime format.")

    # 2. Handle missing values (especially CustomerID)
    missing_cust = df['CustomerID'].isnull().sum()
    print(f"Missing Customer IDs: {missing_cust} ({missing_cust/len(df)*100:.2f}%)")
    df = df.dropna(subset=['CustomerID'])
    print(f"Shape after removing missing Customer IDs: {df.shape}")

    # 3. Remove duplicates
    duplicates = df.duplicated().sum()
    print(f"Found {duplicates} duplicate rows.")
    df = df.drop_duplicates()
    print(f"Shape after removing duplicates: {df.shape}")

    # 4. Filter out negative quantities (returns/cancellations)
    returns = df[df['Quantity'] < 0].shape[0]
    print(f"Found {returns} returns (negative quantities). Filtering out...")
    df = df[df['Quantity'] > 0]
    
    # Also ensure UnitPrice > 0
    df = df[df['UnitPrice'] > 0]
    print(f"Shape after removing returns and invalid prices: {df.shape}")

    # 5. Create a new column: TotalPrice = Quantity * UnitPrice
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    print("Created 'TotalPrice' column.")

    # Cast CustomerID to string/object
    df['CustomerID'] = df['CustomerID'].astype(int).astype(str)
    
    # Extract YearMonth for cohort analysis & trends
    df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')

    print("Data Cleaning Complete.\n")
    return df


def exploratory_data_analysis(df):
    """Performs Exploratory Data Analysis and generates visualizations."""
    print("--- EXPLORATORY DATA ANALYSIS (EDA) ---")

    # Ensure output directory for charts exists
    os.makedirs('charts', exist_ok=True)

    # 1. Monthly revenue trends
    print("1. Calculating Monthly Revenue Trends...")
    monthly_revenue = df.groupby('YearMonth')['TotalPrice'].sum().reset_index()
    monthly_revenue['YearMonth'] = monthly_revenue['YearMonth'].astype(str)

    plt.figure(figsize=(12, 6))
    sns.lineplot(data=monthly_revenue, x='YearMonth', y='TotalPrice', marker='o', linewidth=2.5)
    plt.title('Monthly Revenue Trend', fontsize=16)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Total Revenue ($)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('charts/monthly_revenue_trend.png')
    plt.show()

    # 2. Top 10 products by revenue
    print("2. Identifying Top 10 Products by Revenue...")
    top_products = df.groupby('Description')['TotalPrice'].sum().nlargest(10).reset_index()

    plt.figure(figsize=(12, 6))
    sns.barplot(data=top_products, y='Description', x='TotalPrice', hue='Description', palette='viridis', legend=False)
    plt.title('Top 10 Products by Revenue', fontsize=16)
    plt.xlabel('Total Revenue ($)', fontsize=12)
    plt.ylabel('Product Description', fontsize=12)
    plt.tight_layout()
    plt.savefig('charts/top_10_products.png')
    plt.show()

    # 3. Country-wise sales distribution
    print("3. Analyzing Country-wise Sales Distribution...")
    country_sales = df.groupby('Country')['TotalPrice'].sum().nlargest(10).reset_index()

    plt.figure(figsize=(12, 6))
    sns.barplot(data=country_sales, x='Country', y='TotalPrice', hue='Country', palette='magma', legend=False)
    plt.title('Top 10 Countries by Revenue', fontsize=16)
    plt.xlabel('Country', fontsize=12)
    plt.ylabel('Total Revenue ($)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('charts/country_sales_distribution.png')
    plt.show()

    # 4. Customer purchase frequency
    print("4. Analyzing Customer Purchase Frequency...")
    customer_freq = df.groupby('CustomerID')['InvoiceNo'].nunique()
    
    plt.figure(figsize=(10, 6))
    sns.histplot(customer_freq, bins=30, kde=False, color='steelblue')
    plt.title('Customer Purchase Frequency Distribution', fontsize=16)
    plt.xlabel('Number of Purchases (Invoices)', fontsize=12)
    plt.ylabel('Number of Customers', fontsize=12)
    # Most customers buy 1-5 times, limit x-axis for better visibility
    plt.xlim(0, customer_freq.quantile(0.95)) 
    plt.tight_layout()
    plt.savefig('charts/customer_purchase_frequency.png')
    plt.show()

    print("EDA Visualizations saved to the 'charts' directory.")

if __name__ == "__main__":
    cleaned_df = load_and_clean_data()
    if cleaned_df is not None:
        exploratory_data_analysis(cleaned_df)
