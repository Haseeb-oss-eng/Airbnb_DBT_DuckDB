import duckdb
import os
from datapath import Src_Path


def get_conn():
    return duckdb.connect(str(Src_Path.DB_PATH))


def init_db():
    with get_conn() as db_conn:
        db_conn.execute("""CREATE SCHEMA IF NOT EXISTS raw;""")

        for file in os.listdir(Src_Path.SRC_DATA_PATH):
            file_path = os.path.join(Src_Path.SRC_DATA_PATH,file)

            table_name = file.split('.')[0]
            db_conn.execute(f"""CREATE TABLE IF NOT EXISTS raw."{table_name}" AS
                                SELECT * FROM read_csv_auto('{file_path}');""" )
            print(f"{table_name} is loaded into db")


if __name__ == '__main__':
    init_db()