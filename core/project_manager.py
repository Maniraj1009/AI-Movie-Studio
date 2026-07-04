"""
Project Manager
Handles creation and management of projects.
"""

from pathlib import Path
from datetime import datetime


class ProjectManager:
    """Business logic for project management."""

    def __init__(self, database):
        self.database = database
        self.projects_root = Path("projects")
        self.projects_root.mkdir(exist_ok=True)

    def create_project(self, name: str) -> bool:
        """
        Create a new project.

        Returns:
            True if successful.
            False if the project already exists.
        """

        name = name.strip()

        if not name:
            return False

        project_path = self.projects_root / name

        if project_path.exists():
            return False

        # Create folder structure
        folders = [
            "images",
            "audio",
            "output",
            "subtitles",
            "thumbnail"
        ]

        project_path.mkdir()

        for folder in folders:
            (project_path / folder).mkdir()

        # Save project to database
        self.database.create_project(
            name=name,
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat()
        )

        return True
    