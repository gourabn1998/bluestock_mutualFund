-- 1. Top 5 funds by AUM 

SELECT amfi_code,
scheme_name, fund_house, category, risk_grade, aum_crore
FROM clean_performance ORDER BY aum_crore DESC LIMIT 5;

-- 2. Average NAV per month

SELECT amfi_code, 
date (date, "start of month") AS month,
ROUND(AVG (nav),4) AS average_nav
FROM clean_nav
GROUP BY amfi_code, date (date, "start of month")
ORDER BY month;

-- 3. SIP inflow YoY growth

SELECT month, sip_inflow_crore, yoy_growth_pct FROM
cleaned_monthly_sip WHERE yoy_growth_pct IS NOT NULL
ORDER BY month;

-- 4. Transactions by state

SELECT state, sum(amount_inr) as total_amount
FROM clean_transactions
GROUP BY state;

-- 5. Funds with expense_ratio < 1%

SELECT scheme_name, fund_house, category, return_1yr_pct,
return_3yr_pct, return_5yr_pct, expense_ratio_pct
FROM clean_performance
WHERE expense_ratio_pct < 1 ;

-- 6. Top 10 fund house by aum

SELECT fund_house, sum(aum_crore) AS total_amount FROM
clean_aum_by_fund_house GROUP BY
fund_house ORDER BY sum(aum_crore) DESC
LIMIT 10;

-- 7. avg returtn by fund

SELECT fund_house, category,
round(avg(return_1yr_pct),3) AS 1yr_avg,
round(avg(return_3yr_pct),3) AS 3yr_avg,
round(avg(return_5yr_pct),3) AS 5yr_avg
FROM clean_performance GROUP BY
fund_house, category;

-- 8. Investor transaction category by age

SELECT age_group,
CASE
    WHEN age_group IN ("18-25","26-35") THEN "Young aged investor"
    WHEN age_group IN ("36-45", "46-55") THEN "Aged investor"
    ELSE "Senior investor"
END AS aged_category,
sum(amount_inr) as total_amount,
round(avg(amount_inr),3) AS avg_invest_amount
FROM clean_transactions
GROUP BY age_group;

-- 9. comparision between SIP and Lumpsum type

SELECT transaction_type,
sum(amount_inr) as total_amount,
round(avg(amount_inr),3) as avg_invest
FROM clean_transactions 
WHERE transaction_type IN ("SIP","Lumpsum")
GROUP BY transaction_type ORDER BY total_amount desc;


-- 10. MF risk analysis

SELECT scheme_name, fund_house,
category, risk_grade,
round(avg(std_dev_ann_pct),2) as avg_std,
round(avg(sharpe_ratio),2) as avg_sharpe,
round(avg(sortino_ratio),2) as avg_sortino
FROM clean_performance
GROUP BY scheme_name,fund_house, category,
risk_grade
ORDER BY avg(std_dev_ann_pct) desc;

-- 11. Top 15 mf with 1yr and 2yr return

SELECT scheme_name, fund_house, category,
return_1yr_pct, return_3yr_pct FROM clean_performance
WHERE return_1yr_pct IS NOT NULL AND return_3yr_pct
IS NOT NULL
ORDER BY return_1yr_pct DESC;

