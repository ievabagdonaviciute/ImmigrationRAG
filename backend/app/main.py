"""FastAPI application entrypoint.

This module builds the FastAPI app and wires in the API routers. It
intentionally contains no business logic: routing, retrieval, and
synthesis logic live in app/agents and app/services once those
milestones are built. This file only assembles the process.
"""

import logging

from fastapi import FastAPI

from app.api.routes import health
from app.config import get_settings

settings = get_settings()

logging.basicConfig(level=settings.log_level)

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Immigration information retrieval and analysis API",
)

app.include_router(health.router)
