select pickup_zone_id, count(*) as trips, round(sum(total_amount), 2) as revenue
from {{ ref('stg_trips') }}
group by pickup_zone_id
