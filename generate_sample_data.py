import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sample_data(num_rows=10000, output_file='ecommerce_sales.csv'):
    """Generates a realistic e-commerce sample dataset."""
    print(f"Generating {num_rows} rows of sample e-commerce data...")
    np.random.seed(42)

    # Generate Invoice numbers (some are returns, starting with 'C')
    invoice_nos = [str(np.random.randint(500000, 599999)) for _ in range(num_rows)]
    for i in np.random.choice(range(num_rows), size=int(num_rows * 0.05), replace=False):
        invoice_nos[i] = 'C' + str(np.random.randint(500000, 599999))

    # Generate Stock Codes
    stock_codes = [f'{np.random.randint(10000, 99999)}{np.random.choice(["A", "B", "C", ""])}' for _ in range(num_rows)]

    # Product Descriptions
    products = [
        "WHITE HANGING HEART T-LIGHT HOLDER", "WHITE METAL LANTERN", "CREAM CUPID HEARTS COAT HANGER",
        "KNITTED UNION FLAG HOT WATER BOTTLE", "RED WOOLLY HATTIE MUG", "SET 7 BABUSHKA NESTING BOXES",
        "GLASS STAR FROSTED T-LIGHT HOLDER", "HAND WARMER UNION JACK", "HAND WARMER RED POLKA DOT",
        "ASSORTED COLOUR BIRD ORNAMENT", "POPPY'S PLAYHOUSE BEDROOM", "POPPY'S PLAYHOUSE KITCHEN",
        "FELTCRAFT PRINCESS CHARLOTTE DOLL", "IVORY KNITTED MUG COSY", "BOX OF 6 ASSORTED COLOUR TEASPOONS",
        "BOX OF VINTAGE JIGSAW BLOCKS", "BOX OF VINTAGE ALPHABET BLOCKS", "HOME BUILDING BLOCK WORD",
        "LOVE BUILDING BLOCK WORD", "RECIPE BOX WITH METAL HEART", "DOORMAT NEW ENGLAND"
    ]
    descriptions = np.random.choice(products, size=num_rows)

    # Quantities and Prices
    quantities = np.random.randint(1, 50, size=num_rows)
    for i in range(num_rows):
        if invoice_nos[i].startswith('C'):
            quantities[i] = -abs(quantities[i]) # Returns have negative quantities

    unit_prices = np.round(np.random.uniform(0.5, 50.0, size=num_rows), 2)

    # Invoice Dates spread across the last 365 days
    start_date = datetime.now() - timedelta(days=365)
    invoice_dates = [start_date + timedelta(days=int(np.random.randint(0, 365)), 
                                            hours=int(np.random.randint(8, 20)), 
                                            minutes=int(np.random.randint(0, 59))) for _ in range(num_rows)]

    # Customer IDs (Simulating ~10% missing CustomerIDs like in reality)
    base_customers = [float(x) for x in range(12000, 13000)] # 1000 unique customers
    customer_ids = np.random.choice(base_customers + [np.nan], size=num_rows, p=[0.9/1000]*1000 + [0.1])

    # Countries (Predominantly UK, followed by others)
    countries = np.random.choice([
        "United Kingdom", "Germany", "France", "EIRE", "Spain", "Netherlands", "Belgium", "Switzerland", "Portugal", "Australia"
    ], size=num_rows, p=[0.85, 0.03, 0.03, 0.02, 0.015, 0.015, 0.01, 0.01, 0.01, 0.01])

    # Assemble DataFrame
    df = pd.DataFrame({
        'InvoiceNo': invoice_nos,
        'StockCode': stock_codes,
        'Description': descriptions,
        'Quantity': quantities,
        'InvoiceDate': invoice_dates,
        'UnitPrice': unit_prices,
        'CustomerID': customer_ids,
        'Country': countries
    })

    # Saving to CSV
    df.to_csv(output_file, index=False)
    print(f"Sample dataset saved to '{output_file}'. Schema:")
    print(df.info())
    print("\nHead:")
    print(df.head())

if __name__ == "__main__":
    generate_sample_data()
