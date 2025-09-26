# FastAPI + LaunchDarkly (Prod-Ready) — No Docker

Production-grade FastAPI app wired to the LaunchDarkly Python SDK (no Docker).

## Features
- Single, reusable LD client (startup/shutdown lifecycle)
- `variation_detail` to capture **reasons** (loggable; optionally returned when `APP_DEBUG_REASONS=true`)
- Health (`/healthz`) and readiness (`/readyz`) endpoints
- Gunicorn + Uvicorn worker config
- `.env.example` for config

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add your LD_SDK_KEY
```

### Development (auto-reload)
```bash
uvicorn asgi:app --reload
```

### Production (Gunicorn + Uvicorn worker)
```bash
export $(grep -v '^#' .env | xargs)  # or use a proper secret manager
gunicorn asgi:app -c gunicorn.conf.py
```

## Endpoints
- `GET /feature` — evaluates `LD_FLAG_KEY` using headers → context mapping  
  Headers (optional): `x-user-id`, `x-account-id`, `x-plan`
- `GET /healthz` — liveness
- `GET /readyz` — readiness (true when LD client is initialized)

## Notes
- Keep `APP_DEBUG_REASONS=false` in production to avoid leaking rule internals.
- If you run an LD Relay Proxy, set `LD_RELAY_PROXY_BASE_URI` to its base URI.
- Ship logs to your aggregator; reasons are helpful for rollout debugging.
