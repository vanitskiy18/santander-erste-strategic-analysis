use santander_erste_analysis;

create table santander_dynamic(
id int auto_increment primary key,
country varchar(20) not null,
country_code char(2) not null,
metric varchar(50) not null,
value decimal(15, 3) not null,
period varchar(10) not null,

unique(country, country_code, metric, period));

create table santander_changes(
id int auto_increment primary key,
country varchar(20) not null,
country_code char(2) not null,
metric varchar(50) not null,
absolute_change decimal(15,3) not null,
pct_change decimal(15, 3) not null,

unique(country, country_code, metric));