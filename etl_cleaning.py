import pandas as pd
from pathlib import Path

#Paths

RAW_PATH = Path("online_retail.csv")
OUT_DIR = Path("data_cleaned")
OUT_DIR.mkdir(exist_ok=True)

# Load raw dataset
print("Loading raw dataset:", RAW_PATH)
df = pd.read_csv(RAW_PATH, encoding="ISO-8859-1")

# Basic string cleaning
for col in ["InvoiceNo", "StockCode", "Description", "Country"]:
    df[col] = df[col].astype(str).str.strip()

# Date parsing
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")

# Remove incomplete rows required for analysis
df = df.dropna(subset=["CustomerID", "Description", "InvoiceDate"])

# Remove invalid transactions
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Type normalization
df["CustomerID"] = df["CustomerID"].astype(int)

# Remove duplicate records
df = df.drop_duplicates()

# Derived metrics
# Revenue per line item
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Time attributes for BI analysis
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.month_name()

# Final validation
print("Final dataset shape:", df.shape)
print("Unique customers:", df["CustomerID"].nunique())

# Save clean dataset
clean_path = OUT_DIR / "online_retail_clean.csv"
df.to_csv(clean_path, index=False)
print("Clean dataset saved to:", clean_path)

# Data Dictionary
data_dictionary = [
    {
        "Column Name": "InvoiceNo",
        "Data Type": "String",
        "Description": "Unique identifier of a customer order (invoice).",
        "Rules / Transformations": "Whitespace stripped."
    },
    {
        "Column Name": "StockCode",
        "Data Type": "String",
        "Description": "Unique identifier of a product.",
        "Rules / Transformations": "Whitespace stripped."
    },
    {
        "Column Name": "Description",
        "Data Type": "String",
        "Description": "Product description.",
        "Rules / Transformations": "Missing values removed."
    },
    {
        "Column Name": "Quantity",
        "Data Type": "Integer",
        "Description": "Number of units sold per line item.",
        "Rules / Transformations": "Values ≤ 0 removed (returns and cancellations)."
    },
    {
        "Column Name": "UnitPrice",
        "Data Type": "Float",
        "Description": "Price per unit in GBP.",
        "Rules / Transformations": "Values ≤ 0 removed."
    },
    {
        "Column Name": "Revenue",
        "Data Type": "Float",
        "Description": "Total revenue per line item (Quantity × UnitPrice).",
        "Rules / Transformations": "Derived metric."
    },
    {
        "Column Name": "InvoiceDate",
        "Data Type": "Datetime",
        "Description": "Date and time of the transaction.",
        "Rules / Transformations": "Parsed from string; invalid dates removed."
    },
    {
        "Column Name": "Year",
        "Data Type": "Integer",
        "Description": "Year of the transaction.",
        "Rules / Transformations": "Extracted from InvoiceDate."
    },
    {
        "Column Name": "Month",
        "Data Type": "Integer",
        "Description": "Month of the transaction.",
        "Rules / Transformations": "Extracted from InvoiceDate."
    },
    {
        "Column Name": "MonthName",
        "Data Type": "String",
        "Description": "Month name of the transaction.",
        "Rules / Transformations": "Extracted from InvoiceDate."
    },
    {
        "Column Name": "CustomerID",
        "Data Type": "Integer",
        "Description": "Unique identifier of the customer.",
        "Rules / Transformations": "Missing values removed; cast to integer."
    },
    {
        "Column Name": "Country",
        "Data Type": "String",
        "Description": "Country where the customer is located.",
        "Rules / Transformations": "Whitespace stripped."
    }
]

dd_df = pd.DataFrame(data_dictionary)
dd_path = OUT_DIR / "data_dictionary.xlsx"
dd_df.to_excel(dd_path, index=False)
print("Data dictionary saved to:", dd_path)
