import duckdb
from pathlib import Path


db_path = Path("Airbnb.db")

conn = duckdb.connect(db_path)

conn.query(f""" 
SELECT * FROM raw.listings;
""").show()