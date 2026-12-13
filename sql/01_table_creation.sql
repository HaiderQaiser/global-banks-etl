CREATE DATABASE global_banks_db; -- run this line only once
USE global_banks_db;

CREATE TABLE global_banks_market_cap(
    rank int not null,
    bank_name varchar(150) not null,
    market_cap_usd_bn decimal(12,2),
    market_cap_inr_bn decimal(12,2),
    market_cap_gbp_bn decimal(12,2),
    market_cap_eur_bn decimal(12,2)
);