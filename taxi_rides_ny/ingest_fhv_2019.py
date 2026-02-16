import duckdb
import requests
from pathlib import Path

BASE_URL = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download"
DB_PATH = "/mnt/dezoomcamp_duckdb/taxi_rides_ny.duckdb"

def download_fhv_2019_to_parquet():
    taxi_type = "fhv"
    data_dir = Path("/mnt/dezoomcamp_duckdb/data") / taxi_type
    data_dir.mkdir(exist_ok=True, parents=True)

    for month in range(1, 13):
        parquet_filename = f"{taxi_type}_tripdata_2019-{month:02d}.parquet"
        parquet_filepath = data_dir / parquet_filename
        if parquet_filepath.exists():
            print(f"Skipping {parquet_filename} (already exists)")
            continue

        csv_gz_filename = f"{taxi_type}_tripdata_2019-{month:02d}.csv.gz"
        csv_gz_filepath = data_dir / csv_gz_filename

        url = f"{BASE_URL}/{taxi_type}/{csv_gz_filename}"
        print(f"Downloading {url}")
        r = requests.get(url, stream=True)
        r.raise_for_status()

        with open(csv_gz_filepath, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    f.write(chunk)

        print(f"Converting {csv_gz_filename} -> {parquet_filename}")
        con = duckdb.connect()
        con.execute(
            f"""
            COPY (
              SELECT * FROM read_csv_auto('{csv_gz_filepath}')
            )
            TO '{parquet_filepath}' (FORMAT PARQUET)
            """
        )
        con.close()

        csv_gz_filepath.unlink()

def load_into_duckdb():
    con = duckdb.connect(DB_PATH)
    con.execute("CREATE SCHEMA IF NOT EXISTS prod")
    con.execute("""
      CREATE OR REPLACE TABLE prod.fhv_tripdata AS
      SELECT * FROM read_parquet('/mnt/dezoomcamp_duckdb/data/fhv/*.parquet', union_by_name=true)
    """)
    con.close()

if __name__ == "__main__":
    download_fhv_2019_to_parquet()
    load_into_duckdb()
    print("Done: prod.fhv_tripdata created.")
