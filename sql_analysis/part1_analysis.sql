use santander_erste_analysis

-- GDP growth data for time-series visualization
select country_code, real_gdp_growth, year
from gdp
order by year, country_code;

-- Average real GDP growth by country for 2019-2024
select country_code, avg(real_gdp_growth) as avg_gdp_growth
from gdp
group by country_code;

-- Median real GDP growth by country for 2019-2024
with ranking as (
select country_code, real_gdp_growth,
row_number() over(partition by country_code order by real_gdp_growth) as rn,
count(*) over(partition by country_code) as cnt
from gdp)

select country_code, avg(real_gdp_growth) as median_gdp_growth
from ranking
where rn in (floor((cnt+1)/2), floor((cnt+2)/2))
group by country_code;

-- ECB time-series data for visualization of all four metrics
select metric, country_code, value, period
from ecb;

-- Latest available observation for each metric and country
select distinct metric, country_code, last_value(period)
over( partition by metric, country_code order by period
rows between unbounded preceding and unbounded following)
 as last_period, last_value(value)
over( partition by metric, country_code order by period
rows between unbounded preceding and unbounded following)
as last_observation
from ecb;

