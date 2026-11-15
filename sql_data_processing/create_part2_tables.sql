use santander_erste_analysis;

create table local_markets_2024(
id int auto_increment primary key,
country_code char(2) not null,
metric varchar(50) not null,
value decimal(15, 3) not null,
period varchar(10) not null,

unique(country_code, metric, period));

create table erste_2024(
id int auto_increment primary key,
metric varchar(50) not null,
value decimal(15, 3) not null,
period varchar(10) not null,

unique(metric, period));