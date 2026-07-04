"""
Project Manager

Handles all project-related business logic.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import json
import re


INVALID_NAME_PATTERN = r'[<>:"/\\|?*]'


class ProjectManager:
    """Creates and manages AI Movie Studio projects."""

    def __init__(self, database):
        self.database = database
        self.projects_root = Path("projects")
        self.projects_root.mkdir(exist_ok=True)

    # ---------------------------------------------------------
    # Public API
    # ---------------------------------------------------------

    def create_project(self, name: str) -> tuple[bool, str]:
        """
        Create a new project.

        Returns:
            (success, message)
        """

        valid, message = self.validate_project_name(name)

        if not valid:
            return False, message

        project_path = self.projects_root / name

        if project_path.exists():
            return False, "A project with this name already exists."

        created = datetime.now().isoformat()

        self._create_folder_structure(project_path)

        self._create_project_file(
            project_path,
            name,
            created
        )

        self.database.create_project(
            name=name,
            created_at=created,
            updated_at=created
        )

        return True, "Project created successfully."

    # ---------------------------------------------------------
    # Validation
    # ---------------------------------------------------------

    def validate_project_name(
        self,
        name: str
    ) -> tuple[bool, str]:

        name = name.strip()

        if not name:
            return False, "Project name cannot be empty."

        if len(name) > 100:
            return False, "Project name is too long."

        if re.search(INVALID_NAME_PATTERN, name):
            return False, "Project name contains invalid characters."

        return True, ""

    # ---------------------------------------------------------
    # Internal Helpers
    # ---------------------------------------------------------

    def _create_folder_structure(
        self,
        project_path: Path
    ) -> None:

        folders = [
            "images",
            "audio",
            "renders",
            "subtitles",
            "thumbnail"
        ]

        project_path.mkdir()

        for folder in folders:
            (project_path / folder).mkdir()

    def _create_project_file(
        self,
        project_path: Path,
        name: str,
        created: str
    ) -> None:

        project = {
            "name": name,
            "version": "0.1.0",
            "created": created,
            "modified": created,
            "fps": 30,
            "resolution": "1920x1080"
        }

        with open(
            project_path / "project.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                project,
                file,
                indent=4
            )