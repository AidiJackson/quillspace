"""AI engine service with multiple client implementations."""

from abc import ABC, abstractmethod
from typing import Any, Literal, Optional

from app.core.config import settings
from app.core.logging import get_logger
from app.schemas.ai import OutlineItem, PlanItem

logger = get_logger(__name__)


class AIClient(ABC):
    """Abstract base class for AI clients."""

    @abstractmethod
    def rewrite(
        self,
        text: str,
        instructions: Optional[str] = None,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Rewrite the given text."""
        pass

    @abstractmethod
    def expand(
        self,
        text: str,
        instructions: Optional[str] = None,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Expand the given text."""
        pass

    @abstractmethod
    def shorten(
        self,
        text: str,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Shorten the given text."""
        pass

    @abstractmethod
    def outline(
        self,
        text: Optional[str] = None,
        goal: Optional[str] = None,
    ) -> list[OutlineItem]:
        """Generate an outline."""
        pass

    @abstractmethod
    def plan(
        self,
        goal: str,
        context: Optional[str] = None,
    ) -> list[PlanItem]:
        """Generate a plan."""
        pass

    @abstractmethod
    def score(self, text: str) -> dict[str, float]:
        """Score the given text."""
        pass

    @abstractmethod
    def edit_pass(
        self,
        text: str,
        mode: Literal["grammar", "persuasion", "defence", "pitch"],
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Perform an edit pass on the text."""
        pass


class FakeAIClient(AIClient):
    """
    Fake AI client for testing and local development.

    Returns deterministic, predictable results.
    """

    def rewrite(
        self,
        text: str,
        instructions: Optional[str] = None,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Rewrite by adding a prefix."""
        prefix = "[REWRITTEN] "
        if instructions:
            prefix += f"[{instructions}] "
        return prefix + text

    def expand(
        self,
        text: str,
        instructions: Optional[str] = None,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Expand by adding more words."""
        expansion = " This text has been expanded with additional context and details."
        if instructions:
            expansion += f" Following instructions: {instructions}."
        return text + expansion

    def shorten(
        self,
        text: str,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Shorten by taking first half of words."""
        words = text.split()
        if len(words) <= 3:
            return text
        shortened_words = words[: len(words) // 2]
        return " ".join(shortened_words) + "..."

    def outline(
        self,
        text: Optional[str] = None,
        goal: Optional[str] = None,
    ) -> list[OutlineItem]:
        """Generate a fake outline."""
        return [
            OutlineItem(
                level=1,
                text="Introduction",
                children=[
                    OutlineItem(level=2, text="Hook", children=[]),
                    OutlineItem(level=2, text="Thesis", children=[]),
                ],
            ),
            OutlineItem(
                level=1,
                text="Main Body",
                children=[
                    OutlineItem(level=2, text="Point 1", children=[]),
                    OutlineItem(level=2, text="Point 2", children=[]),
                ],
            ),
            OutlineItem(level=1, text="Conclusion", children=[]),
        ]

    def plan(
        self,
        goal: str,
        context: Optional[str] = None,
    ) -> list[PlanItem]:
        """Generate a fake plan."""
        return [
            PlanItem(
                step=1,
                description="Research and gather information",
                details="Collect relevant data and sources",
            ),
            PlanItem(
                step=2,
                description="Create initial draft",
                details="Write first version based on research",
            ),
            PlanItem(
                step=3,
                description="Review and refine",
                details="Edit and improve the content",
            ),
            PlanItem(
                step=4,
                description="Finalize",
                details="Complete final review and polish",
            ),
        ]

    def score(self, text: str) -> dict[str, float]:
        """Generate fake scores based on text length."""
        word_count = len(text.split())

        # Simple deterministic scoring based on word count
        clarity = min(100.0, max(20.0, word_count * 2))
        tone = min(100.0, max(30.0, word_count * 1.5))
        persuasion = min(100.0, max(25.0, word_count * 1.8))
        overall = (clarity + tone + persuasion) / 3

        return {
            "clarity": round(clarity, 1),
            "tone": round(tone, 1),
            "persuasion": round(persuasion, 1),
            "overall": round(overall, 1),
        }

    def edit_pass(
        self,
        text: str,
        mode: Literal["grammar", "persuasion", "defence", "pitch"],
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Perform a fake edit pass."""
        prefix_map = {
            "grammar": "[GRAMMAR-CHECKED]",
            "persuasion": "[PERSUASIVE]",
            "defence": "[DEFENSIVE]",
            "pitch": "[PITCH-OPTIMIZED]",
        }
        return f"{prefix_map[mode]} {text}"


class OpenAIAIClient(AIClient):
    """
    OpenAI-based AI client.

    Requires OPENAI_API_KEY to be set in environment.
    """

    def __init__(self, api_key: str):
        """Initialize with OpenAI API key."""
        if not api_key:
            raise ValueError("OpenAI API key is required")

        try:
            import openai

            self.client = openai.OpenAI(api_key=api_key)
        except ImportError:
            raise ImportError("openai package is required for OpenAIAIClient")

    def rewrite(
        self,
        text: str,
        instructions: Optional[str] = None,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Rewrite using OpenAI."""
        raise NotImplementedError("OpenAI integration not yet implemented for MVP")

    def expand(
        self,
        text: str,
        instructions: Optional[str] = None,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Expand using OpenAI."""
        raise NotImplementedError("OpenAI integration not yet implemented for MVP")

    def shorten(
        self,
        text: str,
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Shorten using OpenAI."""
        raise NotImplementedError("OpenAI integration not yet implemented for MVP")

    def outline(
        self,
        text: Optional[str] = None,
        goal: Optional[str] = None,
    ) -> list[OutlineItem]:
        """Generate outline using OpenAI."""
        raise NotImplementedError("OpenAI integration not yet implemented for MVP")

    def plan(
        self,
        goal: str,
        context: Optional[str] = None,
    ) -> list[PlanItem]:
        """Generate plan using OpenAI."""
        raise NotImplementedError("OpenAI integration not yet implemented for MVP")

    def score(self, text: str) -> dict[str, float]:
        """Score using OpenAI."""
        raise NotImplementedError("OpenAI integration not yet implemented for MVP")

    def edit_pass(
        self,
        text: str,
        mode: Literal["grammar", "persuasion", "defence", "pitch"],
        style_profile: Optional[dict[str, Any]] = None,
    ) -> str:
        """Perform edit pass using OpenAI."""
        raise NotImplementedError("OpenAI integration not yet implemented for MVP")


def get_ai_client() -> AIClient:
    """
    Factory function to get the appropriate AI client.

    Returns FakeAIClient if OPENAI_API_KEY is not set,
    otherwise returns OpenAIAIClient.
    """
    if settings.OPENAI_API_KEY:
        logger.info("Using OpenAI AI client")
        return OpenAIAIClient(settings.OPENAI_API_KEY)
    else:
        logger.info("Using Fake AI client (OPENAI_API_KEY not set)")
        return FakeAIClient()
