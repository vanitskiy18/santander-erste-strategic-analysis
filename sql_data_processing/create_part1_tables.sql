Create database if not exists santander_erste_analysis;

Use santander_erste_analysis;

create table ecb (
id int auto_increment primary key,
country_code char(2) not null,
metric varchar(20) not null,
value decimal(10, 4) not null,
period varchar(10) not null,
year int not null,

unique(country_code, metric, period));

create table gdp (
id int auto_increment primary key,
country_code char(2) not null,
real_gdp_growth decimal(10, 4) not null,
year int not null,
unique(country_code, year));

