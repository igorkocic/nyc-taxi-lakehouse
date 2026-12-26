-- silver: typed, renamed, invalid trips removed
select
    tpep_pickup_datetime as pickup_at,
    tpep_dropoff_datetime as dropoff_at,
    cast(tpep_pickup_datetime as date) as pickup_date,
    PULocationID as pickup_zone_id,
    trip_distance,
    total_amount
from read_parquet('data/trips.parquet')
where total_amount > 0
  and trip_distance > 0
  and tpep_dropoff_datetime > tpep_pickup_datetime
