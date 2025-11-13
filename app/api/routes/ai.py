"""AI-powered writing assistance endpoints."""

from typing import Annotated, Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_ai_client_dependency, get_current_user
from app.db.session import get_db
from app.models.user_snapshot import UserSnapshot
from app.schemas.ai import (
    EditPassRequest,
    EditPassResponse,
    ExpandRequest,
    ExpandResponse,
    OutlineRequest,
    OutlineResponse,
    PlanRequest,
    PlanResponse,
    RewriteRequest,
    RewriteResponse,
    ScoreRequest,
    ScoreResponse,
    ShortenRequest,
    ShortenResponse,
)
from app.schemas.user import CurrentUser
from app.services.ai_engine import AIClient

router = APIRouter(prefix="/ai", tags=["ai"])


def get_user_style_profile(db: Session, user_id: str) -> Optional[dict]:
    """Helper to get user's style profile."""
    snapshot = db.query(UserSnapshot).filter(UserSnapshot.user_id == user_id).first()
    return snapshot.style_profile if snapshot else None


@router.post("/rewrite", response_model=RewriteResponse)
def rewrite_text(
    request: RewriteRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
    ai_client: Annotated[AIClient, Depends(get_ai_client_dependency)],
) -> RewriteResponse:
    """
    Rewrite text with optional instructions and style profile.

    The user's style profile is automatically loaded if available.
    """
    style_profile = get_user_style_profile(db, current_user.user_id)

    rewritten = ai_client.rewrite(
        text=request.text,
        instructions=request.instructions,
        style_profile=style_profile,
    )

    return RewriteResponse(
        original_text=request.text,
        rewritten_text=rewritten,
        mode=request.mode,
        metadata={"user_tier": current_user.tier},
    )


@router.post("/expand", response_model=ExpandResponse)
def expand_text(
    request: ExpandRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
    ai_client: Annotated[AIClient, Depends(get_ai_client_dependency)],
) -> ExpandResponse:
    """
    Expand text with additional context and details.

    The user's style profile is automatically loaded if available.
    """
    style_profile = get_user_style_profile(db, current_user.user_id)

    expanded = ai_client.expand(
        text=request.text,
        instructions=request.instructions,
        style_profile=style_profile,
    )

    return ExpandResponse(
        original_text=request.text,
        expanded_text=expanded,
        metadata={"user_tier": current_user.tier},
    )


@router.post("/shorten", response_model=ShortenResponse)
def shorten_text(
    request: ShortenRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
    ai_client: Annotated[AIClient, Depends(get_ai_client_dependency)],
) -> ShortenResponse:
    """
    Shorten text while preserving key points.

    The user's style profile is automatically loaded if available.
    """
    style_profile = get_user_style_profile(db, current_user.user_id)

    shortened = ai_client.shorten(
        text=request.text,
        style_profile=style_profile,
    )

    return ShortenResponse(
        original_text=request.text,
        shortened_text=shortened,
        metadata={"user_tier": current_user.tier},
    )


@router.post("/outline", response_model=OutlineResponse)
def generate_outline(
    request: OutlineRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    ai_client: Annotated[AIClient, Depends(get_ai_client_dependency)],
) -> OutlineResponse:
    """
    Generate an outline from text or a goal.

    Provide either text to outline or a goal to create an outline for.
    """
    items = ai_client.outline(
        text=request.text,
        goal=request.goal,
    )

    return OutlineResponse(
        items=items,
        metadata={"user_tier": current_user.tier},
    )


@router.post("/plan", response_model=PlanResponse)
def generate_plan(
    request: PlanRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    ai_client: Annotated[AIClient, Depends(get_ai_client_dependency)],
) -> PlanResponse:
    """
    Generate a plan to achieve a goal.

    Creates a step-by-step plan with optional context.
    """
    steps = ai_client.plan(
        goal=request.goal,
        context=request.context,
    )

    return PlanResponse(
        goal=request.goal,
        steps=steps,
        metadata={"user_tier": current_user.tier},
    )


@router.post("/score", response_model=ScoreResponse)
def score_text(
    request: ScoreRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    ai_client: Annotated[AIClient, Depends(get_ai_client_dependency)],
) -> ScoreResponse:
    """
    Score text on multiple dimensions.

    Returns scores for clarity, tone, persuasion, and overall quality.
    """
    scores = ai_client.score(request.text)

    return ScoreResponse(
        clarity=scores["clarity"],
        tone=scores["tone"],
        persuasion=scores["persuasion"],
        overall=scores["overall"],
        metadata={"user_tier": current_user.tier},
    )


@router.post("/edit-pass", response_model=EditPassResponse)
def edit_pass(
    request: EditPassRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
    ai_client: Annotated[AIClient, Depends(get_ai_client_dependency)],
) -> EditPassResponse:
    """
    Perform an edit pass on text with a specific mode.

    Modes:
    - grammar: Fix grammar and spelling
    - persuasion: Optimize for persuasive writing
    - defence: Strengthen defensive arguments
    - pitch: Optimize for pitch/sales writing
    """
    style_profile = get_user_style_profile(db, current_user.user_id)

    edited = ai_client.edit_pass(
        text=request.text,
        mode=request.mode,
        style_profile=style_profile,
    )

    return EditPassResponse(
        original_text=request.text,
        edited_text=edited,
        mode=request.mode,
        metadata={"user_tier": current_user.tier},
    )
