# API

Base path: `/api/v1`.

- `GET /dashboard/{scope_code}`: returns status, AMV, trend, MACD, breadth, reasons, and data quality.
- `GET /series/{scope_code}`: returns selected time-series fields.
- `GET /signals/{scope_code}`: returns historical classified states.
- `POST /calibration/import`: validates manual THS calibration CSV.
- `POST /calibration/run`: runs demo model-vs-external comparison.
- `GET /health/data`: returns data-health summary.
