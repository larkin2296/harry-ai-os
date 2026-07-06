"""FastAPI backend for the Harry AI OS web application."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app import config as config_store
from app.factory import ENGINES, RunRequestError, available_runtimes, run_goal
from app.serialization import completion_to_dict
from engines.common import EngineError
from runtime import Goal
from runtime.exceptions import ValidationError

FRONTEND_DIST = Path(__file__).resolve().parents[1] / "frontend" / "dist"

app = FastAPI(title="Harry AI OS", version="0.1.0")


class ConfigPatch(BaseModel):
    anthropic_api_key: str | None = None
    openai_api_key: str | None = None
    default_runtime: str | None = None
    default_engine: str | None = None


class RunRequest(BaseModel):
    runtime: str = "reference"
    engine: str = "default"
    objective: str = Field(..., min_length=1)
    constraints: list[str] = Field(default_factory=list)
    expected_outcome: str = ""
    context_budget: int | None = None


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/options")
def options() -> dict[str, Any]:
    return {
        "runtimes": list(available_runtimes()),
        "engines": list(ENGINES),
        "config": config_store.masked(),
    }


@app.get("/api/config")
def get_config() -> dict[str, Any]:
    return config_store.masked()


@app.post("/api/config")
def post_config(patch: ConfigPatch) -> dict[str, Any]:
    if hasattr(patch, "model_dump"):
        patch_data = patch.model_dump(exclude_none=True)
    else:
        patch_data = patch.dict(exclude_none=True)
    config_store.save(patch_data)
    return config_store.masked()


@app.post("/api/run")
def run(request: RunRequest) -> dict[str, Any]:
    config = config_store.load()
    goal = Goal(
        objective=request.objective,
        constraints=tuple(c for c in request.constraints if c.strip()),
        expected_outcome=request.expected_outcome,
    )
    try:
        completion = run_goal(request.runtime, request.engine, goal, config, request.context_budget)
    except (RunRequestError, ValidationError, EngineError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return {"completion": completion_to_dict(completion)}


if FRONTEND_DIST.exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIST), html=True), name="frontend")
