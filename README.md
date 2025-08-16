# PATCH v8 — Continuous trading + Extended-hours + Finnhub rate limiter
- **Extended-hours entries** enabled; exits remain regular-hours only (Alpaca constraint).
- Adds a **per-minute rate limiter** for Finnhub calls (defaults to 50/min) to prevent batches returning no data.
- Keeps continuous loop, account/PnL line, tick-size rounding, listed-only universe, and trailing stops.

You can tune in `config.py`:
- `FINNHUB_MAX_CALLS_PER_MIN` — lower if you still see `[WARN] Empty batch (rate=...)`
- `SCAN_BATCH_SIZE`, `CONCURRENCY`, `BASE_SCAN_DELAY` — balance coverage vs. rate limits
