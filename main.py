"""
main.py — Barebones FastAPI mini-backend.

Run directly with:
    python main.py
"""

import random
from datetime import datetime, timezone

import uvicorn
from fastapi import FastAPI

app = FastAPI(title="Mini Backend", version="1.0.0")


@app.get("/")
def health_check():
    """Baseline health check endpoint."""
    return {
        "status": "online",
        "message": "Welcome to the mini FastAPI backend."
    }


@app.get("/api/data")
def get_data():
    """Mock telemetry endpoint."""
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device_id": "DEV-0042-MOCK",
        "readings": {
            "temperature": round(random.uniform(20.0, 35.0), 2),
            "status": True
        }
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
