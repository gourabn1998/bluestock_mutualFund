create table dim_fund (
    amfi_code text primary key,
    fund_house text,
    scheme_name text,
    category text,
    sub+_category text,
    plan_ text,
    launch_date date,
    benchmark text,
    expense_ratio_pct real,
    exit_load_pct real,
    min_sip_amount integer,
    min_lumpsum_amount integer,
    fund_manager text,
    risk_category text,
    sebi_category_code text
);


CREATE TABLE fact_nav (
amfi_code text,
nav_date date,
nav real,
daily_return real,
FOREIGN KEY (amfi_code)
REFERENCES dim_fund(amfi_code)
);

CREATE TABLE fact_transaction (
id integer PRIMARY KEY,
investor_id text,
transaction_date date,
amfi_code text,
transaction_type text,
amount_inr integer,
state text,
city text,
city_tier text,
age_group text,
gender text,
annual_income_lakh real,
payment_mode text,
kyc_status text,
FOREIGN KEY (amfi_code)
REFERENCES dim_fund (amfi_code)
);

CREATE TABLE fact_performance (
amfi_code text,
scheme_name text,
fund_house text,
category text,
plan_ text,
return_1yr_pct real,
return_3yr_pct real,
return_5yr_pct real,
benchmark_3yr_pct real,
alpha real,
beta real,
sharpe_ratio real,
sortino_ratio real,
std_dev_ann_pct nreal,
max_drawdown_pct real,
aum_crore integer,
expense_ratio_pct real,
morningstar_rating integer
risk_grade text,

FOREIGN KEY (amfi_code)
REFERENCES dim_fund (amfi_code)
);

CREATE TABLE fact_aum (
date_ date,
fund_house text,
aum_lakh_crore real,
aum_crore integer,
num_scheme integer
);

