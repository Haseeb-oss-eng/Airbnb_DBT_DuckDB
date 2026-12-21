import duckdb
from pathlib import Path


db_path = Path("Airbnb.db")

conn = duckdb.connect(db_path)

#--select table_type, table_name from information_schema.tables where table_schema = 'dbt_schema'
#--show schemas
conn.query(f""" 
delete from airbnb.bronze.bronze_hosts;
""").show()