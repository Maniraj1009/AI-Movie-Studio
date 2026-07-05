"""
Scene Model

Represents a single visual scene on the movie timeline.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from uuid import UUID, uuid4


@dataclass(slots=True)
class Scene:
    """Timeline scene domain model."""

    image_path: Path
    order: int
    id: UUID = field(default_factory=uuid4)
    duration: float = 5.0
    transition: str = "None"

    def __post_init__(self) -> None:
        """Normalize scene values after creation."""

        self.image_path = Path(self.image_path)
