from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.logging import app_logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    app_logger.info("Starting Enterprise AI Knowledge Assistant...")

    yield

    app_logger.info("Application shutdown completed.")