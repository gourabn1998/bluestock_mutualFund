# %%
import pandas as pd

# %% [markdown]
# ## Anomalies in these 10 datasets
# 1. for aum_by_fund dataset : the data type of date column is incorrect. It should be date_time data type.
# 2. for category_inflows dataset : the data type of month column is incorrect. It should be date_time data type.
# 3. for industry_folio_count dataset : the data type of month column is incorrect. It should be date_time data type.
# 4. for monthly_sip inflow dataset : the data type of month column is incorrect. It should be date_time data type. This column (yoy_growth_pct) has 12 null value.
# 5. nav_history dataset : the data type of date column is incorrect. It should be date_time data type.       
# 6. port_folio_holding dataset : the data type of portfolio_ column is incorrect. It should be date_time data type.
# 7. benchmark_indices dataset : the data type of date column is incorrect. It should be date_time data type.

# %%
# Import each datasets

aum_by_fund_house = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_aum_by_fund_house.csv")
category_inflows = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_category_inflows.csv")
fund_master = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_fund_master.csv")
industry_folio_count = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_industry_folio_count.csv")
investor_transactions = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_investor_transactions.csv")
monthly_sip_inflows = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_monthly_sip_inflows.csv")
nav_history = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_nav_history.csv")
portfolio_holdings = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_portfolio_holdings.csv")
scheme_performance = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_scheme_performance.csv")
benchmark_indices = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/benchmark_indices.csv")


# %% [markdown]
# ### For "aum_by_fund_house" dataset
# 

# %%
aum_by_fund_house.head()

# %%
aum_by_fund_house.shape


# %%
aum_by_fund_house.columns

# %%
aum_by_fund_house.info()

# %%
aum_by_fund_house.duplicated().sum()

# %%
nummeric = aum_by_fund_house.select_dtypes(include="number").columns
(aum_by_fund_house[nummeric]<0).sum()

# %%
# Anomalies observation
# 1. Data columns in different format

# %% [markdown]
# ### For "category_inflows" dataset
# 

# %%
category_inflows.head()

# %%
category_inflows.shape

# %%
category_inflows.columns

# %%
category_inflows.info()

# %%
category_inflows.duplicated().sum()

# %%
numbers = category_inflows.select_dtypes(include="number").columns

(category_inflows[numbers]<0).sum()

# %%
# Anomalies observation
# 1. Data columns in different format

# %% [markdown]
# ### fundmaster dataset

# %%
fund_master.head()

# %%
fund_master.shape

# %%
fund_master.columns

# %%
fund_master.info()

# %%
fund_master.duplicated().sum()

# %%
numeric_columns = fund_master.select_dtypes(include="number").columns
(fund_master[numeric_columns]<0).sum()

# %% [markdown]
# ### industry_folio_count dataset

# %%
industry_folio_count.head()

# %%
industry_folio_count.shape

# %%
industry_folio_count.info()

# %%
industry_folio_count.duplicated().sum()

# %%
nummeric_1 = industry_folio_count.select_dtypes("number").columns
(industry_folio_count[nummeric_1]<0).sum()

# %% [markdown]
# ### investor_transactions dataset
# 

# %%
investor_transactions.head()

# %%
investor_transactions.shape

# %%
investor_transactions.info()

# %%
investor_transactions.duplicated().sum()

# %%
nummeric_2 = investor_transactions.select_dtypes("number").columns
(investor_transactions[nummeric_2]<0).sum()

# %% [markdown]
# ### monthly_sip_inflows dataset

# %%
monthly_sip_inflows.head()

# %%
monthly_sip_inflows.shape

# %%
monthly_sip_inflows.info()

# %%
monthly_sip_inflows.duplicated().sum()

# %%
nummeric_3 = monthly_sip_inflows.select_dtypes("number").columns
(monthly_sip_inflows[nummeric_3]<0).sum()

# %% [markdown]
# ### nav_history dataset

# %%
nav_history.head()

# %%
nav_history.shape

# %%
nav_history.info()

# %%
nav_history.duplicated().sum()

# %%
nummeric_4 = nav_history.select_dtypes("number").columns
(nav_history[nummeric_4]<0).sum()

# %% [markdown]
# ### portfolio_holdings dataset

# %%
portfolio_holdings.head()

# %%
portfolio_holdings.shape

# %%
portfolio_holdings.info()

# %%
portfolio_holdings.duplicated().sum()

# %%
nummeric_5 = portfolio_holdings.select_dtypes("number").columns
(portfolio_holdings[nummeric_5]<0).sum()

# %% [markdown]
# ### scheme_performance dataset

# %%
scheme_performance.head()

# %%
scheme_performance.shape

# %%
scheme_performance.info()

# %%
scheme_performance.duplicated().sum()

# %%
nummeric_6 = scheme_performance.select_dtypes("number").columns
(scheme_performance[nummeric_6]<0).sum()

# %%
scheme_performance.tail()

# %% [markdown]
# ### benchmark_indices dataset

# %%
benchmark_indices.head()

# %%
benchmark_indices.shape

# %%
benchmark_indices.info()

# %%
benchmark_indices.duplicated().sum()

# %%
nummeric_7 = benchmark_indices.select_dtypes("number").columns
(benchmark_indices[nummeric_7]<0).sum()

# %% [markdown]
# # understand fund master dataset

# %%
df = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_fund_master.csv")

# %%
df.head()

# %%
df.shape

# %%
df.info()

# %%
# print unique fund houses, categories, sub-categories, risk grades
print("unique fund house :")
df["fund_house"].unique()

# %%
print("unique category :")
df["category"].unique()

# %%
print("unique sub category :")
df["sub_category"].unique()

# %%
print("available risk grde :")
df["risk_category"].unique()

# %% [markdown]
# # Validate AMFI codes

# %%
df1_nav_history = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_nav_history.csv")
df2_fund_master = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_fund_master.csv")

# %%
df1_nav_history.head()


# %%
df2_fund_master.head()

# %%
df2_fund_master.info()
df1_nav_history.info()

# %%
nav_code = df1_nav_history["amfi_code"]
fund_master_code = df2_fund_master["amfi_code"]

# %%
matching_code = fund_master_code[fund_master_code.isin(nav_code)]

missing_code = fund_master_code[~fund_master_code.isin(nav_code)]


# %%
print (f"amfi code present in nav_history = {len(matching_code)}")
print (f"amfi codes do not exist in nav_history = {len(missing_code)}")

# %%
if len(missing_code)==0:
    print (f"validation has completed, there is no missing AMFI code. all codes are available")
else:
    print (f"after validation, there are {len(missing_code)} missing AMFI codes")


