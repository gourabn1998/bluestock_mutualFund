# %%
import pandas as pd
import numpy as np

# %%
df_scheme = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw//_scheme_performance.csv")

# %%
df_scheme.head()

# %%
df_scheme.info()

# %%
df_scheme.duplicated().sum()

# %%
df_scheme[["return_1yr_pct","return_3yr_pct","return_5yr_pct"]].dtypes

# %%
(df_scheme["sharpe_ratio"]<0).sum()

# %%
(df_scheme.loc[(df_scheme["expense_ratio_pct"]>=0.1) & (df_scheme["expense_ratio_pct"]<=2.5),
              ["amfi_code","scheme_name","expense_ratio_pct"]
]).sort_values(by="expense_ratio_pct")

# %%
df_scheme.to_csv("C:/Users/USER/OneDrive/Desktop/project/data/processed/clean_performance.csv")

# %%



