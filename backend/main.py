"""Main application entry point for the Single House Management backend.

This module sets up the FastAPI application, includes routers, and configures
database connections. It follows the standard FastAPI project layout and
provides a clean separation between API, services, and models.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from api.contracts import router as contracts_router
from api.materials import router as materials_router

# Database initialization
from services.database import init_db

app = FastAPI(
    title="Single House Management API",
    description="API for managing single house construction contracts and materials.",
    version="0.1.0",
)

# Allow CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(contracts_router, prefix="/contracts", tags=["contracts"])
app.include_router(materials_router, prefix="/materials", tags=["materials"])

# Startup event to initialize database
@app.on_event("startup")
async def startup_event():
    await init_db()

# Simple health check endpoint
@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}
