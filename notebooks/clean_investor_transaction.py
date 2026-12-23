# %%
import pandas as pd
import re

# %%
df_investor_trans = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_investor_transactions.csv")

# %%
df_investor_trans.head()

# %%
df_investor_trans.shape

# %%
df_investor_trans.info()

# %%
df_investor_trans["transaction_type"].value_counts()

# %%
df_investor_trans["transaction_type"].unique()

# %%
def standard_trans (result):
    result = re.sub(r'\s+','',str(result)).strip()

    if re.fullmatch(r'sip',result, flags=re.IGNORECASE):
        return "SIP"
    elif re.fullmatch (r'redemption',result, flags=re.IGNORECASE):
        return "Redemption"
    elif re.fullmatch (r'lumpsum',result, flags=re.IGNORECASE):
        return "Lumpsum"
    else:
        return result 

# %%
df_investor_trans["transaction_type"] = df_investor_trans["transaction_type"].apply(standard_trans)

# %%
df_investor_trans["transaction_type"]

# %%
(df_investor_trans["amount_inr"]<0).sum()

# %%
df_investor_trans["kyc_status"].unique()

# %%
df_investor_trans["kyc_status"].value_counts()

# %%
df_investor_trans["transaction_date"] = pd.to_datetime(df_investor_trans["transaction_date"])

# %%
df_investor_trans["transaction_date"].dtype

# %%
df_investor_trans.to_csv("C:/Users/USER/OneDrive/Desktop/project/data/processed/clean_transactions.csv", index=False)

# %%



