# Name:  AppPostgres  database.py
# Updated: 2023-06-06

"""
# psql -h 172.16.23.11 -U postgres
# CREATE ROLE netuser WITH LOGIN PASSWORD 'admin' CREATEDB CREATEROLE REPLICATION;
# CREATE DATABASE pink_poppy WITH ENCODING 'UTF8' LC_COLLATE='en_US.utf8' LC_CTYPE='en_US.utf8';
# \c pink_poppy
# DROP SCHEMA network;
# CREATE SCHEMA network;
# GRANT ALL ON SCHEMA network TO netuser;
"""
"""
# DROP TABLE network.types;
# CREATE TABLE network.types (
#     id                      SERIAL PRIMARY KEY,
#     name                    varchar(64)
# );
# INSERT INTO network.types (
#     name
#  ) values (
#     'Modem'
#  );
# SELECT * FROM network.types;
"""
"""
# DROP TABLE IF EXISTS network.devices;
# CREATE TABLE network.devices (
#     id                      SERIAL PRIMARY KEY,
#     name                    varchar(64),
#     description             varchar(64),
#     ipv4                    varchar(16),
#     mac_address             varchar(18),
#     model                   varchar(16),
#     port_count              integer,
#     spf_port_count          integer,
#     poe_port_count          integer,
#     poe_budget              numeric(5,2)
# );

# INSERT INTO network.devices (
#     name, description, port_count
# ) values (
#     'Modem-01',
#     'Brighthouse cable modem',
#     1
# );
# INSERT INTO network.devices (
#     name, description, ipv4, mac_address, model, port_count
# ) values (
#     'Router-03',
#     'Omada router device',
#     '172.16.252.1',
#     '10-27-F5-E7-79-67',
#     'ER605 v1.0',
#     5
# );
"""


### END DBK
