# %%
import pandas as pd

# %%
df_nav = pd.read_csv("C:/Users/USER/OneDrive/Desktop/project/data/raw/_nav_history.csv") 

# %%
df_nav.head()

# %%
df_nav.shape

# %%
df_nav.info()

# %%
df_nav.isnull().sum()

# %%
df_nav.duplicated().sum()

# %%
df_nav["date"] = pd.to_datetime(df_nav["date"])

df_nav["date"].dtype

# %%
df_nav = df_nav.sort_values (by=["amfi_code","date"])

# %%
df_nav["day"] = df_nav["date"].dt.day_name()
df_nav

# %%
df_nav[(df_nav["day"]=="Saturday")|(df_nav["day"]=="Sunday")]

# %%
df_nav["nav"] = df_nav["nav"].ffill()

# %%
df_nav.duplicated().sum()

# %%
df_nav[df_nav["nav"]<=0]

# %%
df_nav.to_csv("C:/Users/USER/OneDrive/Desktop/project/data/processed/clean_nav.csv", index=False)

# %%



