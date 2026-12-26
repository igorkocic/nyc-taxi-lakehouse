-- fails if the daily mart loses or duplicates trips
select 1
where (select sum(trips) from {{ ref('daily_revenue') }})
   <> (select count(*) from {{ ref('stg_trips') }})
