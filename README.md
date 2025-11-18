# Media Dispatcher

Async FastAPI service that orchestrates "media jobs" (create, track, and complete via provider webhook) backed by SQLite and exposed via a minimal single-page frontend.

## Requirements

- Python 3.12+
- (Optional) Docker 24+

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and tweak values as desired.

## Run the API locally

```bash
uvicorn app.main:app --reload
```

The SPA is served from `/` and static assets are available at `/static`.

## Docker

```bash
docker build -t media-dispatcher .
docker run --env-file .env -p 8000:8000 media-dispatcher
```

## Manual Test Flow

### Health check

```bash
curl http://localhost:8000/healthz
```

### Create a job

```bash
curl -X POST http://localhost:8000/jobs \
  -H "Content-Type: application/json" \
  -H "X-API-Key: local-api-key" \
  -d '{"source_url": "https://example.com/video.mp4", "operation": "transcode"}'
```

### Fetch the job

```bash
curl http://localhost:8000/jobs/<job_id> \
  -H "X-API-Key: local-api-key"
```

### Simulate provider webhook

```bash
curl -X POST http://localhost:8000/webhook/provider \
  -H "Content-Type: application/json" \
  -H "X-Provider-Token: local-provider-token" \
  -d '{"job_id": "<job_id>", "status": "completed", "output_url": "https://example.com/output.mp4"}'
```

Replace `<job_id>` with the ID returned from the create request.

## Project Layout

```
app/
  core/          # config, db, security
  models/        # SQLAlchemy models
  schemas/       # Pydantic models
  services/      # Business logic
  api/routes/    # FastAPI routers
static/          # frontend SPA
```
