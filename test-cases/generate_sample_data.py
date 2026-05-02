import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path

# Set random seed for reproducibility
np.random.seed(42)

# Generate date range (2 years of data)
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)
dates = pd.date_range(start_date, end_date, freq='D')

# Generate sample e-commerce data
n_transactions = 5000

data = {
    'order_id': [f'ORD{str(i).zfill(6)}' for i in range(1, n_transactions + 1)],
    'customer_id': [f'CUST{np.random.randint(1, 1500):04d}' for _ in range(n_transactions)],
    'order_date': np.random.choice(dates, n_transactions),
    'product_category': np.random.choice(
        ['Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports', 'Toys'],
        n_transactions,
        p=[0.3, 0.25, 0.2, 0.1, 0.1, 0.05]
    ),
    'quantity': np.random.randint(1, 6, n_transactions),
    'unit_price': np.random.uniform(10, 500, n_transactions).round(2),
    'discount_pct': np.random.choice([0, 5, 10, 15, 20, 25], n_transactions, p=[0.4, 0.2, 0.2, 0.1, 0.05, 0.05]),
    'region': np.random.choice(['North', 'South', 'East', 'West'], n_transactions),
    'customer_type': np.random.choice(['New', 'Returning', 'VIP'], n_transactions, p=[0.3, 0.5, 0.2])
}

df = pd.DataFrame(data)

# Calculate revenue
df['revenue'] = (df['unit_price'] * df['quantity'] * (1 - df['discount_pct']/100)).round(2)

# Introduce a realistic pattern: revenue decline in Q3 2024 but NOT due to shipping
# Instead, product mix shifted toward lower-priced items
df.loc[(df['order_date'] >= '2024-07-01') & (df['product_category'] == 'Electronics'), 'unit_price'] *= 0.7
df.loc[(df['order_date'] >= '2024-07-01'), 'product_category'] = np.where(
    np.random.random(len(df.loc[df['order_date'] >= '2024-07-01'])) < 0.3,
    'Books',  # Shift toward cheaper books category
    df.loc[df['order_date'] >= '2024-07-01', 'product_category']
)

# Recalculate revenue after pattern injection
df['revenue'] = (df['unit_price'] * df['quantity'] * (1 - df['discount_pct']/100)).round(2)

# Introduce some data quality issues
# Missing customer emails (23%)
missing_indices = np.random.choice(df.index, size=int(0.23 * len(df)), replace=False)
df.loc[missing_indices, 'customer_id'] = np.nan

# Add some duplicate rows (0.8%)
n_duplicates = int(0.008 * len(df))
duplicate_rows = df.sample(n_duplicates)
df = pd.concat([df, duplicate_rows], ignore_index=True)

# Add some outliers in revenue (unusually high orders)
outlier_indices = np.random.choice(df.index, size=23, replace=False)
df.loc[outlier_indices, 'quantity'] = np.random.randint(50, 200, 23)
df.loc[outlier_indices, 'revenue'] = (df.loc[outlier_indices, 'unit_price'] * 
                                       df.loc[outlier_indices, 'quantity'] * 
                                       (1 - df.loc[outlier_indices, 'discount_pct']/100)).round(2)

# Sort by date
df = df.sort_values('order_date').reset_index(drop=True)

# Save to CSV
output_path = Path(__file__).parent / 'sample_ecommerce_data.csv'
df.to_csv(output_path, index=False)

print(f"✓ Generated {len(df)} transactions")
print(f"Date range: {df['order_date'].min()} to {df['order_date'].max()}")
print(f"Revenue range: ${df['revenue'].min():.2f} to ${df['revenue'].max():.2f}")
print(f"Missing customer IDs: {df['customer_id'].isna().sum()} ({df['customer_id'].isna().sum()/len(df)*100:.1f}%)")
print(f"Saved to: {output_path}")
