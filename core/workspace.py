"""
Workspace Manager

Stores the current application state.
"""

from pathlib import Path


class WorkspaceManager:
    """Stores the current workspace state."""

    def __init__(self):

        self.current_project = None
        self.current_project_path = None

        self.current_image = None

    def open_project(
        self,
        project_name: str,
    ):

        self.current_project = project_name
        self.current_project_path = (
            Path("projects") / project_name
        )

    def select_image(
        self,
        image_path: Path,
    ):

        self.current_image = image_path

    def clear_selection(self):

        self.current_image = None