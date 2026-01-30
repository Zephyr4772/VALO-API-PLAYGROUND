"""
VCT Pro API - Main Application
==============================
FastAPI entry point with all routes configured.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
from pathlib import Path

from .core.config import settings
from .api.v1 import matches, players, teams, news, events, search
from .schemas.responses import HealthResponse

# Static files directory
STATIC_DIR = Path(__file__).parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan handler.
    
    Runs on startup and shutdown.
    """
    # Startup
    print(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    print(f"📊 Debug mode: {settings.DEBUG}")
    print(f"🗄️  Database: {settings.DB_SERVER}/{settings.DB_NAME}")
    yield
    # Shutdown
    print("👋 Shutting down...")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
# VCT Pro API

Real-time Valorant esports data API.

## Features

- **Live Matches** - Real-time scores and match status
- **Upcoming Matches** - Scheduled match listings
- **Results** - Completed match history
- **Player Profiles** - Player stats, agent usage, match history
- **Team Info** - Team rosters, rankings, and event placements
- **Events** - Tournament info, standings, and brackets
- **Search** - Find players, teams, and events
- **News** - Latest esports news

## Data Sources

- [VLR.gg](https://vlr.gg) via vlrdevapi (primary)
- vlrggapi (backup/news)

## Rate Limits

- 100 requests per minute per IP
- Cache TTLs: Live (10s), Upcoming (60s), Results (5min)
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS middleware - allow all origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =============================================================================
# ROUTES
# =============================================================================

# Health check (root level)
@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["Health"],
    summary="Health check"
)
def health_check():
    """Check API health and database connection."""
    return HealthResponse(
        status="healthy",
        version=settings.APP_VERSION,
        database="not_configured"  # TODO: Check actual DB connection
    )


# API v1 routes
app.include_router(matches.router, prefix=settings.API_V1_PREFIX)
app.include_router(players.router, prefix=settings.API_V1_PREFIX)
app.include_router(teams.router, prefix=settings.API_V1_PREFIX)
app.include_router(events.router, prefix=settings.API_V1_PREFIX)
app.include_router(news.router, prefix=settings.API_V1_PREFIX)
app.include_router(search.router, prefix=settings.API_V1_PREFIX)


# Root redirect to playground (interactive UI)
@app.get("/", include_in_schema=False)
def root():
    """Redirect to interactive playground."""
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/playground")


# API Playground (interactive testing UI)
@app.get("/playground", include_in_schema=False)
def playground():
    """Serve the interactive API playground."""
    return FileResponse(STATIC_DIR / "playground.html")


# Static files for download (API reference)
@app.get("/static/{filename}", include_in_schema=False)
def serve_static(filename: str):
    """Serve static files like API reference."""
    return FileResponse(STATIC_DIR / filename)


# =============================================================================
# ERROR HANDLERS
# =============================================================================

from fastapi.responses import JSONResponse
from fastapi import Request


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler for unhandled errors."""
    return JSONResponse(
        status_code=500,
        content={
            "error": True,
            "message": "Internal server error",
            "code": "INTERNAL_ERROR",
            "status": 500,
            "detail": str(exc) if settings.DEBUG else None
        }
    )
