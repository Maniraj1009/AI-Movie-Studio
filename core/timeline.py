"""
Timeline Domain Model

Maintains an ordered collection of movie scenes.
"""

from __future__ import annotations

from pathlib import Path
from uuid import UUID

from core.scene import Scene


class Timeline:
    """Pure Python timeline for ordered scenes."""

    def __init__(self) -> None:
        self.scenes: list[Scene] = []

    def add_scene(
        self,
        image_path: Path,
        duration: float = 5.0,
        transition: str = "None",
    ) -> Scene:
        """Add a scene to the end of the timeline."""

        scene = Scene(
            image_path=Path(image_path),
            duration=duration,
            transition=transition,
            order=len(self.scenes),
        )

        self.scenes.append(scene)

        return scene

    def remove_scene(self, scene_id: UUID) -> bool:
        """Remove a scene by id."""

        for index, scene in enumerate(self.scenes):
            if scene.id == scene_id:
                self.scenes.pop(index)
                self._reorder_scenes()
                return True

        return False

    def move_scene(self, scene_id: UUID, new_order: int) -> bool:
        """Move a scene to a new order index."""

        if new_order < 0 or new_order >= len(self.scenes):
            return False

        for index, scene in enumerate(self.scenes):
            if scene.id == scene_id:
                moved_scene = self.scenes.pop(index)
                self.scenes.insert(new_order, moved_scene)
                self._reorder_scenes()
                return True

        return False

    def clear(self) -> None:
        """Remove all scenes from the timeline."""

        self.scenes.clear()

    def total_duration(self) -> float:
        """Return the total timeline duration in seconds."""

        return sum(scene.duration for scene in self.scenes)

    def scene_count(self) -> int:
        """Return the number of scenes on the timeline."""

        return len(self.scenes)

    def _reorder_scenes(self) -> None:
        """Update scene order values to match list positions."""

        for index, scene in enumerate(self.scenes):
            scene.order = index
