"""
ISM2411 LAB 14 - REFLECTION / SELF-ASSESSMENT

1. Which cleaning decision feels most ambiguous?
Filling missing quantities with the mean feels most ambiguous.
The mean might not represent the actual quantity in a missing order.
Before making this decision with real business data, I would want
to check the original order records and understand the distribution
of quantities to determine whether the mean is appropriate.

2. Would someone understand my cleaning decisions?
Yes. My comments explain why missing order IDs and dates are
removed, why missing quantities are filled, why customer IDs
are retained, and why negative revenues are preserved.
The comments also explain why quantities of 9,999 are removed
because they are placeholders rather than legitimate orders.

3. What was the most unexpected finding?
The most unexpected finding was the quantity of 9,999, which
was clearly an unrealistic placeholder. I also noticed that
negative revenue values existed, representing customer returns.
The large difference between average and median unit price
suggests that some unusually expensive products affect the mean.
"""
import pandas as pd

# ==========================================
# ISM2411 LAB 14 - CLEAN A MESSY SALES CSV
# ==========================================

# EXERCISE 1: Inspect the dataset

df = pd.read_csv("data/messy_sales.csv")

print("INITIAL DATA INFORMATION")
df.info()

print("\nMISSING VALUES")
print(df.isnull().sum())

# Data quality observations:
# 1. Customer ID has 362 missing values (7.54%).
# 2. Region has 111 missing values (2.31%).
# 3. Quantity Sold has 94 missing values (1.96%).
# 4. Order ID has 31 missing values (0.65%).
# 5. Order Date has 25 missing values (0.52%).
# 6. Unit Price and Order Date are stored as strings,
#    although they should be numeric and datetime types.

# EXERCISE 2: Standardize column names

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUPDATED COLUMN NAMES")
print(df.columns.tolist())

# EXERCISE 3: Handle missing values

print("\nSHAPE BEFORE CLEANING")
print(df.shape)

# Orders without an ID or date cannot be reliably identified
# or placed in the correct time period, so drop those rows.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing quantities with the column mean to retain
# otherwise usable sales records.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

print("\nSHAPE AFTER CLEANING")
print(df.shape)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# EXERCISE 4: Fix data types

df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("\nBAD DATES")
print(df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace(
    "$", "", regex=False
)
df["unit_price"] = df["unit_price"].str.replace(
    ",", "", regex=False
)
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue for each order.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUPDATED DATA TYPES")
print(df.dtypes)

# EXERCISE 5: Check duplicates

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

shape_before_duplicates = df.shape
df = df.drop_duplicates()

print("SHAPE BEFORE REMOVING DUPLICATES:", shape_before_duplicates)
print("SHAPE AFTER REMOVING DUPLICATES:", df.shape)

# EXERCISE 6: Descriptive statistics

print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

# Negative revenues are retained because they represent
# legitimate customer returns and refunds.
#
# Quantity Sold = 9999 is a placeholder, not a real order.
# Remove these rows because they would distort sales analysis.

placeholder_count = (df["quantity_sold"] == 9999).sum()
print("\n9999 QUANTITY PLACEHOLDERS:", placeholder_count)

df = df[df["quantity_sold"] != 9999]

# EXERCISE 7: Save cleaned data

df.to_csv("data/clean_sales.csv", index=False)

print("\nRELOADING CLEANED CSV")
reloaded = pd.read_csv("data/clean_sales.csv")
reloaded.info()

print("\nRELOADING WITH PARSED DATES")
reloaded = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)
reloaded.info()

print("\nFINAL DATASET SHAPE:", reloaded.shape)
print("\nSUCCESS: clean_sales.csv has been created!")

