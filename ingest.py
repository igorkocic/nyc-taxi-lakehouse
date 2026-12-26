"""Bronze layer: put one month of yellow taxi trips in data/trips.parquet."""
import argparse, re, urllib.request
from pathlib import Path

import duckdb

URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{}.parquet"
TARGET = Path(__file__).parent / "data" / "trips.parquet"


def sample():
    """Made-up trips with the real column names, including some bad rows."""
    duckdb.sql(f"""COPY (
        SELECT TIMESTAMP '2026-01-01' + to_minutes(i * 17) AS tpep_pickup_datetime,
               TIMESTAMP '2026-01-01' + to_minutes(i * 17 + 5 + i % 30) AS tpep_dropoff_datetime,
               1 + i % 4 AS passenger_count, round(0.5 + i % 12, 2) AS trip_distance,
               1 + i % 20 AS PULocationID, 1 + i % 2 AS payment_type,
               CASE WHEN i % 50 = 0 THEN -5.0 ELSE 8.0 + i % 40 END AS total_amount
        FROM range(2000) t(i)) TO '{TARGET}' (FORMAT parquet)""")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    source = ap.add_mutually_exclusive_group(required=True)
    source.add_argument("--sample", action="store_true")
    source.add_argument("--month", help="YYYY-MM")
    args = ap.parse_args()
    TARGET.parent.mkdir(exist_ok=True)
    if args.sample:
        sample()
    else:
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", args.month):
            raise SystemExit("month must be YYYY-MM")
        partial = TARGET.with_suffix(".part")
        urllib.request.urlretrieve(URL.format(args.month), partial)
        partial.replace(TARGET)  # a broken download never replaces good data
    print(f"Wrote {TARGET}")


if __name__ == "__main__":
    main()
