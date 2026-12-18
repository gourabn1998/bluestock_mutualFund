# Data quality summary
## Dataset
1. The data type of date columns of every dataset is wrong. It must be chaged to str to date_time data type.
2. For monthly_sip_inflow data set, there are 12 null values. It must be filled with some appropriate value.
3. Apart from above dataset, there are no missing or null value observed in those datasets
### Validate AMFI codes
After validating AMFI codes, there are no mising codes available. Every codes in fund_master_dataset exists in nav_history_dataset.
### Conclusion
Most datasets are good and do not contain any missing value apart from one dataset (monthly_sip_inflow).
