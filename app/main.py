from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import health, jobs, webhook
from app.core.db import init_db

app = FastAPI(title="Media Dispatcher")


@app.on_event("startup")
async def startup_event() -> None:
    await init_db()


app.include_router(health.router)
app.include_router(jobs.router)
app.include_router(webhook.router)

static_dir = Path("static")
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/")
async def root_index() -> FileResponse:
    index_path = static_dir / "index.html"
    if not index_path.exists():
        raise HTTPException(status_code=404, detail="Frontend not found")
    return FileResponse(index_path)
