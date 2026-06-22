import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import sqlalchemy as sa
import requests
from pathlib import Path

# reading 10 csv files into a dictionary of dataframes
df = {}

for file in Path("../data/raw").iterdir():
    if file.suffix == ".csv":
        df[file.stem] = pd.read_csv(file)
print(df.keys())

# df1
print("SHAPE:",df['01_fund_master'].shape)
print("DATA TYPES:",df['01_fund_master'].dtypes)
print(df['01_fund_master'].head())
# ANOMALY: date column data type is str

#df2
print("SHAPE:",df['02_nav_history'].shape)
print("DATA TYPES:",df['02_nav_history'].dtypes)
print(df['02_nav_history'].head())
# ANOMALY: date column data type is str

#df3
print("SHAPE:",df['03_aum_by_fund_house'].shape)
print("DATA TYPES:",df['03_aum_by_fund_house'].dtypes)
print(df['03_aum_by_fund_house'].head())
# ANOMALY: date column data type is str

#df4
print("SHAPE:",df['04_monthly_sip_inflows'].shape)
print("DATA TYPES:",df['04_monthly_sip_inflows'].dtypes)
print(df['04_monthly_sip_inflows'].head())
# ANOMALY: month column data type is str, yoy_growth_pct has 12 NaN values (25%)

#df5
print("SHAPE:",df['05_category_inflows'].shape)
print("DATA TYPES:",df['05_category_inflows'].dtypes)
print(df['05_category_inflows'].head())
# ANOMALY: month column data type is str

#df6
print("SHAPE:",df['06_industry_folio_count'].shape)
print("DATA TYPES:",df['06_industry_folio_count'].dtypes)
print(df['06_industry_folio_count'].head())
# ANOMALY: month column data type is str

#df7
print("SHAPE:",df['07_scheme_performance'].shape)
print("DATA TYPES:",df['07_scheme_performance'].dtypes)
print(df['07_scheme_performance'].head())

#df8
print("SHAPE:",df['08_investor_transactions'].shape)
print("DATA TYPES:",df['08_investor_transactions'].dtypes)
print(df['08_investor_transactions'].head())
# ANOMALY: transaction_date column data type is str

#df9
print("SHAPE:",df['09_portfolio_holdings'].shape)
print("DATA TYPES:",df['09_portfolio_holdings'].dtypes)
print(df['09_portfolio_holdings'].head())
# ANOMALY: portfolio_date column data type is str

#df10
print("SHAPE:",df['10_benchmark_indices'].shape)
print("DATA TYPES:",df['10_benchmark_indices'].dtypes)
print(df['10_benchmark_indices'].head())
# ANOMALY: date column data type is str

print("EXPORING FUND MASTER DATASET")
fund_master = df['01_fund_master']

print(fund_master['fund_house'].unique(), end="\n\n")
print(fund_master['category'].unique(), end="\n\n")
print(fund_master['sub_category'].unique(), end="\n\n")
print(fund_master['risk_category'].unique())

# VALIDATE AMFI CODES IN FUND MASTER AND NAV HISTORY DATASETS
fund_codes = set(df['01_fund_master']['amfi_code'])
nav_codes = set(df['02_nav_history']['amfi_code'])
missing_codes = fund_codes - nav_codes
print("Missing codes:", len(missing_codes))
print(missing_codes)
print()
# DATA QUALITY SUMMARY
print("""
      Data quality checks were performed on all datasets. Most datasets were structurally consistent with appropriate
      column types and no major integrity issues. Several date-related columns (date, month, transaction_date, portfolio_date) 
      were stored as string objects and may require conversion to datetime format for analysis. The `yoy_growth_pct` column in the monthly 
      SIP inflows dataset contained 12 missing values (25% of records). Validation of AMFI scheme codes confirmed that all codes present 
      in `fund_master` were found in `nav_history`, indicating successful linkage between scheme metadata and NAV records.
""")