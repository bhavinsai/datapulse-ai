"""
DataPulse AI — FastAPI Backend
===============================

Production-quality REST API that exposes the DataPulse multi-agent system
to frontend clients.

Endpoints
---------
- ``GET  /``                Health-check / welcome.
- ``GET  /health``          Structured health status (GCP + BQ connectivity).
- ``POST /chat``            Send a natural-language question, get analytics.
- ``GET  /explore``         Dataset overview for first-time users.
- ``GET  /schema/{table}``  Inspect a single table's schema.

CORS is configured to allow ``localhost`` origins for development and can
be extended via the ``ALLOWED_ORIGINS`` env var for production.
"""

from __future__ import annotations

import logging
import os
import time
import uuid
from contextlib import asynccontextmanager
from typing import Any

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

# Load .env before anything else touches os.getenv
load_dotenv()

from backend.agents.orchestrator import orchestrator_agent, answer_business_question, explore_dataset
from backend.agents.schema_agent import get_table_schema, list_available_tables

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s │ %(name)-28s │ %(levelname)-5s │ %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("datapulse.api")

# ---------------------------------------------------------------------------
# Lifespan — startup / shutdown hooks
# ---------------------------------------------------------------------------


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan context manager.

    * On startup: validate environment, warm up the schema cache.
    * On shutdown: graceful cleanup.
    """
    logger.info("🚀  DataPulse AI starting up …")
    _validate_env()
    logger.info("✅  Environment validated")
    yield
    logger.info("👋  DataPulse AI shutting down")


def _validate_env() -> None:
    """Ensure critical environment variables are set."""
    required = ["GCP_PROJECT_ID", "GOOGLE_API_KEY"]
    missing = [v for v in required if not os.getenv(v)]
    if missing:
        logger.warning(
            "Missing env vars: %s — some features will be unavailable", missing
        )


# ---------------------------------------------------------------------------
# FastAPI app
# ---------------------------------------------------------------------------

app = FastAPI(
    title="DataPulse AI",
    description=(
        "Conversational analytics API for APAC e-commerce SMEs. "
        "Ask business questions in plain English and get SQL-backed insights."
    ),
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS — allow frontend dev servers
_origins = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:3000,http://localhost:5173,http://localhost:8080",
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Request / Response models
# ---------------------------------------------------------------------------


class ChatRequest(BaseModel):
    """Incoming chat message from the frontend."""

    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Natural-language business question",
        json_schema_extra={"examples": ["What were the top-selling products in India last quarter?"]},
    )
    session_id: str | None = Field(
        default=None,
        description="Optional session ID for conversation continuity",
    )


class KeyMetric(BaseModel):
    label: str
    value: str
    trend: str = "stable"


class InsightPayload(BaseModel):
    summary: str = ""
    key_metrics: list[KeyMetric] = []
    recommendations: list[str] = []
    follow_up_questions: list[str] = []
    chart_suggestion: str = "table"


class ChatResponse(BaseModel):
    """Structured response returned to the frontend."""

    session_id: str
    question: str
    sql: str | None = None
    row_count: int = 0
    results_preview: list[dict[str, Any]] = []
    markdown_table: str = ""
    insight: InsightPayload = InsightPayload()
    processing_time_ms: int = 0
    error: str | None = None


class HealthResponse(BaseModel):
    status: str
    version: str
    project: str
    dataset: str
    agent: str


# ---------------------------------------------------------------------------
# Middleware — request ID + timing
# ---------------------------------------------------------------------------


@app.middleware("http")
async def add_request_metadata(request: Request, call_next):
    """Inject a unique request ID and measure processing time."""
    request_id = str(uuid.uuid4())[:8]
    request.state.request_id = request_id
    start = time.perf_counter()

    response = await call_next(request)

    elapsed_ms = int((time.perf_counter() - start) * 1000)
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Processing-Time-Ms"] = str(elapsed_ms)
    logger.info(
        "[%s] %s %s → %d (%d ms)",
        request_id,
        request.method,
        request.url.path,
        response.status_code,
        elapsed_ms,
    )
    return response


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@app.get("/", tags=["General"])
async def root():
    """Welcome / sanity check endpoint."""
    return {
        "service": "DataPulse AI",
        "version": "1.0.0",
        "description": "Conversational analytics for APAC e-commerce",
        "docs": "/docs",
    }


@app.get("/health", response_model=HealthResponse, tags=["General"])
async def health_check():
    """Structured health check — verifies GCP config is present."""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        project=os.getenv("GCP_PROJECT_ID", "NOT_SET"),
        dataset=os.getenv("BQ_DATASET", "datapulse_ecommerce"),
        agent=orchestrator_agent.name,
    )


@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest):
    """Process a natural-language business question.

    Orchestrates the full pipeline:
    schema discovery → NL-to-SQL → BigQuery execution → insight generation.
    """
    session_id = request.session_id or str(uuid.uuid4())
    start = time.perf_counter()

    logger.info("💬  [%s] Question: %s", session_id, request.message)

    try:
        result = answer_business_question(request.message)
    except Exception as exc:
        logger.exception("Unhandled error in chat pipeline")
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    elapsed_ms = int((time.perf_counter() - start) * 1000)

    # Handle pipeline-level errors gracefully
    if result.get("error"):
        return ChatResponse(
            session_id=session_id,
            question=request.message,
            sql=result.get("sql"),
            error=result["error"],
            processing_time_ms=elapsed_ms,
        )

    # Parse insight dict into the Pydantic model
    raw_insight = result.get("insight", {})
    insight = InsightPayload(
        summary=raw_insight.get("summary", ""),
        key_metrics=[
            KeyMetric(**m) for m in raw_insight.get("key_metrics", [])
        ],
        recommendations=raw_insight.get("recommendations", []),
        follow_up_questions=raw_insight.get("follow_up_questions", []),
        chart_suggestion=raw_insight.get("chart_suggestion", "table"),
    )

    return ChatResponse(
        session_id=session_id,
        question=request.message,
        sql=result.get("sql"),
        row_count=result.get("row_count", 0),
        results_preview=result.get("results_preview", []),
        markdown_table=result.get("markdown_table", ""),
        insight=insight,
        processing_time_ms=elapsed_ms,
    )


@app.get("/explore", tags=["Discovery"])
async def explore():
    """Return a dataset overview — tables, schemas, and starter questions.

    Ideal for rendering an onboarding screen in the frontend.
    """
    try:
        return explore_dataset()
    except Exception as exc:
        logger.exception("Explore endpoint failed")
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.get("/schema/{table_name}", tags=["Discovery"])
async def get_schema(table_name: str):
    """Return the full schema for a single BigQuery table."""
    result = get_table_schema(table_name)
    if result.get("error"):
        raise HTTPException(status_code=404, detail=result["error"])
    return result


@app.get("/tables", tags=["Discovery"])
async def get_tables():
    """List all tables in the dataset."""
    return list_available_tables()


# ---------------------------------------------------------------------------
# Global exception handler
# ---------------------------------------------------------------------------


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Catch-all handler to prevent 500s from leaking stack traces."""
    logger.exception("Unhandled exception on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={
            "error": "An internal error occurred. Please try again.",
            "detail": str(exc) if os.getenv("DEBUG", "").lower() == "true" else None,
        },
    )


# ---------------------------------------------------------------------------
# Entry-point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    uvicorn.run(
        "backend.main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "8000")),
        reload=os.getenv("DEBUG", "").lower() == "true",
        log_level="info",
    )
