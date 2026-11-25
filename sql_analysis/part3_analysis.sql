use santander_erste_analysis;

-- Retrieve quarterly dynamics for the selected Santander markets and metrics.
select country_code, metric, value, period
from santander_dynamic;

-- Return normalized quarterly values for each country and metric.
select country_code, metric, value / first_value(value) over(
partition by country_code, metric order by period) * 100 as value,
period from santander_dynamic;

-- Retrieve 2024 vs 2023 absolute and percentage changes
-- for each selected metric and country.
select country_code, metric, absolute_change, pct_change
from santander_changes
