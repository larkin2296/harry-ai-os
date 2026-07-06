"""Tests for the FastAPI web backend (no network, default engine)."""

from __future__ import annotations

import pytest

pytest.importorskip("fastapi")
pytest.importorskip("httpx")

from fastapi.testclient import TestClient

from app import config as config_store
from app.server import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Isolate config storage so tests never touch the developer's real keys.
    monkeypatch.setattr(config_store, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(config_store, "CONFIG_PATH", tmp_path / "config.json")
    return TestClient(app)


def test_options_lists_runtimes_and_engines(client):
    body = client.get("/api/options").json()
    assert "reference" in body["runtimes"]
    assert body["engines"] == ["default", "claude", "codex"]
    assert "config" in body


def test_config_roundtrip_never_leaks_keys(client):
    before = client.get("/api/config").json()
    assert before["anthropic_key_set"] is False
    assert "anthropic_api_key" not in before

    saved = client.post("/api/config", json={"anthropic_api_key": "secret-key", "default_engine": "claude"}).json()
    assert saved["anthropic_key_set"] is True
    assert saved["default_engine"] == "claude"
    assert "anthropic_api_key" not in saved
    assert "secret-key" not in str(saved)


def test_run_default_engine_completes(client):
    response = client.post(
        "/api/run",
        json={
            "runtime": "reference",
            "engine": "default",
            "objective": "review the project artifact",
            "expected_outcome": "a reviewed artifact",
        },
    )
    assert response.status_code == 200
    completion = response.json()["completion"]
    assert completion["status"] == "completed"
    assert completion["review"]["status"] == "accepted"
    assert len(completion["artifacts"]) == 1
    assert completion["artifacts"][0]["goal_id"] == completion["goal"]["id"]
    stages = [event["stage"] for event in completion["trace"]["events"]]
    assert stages[0] == "goal"
    assert stages[-1] == "completion"


def test_run_surfaces_review_findings(client):
    # Constraints with no providers/skills exercises the review layer: the
    # default review engine flags the missing context and requests changes.
    response = client.post(
        "/api/run",
        json={
            "runtime": "reference",
            "engine": "default",
            "objective": "review the project artifact",
            "constraints": ["keep it small"],
        },
    )
    assert response.status_code == 200
    completion = response.json()["completion"]
    assert completion["status"] == "review_required"
    assert completion["review"]["findings"]


def test_run_claude_engine_without_key_returns_400(client):
    response = client.post(
        "/api/run",
        json={"runtime": "reference", "engine": "claude", "objective": "do work"},
    )
    assert response.status_code == 400
    assert "ANTHROPIC_API_KEY" in response.json()["detail"]


def test_run_rejects_empty_objective(client):
    response = client.post("/api/run", json={"objective": ""})
    assert response.status_code == 422
