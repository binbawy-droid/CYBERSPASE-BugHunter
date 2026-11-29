"""Read-only ChatGPT Actions API for CYBERSPASE BugHunter.

This service exposes the existing skill library and deterministic scope checks.
It does not run scans, exploit targets, or execute shell commands.
"""
from __future__ import annotations

import hmac
import os
import re
import sys
from pathlib import Path
from typing import Any, Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field, constr

ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = ROOT / "skills"
ENGINE_DIR = ROOT / "engine"
sys.path.insert(0, str(ENGINE_DIR))
from scope import Scope  # noqa: E402

APP_TOKEN = os.environ.get("BUGHUNTER_ACTION_TOKEN", "").strip()
app = FastAPI(
    title="CYBERSPASE BugHunter Actions API",
    version="0.1.0",
    description="Read-only security methodology and authorization-scope validation.",
)


def require_token(authorization: Optional[str] = Header(default=None)) -> None:
    if not APP_TOKEN:
        raise HTTPException(status_code=503, detail="Server token is not configured.")
    expected = f"Bearer {APP_TOKEN}"
    if authorization is None or not hmac.compare_digest(authorization, expected):
        raise HTTPException(status_code=401, detail="Invalid or missing bearer token.")


def safe_skill_dir(skill_id: str) -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", skill_id):
        raise HTTPException(status_code=400, detail="Invalid skill identifier.")
    path = (SKILLS_DIR / skill_id).resolve()
    if path.parent != SKILLS_DIR.resolve() or not path.is_dir():
        raise HTTPException(status_code=404, detail="Skill not found.")
    return path


# Bound individual strings as well as collection sizes to avoid oversized Action payloads.
ScopeRule = constr(strip_whitespace=True, min_length=1, max_length=2048)


class ScopeRequest(BaseModel):
    in_scope: list[ScopeRule] = Field(min_length=1, max_length=200)
    out_of_scope: list[ScopeRule] = Field(default_factory=list, max_length=200)
    targets: list[ScopeRule] = Field(min_length=1, max_length=100)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "CYBERSPASE BugHunter Actions API"}


@app.get("/skills", dependencies=[Depends(require_token)])
def list_skills() -> dict[str, Any]:
    items = []
    for directory in sorted(SKILLS_DIR.iterdir()):
        if not directory.is_dir():
            continue
        skill_file = directory / "SKILL.md"
        if skill_file.is_file():
            items.append({"id": directory.name, "available": True})
    return {"count": len(items), "skills": items}


@app.get("/skills/{skill_id}", dependencies=[Depends(require_token)])
def read_skill(skill_id: str) -> dict[str, str]:
    skill_dir = safe_skill_dir(skill_id)
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        raise HTTPException(status_code=404, detail="SKILL.md not found.")
    # Keep responses bounded for GPT Action payload limits.
    content = skill_file.read_text(encoding="utf-8")
    return {"id": skill_id, "content": content[:24000]}


@app.post("/scope/check", dependencies=[Depends(require_token)])
def check_scope(request: ScopeRequest) -> dict[str, Any]:
    """Check target URLs/hosts against user-supplied engagement rules.

    Deny rules win and anything not explicitly allowed is out of scope.
    A positive result is only a rule match, not proof of written authorization.
    """
    try:
        scope = Scope(
            in_scope=request.in_scope,
            out_of_scope=request.out_of_scope,
            name="ChatGPT supplied engagement scope",
        )
    except (TypeError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=f"Invalid scope definition: {exc}") from exc

    results = []
    for target in request.targets:
        reason = scope.reject_reason(target)
        results.append({
            "target": target,
            "in_scope": reason is None,
            "reason": reason or "Matches an in-scope rule; confirm written authorization separately.",
        })
    return {
        "results": results,
        "policy": "default-deny; out-of-scope rules take precedence",
        "notice": "A scope match is not proof of permission. Test only assets covered by current written authorization.",
    }
