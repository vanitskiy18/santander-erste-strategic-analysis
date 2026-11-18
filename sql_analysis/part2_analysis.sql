USE santander_erste_analysis;

-- Retrieve the same metrics for Poland and Erste's existing local markets.
select country_code, metric, value from local_markets_2024
order by metric, value desc;

-- Calculate Poland's share and Erste Group's existing share
-- in the combined value of each selected 2024Q4 metric.
select erste_2024.metric as metric, 
round(value/(value+pl_value), 3) as erste_share, 
round(pl_value/(value+pl_value), 3) as poland_share
from erste_2024
left join (select metric, value as pl_value from local_markets_2024
where country_code = 'PL') as poland
on erste_2024.metric = poland.metric

