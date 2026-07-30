import os
import sys

# Ensure root directory is in sys.path for module resolution
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.forensics.api import app

@app.middleware("http")
async def fix_vercel_rewrites(request, call_next):
    # Vercel sets x-matched-path header when rewriting requests to /api/index.py
    matched_path = request.headers.get("x-matched-path")
    if matched_path:
        clean_path = matched_path.split("?")[0]
        if clean_path != request.scope["path"]:
            request.scope["path"] = clean_path
    return await call_next(request)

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
