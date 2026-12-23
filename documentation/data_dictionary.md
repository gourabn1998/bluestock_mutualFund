## 1. clean_aum_by_fund_house

# dataset : aum_by_fund_house.csv

**Column Name** | **Data Type** | **Description**
date            | TEXT          | Date of the AUM record 
fund_house      | TEXT          | Name of the mutual fund company 
aum_lakh_crore  | FLOAT         | Assets under management, in lakh crore 
aum_crore       | BIGINT        | Assets under management, in crore 
num_schemes     | BIGINT        | Number of mutual fund schemes managed by the fund house 


## 2. clean_category_inflow_house

# dataset : clean_category_inflow_house.csv

**Column Name**  | **Data Type**  | **Description**
month            | TEXT           | 
category         | TEXT           | Mutual fund category 
net_inflow_crore | REAL           | Net fund inflow in crore 

## 3. Clean NAV

# dataset : clean_nav.csv 

**Column Name**  | **Data Type**   | **Description** 
amfi_code        | INTEGER         | Unique AMFI code 
date             | DATE            | Date of the NAV record 
nav              | FLOAT           | Net Asset Value 
day              | TEXT            | Day  

## 4. Clean Performance

# dataset : clean_performance.csv

**Column Name**    | **Data Type**  | **Description**
amfi_code          | INTEGER        | Unique AMFI code
scheme_name        | TEXT           | Name of the mutual fund scheme 
fund_house         | TEXT           | Name of the mutual fund company
category           | TEXT           | Mutual fund category 
plan               | TEXT           | Mutual fund plan 
return_1yr_pct     | REAL           | Return over one year in percentage 
return_3yr_pct     | REAL           | Return over three years in percentage 
return_5yr_pct     | REAL           | Return over five years in percentage 
benchmark_3yr_pct  | REAL           | Benchmark return over three years in percentage 
alpha              | REAL           | Excess return compared with the benchmark 
beta               | REAL           | Measure of sensitivity to market movements 
sharpe_ratio       | REAL           | Return earned for each unit of total risk 
sortino_ratio      | REAL           | Return earned for each unit of downside risk 
std_dev_ann_pct    | REAL           | Annualised standard deviation, measuring return volatility 
max_drawdown_pct   | REAL           | Largest peak-to-trough decline in value, in percentage 
aum_crore          | INTEGER        | Assets under management in crore
expense_ratio_pct  | REAL           | Annual expense ratio in percentage 
morningstar_rating | INTEGER        | Morningstar fund rating 
risk_grade         | TEXT           | Risk category assigned to the fund 


## 5. Clean Transactions

# dataset : clean_transactions.csv

**Column Name**    | **Data Type** | **Description**
investor_id        | TEXT          | Unique ID of the investor
transaction_date   | TEXT          | Date of the transaction
amfi_code          | INTEGER       | Unique AMFI code
transaction_type   | TEXT          | Type of transaction
amount_inr         | INTEGER       | Transaction amount in Indian Rupees
state              | TEXT          | State where the investor is located
city               | TEXT          | City where the investor is located
city_tier          | TEXT          | Tier classification of city
age_group          | TEXT          | Age group of the investor
gender             | TEXT          | Gender of the investor
annual_income_lakh | REAL          | Investor's annual income in lakh rupees
payment_mode       | TEXT          | Mode used to make the transaction
kyc_status         | TEXT          | KYC verification status of the investor


## 6. Cleaned Benchmark Indices

# dataset : cleaned_benchmark_indices.csv

**Column Name** | **Data Type** | **Description**
date            | TEXT          | Date
index_name      | TEXT          | Name of the market index
close_value     | REAL          | Closing value of the benchmark index


## 7. Cleaned Fund Master

# dataset : cleaned_fund_master.csv

**Column Name** | **Data Type** | **Description**
amfi_code          | INTEGER | Unique AMFI code
fund_house         | TEXT    | Name of the mutual fund
scheme_name        | TEXT    | Name of the mutual fund scheme
category           | TEXT    | Mutual fund category
sub_category       | TEXT    | Mutual fund sub-category
plan               | TEXT    | Mutual fund plan, such as Regular or Direct
launch_date        | TEXT    | Date on which the mutual fund scheme was launched
benchmark          | TEXT    | Benchmark index
expense_ratio_pct  | REAL    | Annual expense ratio charged by the fund in percentage
exit_load_pct      | REAL    | Exit load charged on early redemption in percentage
min_sip_amount     | INTEGER | Minimum amount required to start a SIP
min_lumpsum_amount | INTEGER | Minimum amount required for a lump-sum investment
fund_manager       | TEXT    | Name of the fund manager
risk_category      | TEXT    | Risk category of the mutual fund scheme
sebi_category_code | TEXT    | SEBI category code of the mutual fund scheme


## 8. Cleaned Industry Folio

# dataset : cleaned_industry_folio.csv

**Column Name** | **Data Type** | **Description**
month               | TEXT |
total_folios_crore  | REAL | Total number of mutual fund folios
equity_folios_crore | REAL | Number of equity mutual fund folios
debt_folios_crore   | REAL | Number of debt mutual fund folios
hybrid_folios_crore | REAL | Number of hybrid mutual fund folios
others_folios_crore | REAL | Number of other mutual fund folios


## 9. Cleaned Monthly SIP

# dataset : cleaned_monthly_sip_inflows.csv

**Column Name**        | **Data Type** | **Description**
month                     | TEXT       | Month
sip_inflow_crore          | INTEGER    | Monthly SIP inflow 
active_sip_accounts_crore | REAL       | Number of active SIP accounts 
new_sip_accounts_lakh     | REAL       | Number of new SIP accounts
sip_aum_lakh_crore        | REAL       | SIP assets under management 
yoy_growth_pct            | REAL       | Year-over-year growth percentage


## 10. Cleaned Portfolio Holdings

# dataset : cleaned_portfolio_holding.csv

**Column Name** | **Data Type** | **Description**
amfi_code         | INTEGER     | Unique AMFI code
stock_symbol      | TEXT        | Stock market symbol
stock_name        | TEXT        | Name of the stock
sector            | TEXT        | Industry sector of the stock
weight_pct        | REAL        | Percentage weight of the stock in the portfolio
market_value_cr   | REAL        | Market value of the holding
current_price_inr | REAL        | Current stock price
portfolio_date    | TEXT        | Date of the portfolio holding record