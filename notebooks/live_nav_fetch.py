# %%
import pandas as pd
import requests

# %% [markdown]
# ### for hdfc top 100

# %%
url = "https://api.mfapi.in/mf/125497"

data_request = requests.get(url)

# %%
data_request.status_code

# %%
data_json = data_request.json()

# %%
data_json.keys()

# %%
nav_data = data_json["data"]
df_nav_hdfc = pd.DataFrame(nav_data)


# %%
df_nav_hdfc.head()

# %%
# data type of date column is incorrect. It should be converted in date_time data type
df_nav_hdfc.info()

# %%
df_nav_hdfc.to_csv("HDFC_top100.csv", index=False)

# %% [markdown]
# ### for sbi bluechip

# %%
url_2 = "https://api.mfapi.in/mf/119551"
data_request_2 = requests.get(url_2)

# %%
data_request_2.status_code

# %%
sbi_json = data_request_2.json()

# %%
sbi_json.keys()

# %%
nav_sbi = sbi_json["data"]
df_nav_sbi = pd.DataFrame(nav_sbi)


# %%
df_nav_sbi.head()

# %%
# data type of date column is incorrect. It should be converted in date_time data type
df_nav_sbi.info()

# %%
df_nav_sbi.to_csv("SBI_nav_data.csv", index=False)

# %% [markdown]
# ### icici bluechip

# %%
url_3 = "https://api.mfapi.in/mf/120503"
data_request_3 = requests.get(url_3)

# %%
data_request_3.status_code

# %%
icici_json = data_request_3.json()

# %%
icici_json.keys()

# %%
nav_icici = icici_json["data"]
df_nav_icici = pd.DataFrame(nav_icici)

# %%
df_nav_icici.head()

# %%
# data type of date column is incorrect. It should be converted in date_time data type
df_nav_icici.info()

# %%
df_nav_icici.to_csv("ICICI_nav_data.csv", index=False)

# %% [markdown]
# ### nippon large cap

# %%
url_4 = "https://api.mfapi.in/mf/118632"
data_request_4 = requests.get(url_4)

# %%
data_request_4.status_code

# %%
nippon_json = data_request_4.json()

# %%
nippon_json.keys()

# %%
nav_nippon = nippon_json["data"]
df_nav_nippon = pd.DataFrame(nav_nippon)

# %%
df_nav_nippon.head()

# %%
# data type of date column is incorrect. It should be converted in date_time data type
df_nav_nippon.info()

# %%
df_nav_nippon.to_csv("Nippon_nav_data.csv", index=False)

# %% [markdown]
# ### axis bluechip

# %%
url_5 = "https://api.mfapi.in/mf/119092"
data_request_5 = requests.get(url_5)

# %%
data_request_5.status_code

# %%
axis_json = data_request_4.json()

# %%
axis_json.keys()

# %%
nav_axis = axis_json["data"]
df_nav_axis = pd.DataFrame(nav_axis)

# %%
# data type of date column is incorrect. It should be converted in date_time data type
df_nav_axis.info()

# %%
df_nav_axis.to_csv("Axis_nav_data.csv", index=False)

# %% [markdown]
# ### kotak bluechip

# %%
url_6 = "https://api.mfapi.in/mf/120841"
data_request_6 = requests.get(url_6)

# %%
data_request_6.status_code

# %%
kotak_json = data_request_6.json()

# %%
kotak_json.keys()

# %%
nav_kotak = kotak_json["data"]
df_nav_kotak = pd.DataFrame(nav_kotak)

# %%
# data type of date column is incorrect. It should be converted in date_time data type
df_nav_kotak.info()

# %%
df_nav_kotak.to_csv("Kotak_Nav_data.csv", index=False)

# %%



