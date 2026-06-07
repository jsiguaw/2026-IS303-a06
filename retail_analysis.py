'''
Joel Siguaw
IS 303 - A06

Retail Sales Analysis
Anaylyzes revenue by category across many different stores and products to find the catagory of
product with the highest revenue
Inputs:
- retail_sales.csv: 55 rows, columns: date, store, product, category, quantity, unit price

Processes:
- load_data(): reads CSV into DataFrame
- clean_data(): makes store name a consisten format, drops rows with missing quantity values,
makes unit price consistent without ($), drops rows without a category, converts date to datetime for monthly
analysis.
- validate_data(): asserts no missing price, quanity, or category, all numbers must be positive
- analyze_data(): group by category, group by month for overall profit for the month
- create_chart(): bar chart of revenue by category

Outputs:
- Revenue by category (printed table)
- bar chart saves as revenue_by_category.png
'''

import pandas as pd
import matplotlib.pyplot as plt

def load_data(filepath):
    # Load CSV and return a DataFrame.
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} rows from {filepath}")
    print(df.head())
    return df

def clean_data(df):
    # Standardize store names to title case, remove ($) from unit_price,
    # drop rows with missing quantity or category, convert date to datetime
    
    # Name title case
    df["store"] = df["store"].str.title()

    # Standardize unit_price
    df["unit_price"] = df["unit_price"].str.replace("$", "")
    df["unit_price"] = pd.to_numeric(df["unit_price"])
    
    # Drop rows with missing quantity or category
    df = df.dropna(subset=["quantity", "category"])

    # Convert date to datetime
    df["date"] = pd.to_datetime(df["date"])

    print(f"After cleaning: {len(df)} rows")
    return df
   
def validate_data(df):
    # Run assert checks to verify cleaning worked.
    assert df["quantity"].notna().all(), "Quantity still has missing values"
    assert df["category"].notna().all(), "Category still has missing values"
    assert (df["unit_price"] > 0).all(), "All prices should be positive"
    print("All validation checks passed")

def analyze_data(df):
    # Analyze revenue by category & month
    
    # Revenue by category
    df["revenue"] = df["quantity"] * df["unit_price"]
    revenue_category = df.groupby("category")["revenue"].sum().sort_values(
        ascending=False
    )
    print("\n=== Revenue by Category ===")
    for category, revenue in revenue_category.items():
        print(f"{category}: ${revenue:.2f}")

    # Revenue by month
    df["month"] = df["date"].dt.month
    revenue_month = df.groupby("month")["revenue"].sum()

    month_names = {1:"January", 2:"February", 3:"March", 4:"April", 5:"May", 6:"June"}
    print("\n=== Revenue by Month ===")
    for month, revenue in revenue_month.items():
        print(f"{month_names[month]}: ${revenue:.2f}")

    return revenue_category

def create_chart(revenue_category):
    # Create and save a bar chart of revenue by category.
    revenue_category.plot(kind="bar", color="steelblue")
    plt.title("Revenue by category")
    plt.xlabel("Category")
    plt.ylabel("Total Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("revenue_category.png")
    plt.show()
    print("\nChart saved as revenue_category.png")
    
# --- Main Pipeline ---
df = load_data("retail_sales.csv")
df = clean_data(df)
validate_data(df)
revenue_category = analyze_data(df)
create_chart(revenue_category)