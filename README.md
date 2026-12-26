# NYC taxi lakehouse

**Problem:** raw trip files are not something a business can report on.

A small medallion pipeline: raw Parquet (bronze), cleaned trips (silver), daily and per-zone revenue (gold), with tests on every run. DuckDB and dbt, orchestrated by GitHub Actions.

```mermaid
flowchart LR
  A[TLC Parquet] --> B[ingest.py] --> C[stg_trips] --> D[daily_revenue]
  C --> E[zone_revenue]
```

## Run it
```bash
pip install -r requirements.txt
python ingest.py --month 2026-01     # real data; or --sample for made-up trips
dbt build --profiles-dir .
```
To run real data on GitHub: Actions, then pipeline, then Run workflow.

## Limits
- One month at a time, full rebuild, no schedule.
- Real files can contain stray dates outside the month.

---
**Need a pipeline like this?** Contact me through my GitHub profile.
