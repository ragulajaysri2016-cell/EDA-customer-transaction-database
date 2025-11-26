import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Configure visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 70)
print("EXPLORATORY DATA ANALYSIS OF SIMULATED CUSTOMER TRANSACTIONS")
print("=" * 70)
print()

# ============================================================================
# TASK 1: Generate Synthetic Dataset
# ============================================================================
print("TASK 1: Generating Synthetic Dataset...")
print("-" * 70)

# Number of records
n_records = 1000

# Generate CustomerID (500 unique customers)
customer_ids = np.random.randint(1001, 1501, size=n_records)

# Generate TransactionAmount (5.00 to 500.00)
transaction_amounts = np.round(np.random.uniform(5.00, 500.00, size=n_records), 2)

# Generate TransactionDate (last 12 months)
start_date = datetime.now() - timedelta(days=365)
transaction_dates = [start_date + timedelta(days=np.random.randint(0, 365)) 
                     for _ in range(n_records)]

# Generate ProductCategory
categories = ['Electronics', 'Clothing', 'Groceries', 'Home & Garden', 'Sports']
product_categories = np.random.choice(categories, size=n_records, 
                                      p=[0.25, 0.20, 0.30, 0.15, 0.10])

# Create DataFrame
df = pd.DataFrame({
    'CustomerID': customer_ids,
    'TransactionAmount': transaction_amounts,
    'TransactionDate': transaction_dates,
    'ProductCategory': product_categories
})

# Sort by date
df = df.sort_values('TransactionDate').reset_index(drop=True)

print(f"✓ Dataset generated successfully with {len(df)} records")
print(f"✓ Date range: {df['TransactionDate'].min().date()} to {df['TransactionDate'].max().date()}")
print(f"✓ Unique customers: {df['CustomerID'].nunique()}")
print()
print("First 5 rows of the dataset:")
print(df.head())
print()

# Save to CSV
df.to_csv('customer_transactions.csv', index=False)
print("✓ Dataset saved to 'customer_transactions.csv'")
print()

# ============================================================================
# TASK 2: Initial Data Inspection
# ============================================================================
print("\nTASK 2: Initial Data Inspection")
print("-" * 70)

# Check data types
print("Data Types:")
print(df.dtypes)
print()

# Check for missing values
print("Missing Values Check:")
missing_values = df.isnull().sum()
print(missing_values)
print(f"✓ Total missing values: {missing_values.sum()}")
print()

# Calculate summary statistics for TransactionAmount
print("Summary Statistics for 'TransactionAmount':")
stats = df['TransactionAmount'].describe()
print(stats)
print()

mean_amount = df['TransactionAmount'].mean()
median_amount = df['TransactionAmount'].median()
std_amount = df['TransactionAmount'].std()

print(f"Mean: ${mean_amount:.2f}")
print(f"Median: ${median_amount:.2f}")
print(f"Standard Deviation: ${std_amount:.2f}")
print()

# ============================================================================
# TASK 3: Analyze Distribution and Create Visualizations
# ============================================================================
print("\nTASK 3: Distribution Analysis and Visualizations")
print("-" * 70)

# Create figure with two subplots
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram of TransactionAmount
axes[0].hist(df['TransactionAmount'], bins=30, edgecolor='black', color='skyblue', alpha=0.7)
axes[0].set_xlabel('Transaction Amount ($)', fontsize=12)
axes[0].set_ylabel('Frequency', fontsize=12)
axes[0].set_title('Distribution of Transaction Amounts', fontsize=14, fontweight='bold')
axes[0].axvline(mean_amount, color='red', linestyle='--', linewidth=2, label=f'Mean: ${mean_amount:.2f}')
axes[0].axvline(median_amount, color='green', linestyle='--', linewidth=2, label=f'Median: ${median_amount:.2f}')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Bar chart of transactions per ProductCategory
category_counts = df['ProductCategory'].value_counts()
axes[1].bar(category_counts.index, category_counts.values, edgecolor='black', color='coral', alpha=0.7)
axes[1].set_xlabel('Product Category', fontsize=12)
axes[1].set_ylabel('Number of Transactions', fontsize=12)
axes[1].set_title('Count of Transactions per Product Category', fontsize=14, fontweight='bold')
axes[1].tick_params(axis='x', rotation=45)
axes[1].grid(True, alpha=0.3, axis='y')

# Add value labels on bars
for i, (category, count) in enumerate(category_counts.items()):
    axes[1].text(i, count + 5, str(count), ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('transaction_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Visualizations saved to 'transaction_analysis.png'")
plt.show()

# Analysis of distribution
print("\nDistribution Analysis:")
skewness = df['TransactionAmount'].skew()
if skewness > 0:
    skew_desc = "right-skewed"
elif skewness < 0:
    skew_desc = "left-skewed"
else:
    skew_desc = "symmetric"

print(f"Skewness: {skewness:.4f} ({skew_desc})")
print()

# ============================================================================
# TASK 4: Calculate Unique Customers and Average Transaction Amount
# ============================================================================
print("\nTASK 4: Customer and Transaction Metrics")
print("-" * 70)

# Calculate unique customers
unique_customers = df['CustomerID'].nunique()
print(f"Total Number of Unique Customers: {unique_customers}")

# Calculate average transaction amount
avg_transaction = df['TransactionAmount'].mean()
print(f"Average Transaction Amount: ${avg_transaction:.2f}")
print()

# Additional insights
print("Additional Insights:")
print(f"• Total Revenue: ${df['TransactionAmount'].sum():.2f}")
print(f"• Average Transactions per Customer: {len(df) / unique_customers:.2f}")
print(f"• Most Popular Category: {category_counts.index[0]} ({category_counts.values[0]} transactions, {category_counts.values[0]/len(df)*100:.1f}%)")
print(f"• Least Popular Category: {category_counts.index[-1]} ({category_counts.values[-1]} transactions, {category_counts.values[-1]/len(df)*100:.1f}%)")
print()

# ============================================================================
# KEY FINDINGS SUMMARY
# ============================================================================
print("\n" + "=" * 70)
print("KEY FINDINGS SUMMARY")
print("=" * 70)

print(f"""
The distribution of transaction amounts is {skew_desc}, with a mean of 
${mean_amount:.2f} and a median of ${median_amount:.2f}. 

{category_counts.index[0]} accounts for {category_counts.values[0]/len(df)*100:.1f}% of transactions, 
making it the most popular category.

The dataset contains {unique_customers} unique customers with an average 
transaction amount of ${avg_transaction:.2f} across the entire dataset.

Total revenue generated: ${df['TransactionAmount'].sum():.2f}
Average transactions per customer: {len(df) / unique_customers:.2f}
""")

print("=" * 70)
print("Analysis Complete!")
print("=" * 70)