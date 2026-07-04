"""
Asset Page
"""

from pathlib import Path

from PySide6.QtWidgets import QWidget, QVBoxLayout

from gui.widgets.thumbnail_grid import ThumbnailGrid


class AssetPage(QWidget):
    """Displays project assets."""

    def __init__(self, context):
        super().__init__()

        self.context = context

        layout = QVBoxLayout(self)

        self.grid = ThumbnailGrid()

        layout.addWidget(self.grid)

    def load_project(self, project_name: str):

        project_path = Path("projects") / project_name

        images = self.context.asset_manager.get_images(
            project_path
        )

        self.grid.load_images(images)