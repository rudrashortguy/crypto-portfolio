"""
Track cryptocurrency portfolio
"""

from fastapi import FastAPI
import import datetime
import hashlib
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="crypto-portfolio", description="Track cryptocurrency portfolio")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "crypto-portfolio"}


@app.get("/api/info")
async def info():
    return {"name": "crypto-portfolio", "description": "Track cryptocurrency portfolio"}
