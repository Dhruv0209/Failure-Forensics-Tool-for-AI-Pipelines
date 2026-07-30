import os
import sys

# Ensure root directory is in sys.path for module resolution
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT_DIR)

from fastapi.responses import FileResponse
from src.forensics.api import app

@app.middleware("http")
async def fix_vercel_rewrites(request, call_next):
    matched_path = request.headers.get("x-matched-path")
    if matched_path:
        clean_path = matched_path.split("?")[0]
        if clean_path != request.scope["path"]:
            request.scope["path"] = clean_path
    return await call_next(request)

@app.get("/")
def serve_frontend():
    index_path = os.path.join(ROOT_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path, media_type="text/html")
    return {"error": "index.html not found"}

@app.get("/three.min.js")
def serve_threejs():
    three_path = os.path.join(ROOT_DIR, "three.min.js")
    if os.path.exists(three_path):
        return FileResponse(three_path, media_type="application/javascript")
    return {"error": "three.min.js not found"}

@app.get("/api")
def api_root():
    return {
        "status": "online",
        "service": "GitchLens Failure Forensics Tool API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": ["/v1/process", "/v1/traces", "/v1/analytics"]
    }

__all__ = ["app"]
