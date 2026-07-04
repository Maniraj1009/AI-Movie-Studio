"""
Asset Page
"""

from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
)

from gui.widgets.thumbnail_grid import ThumbnailGrid
from gui.widgets.image_preview import ImagePreview


class AssetPage(QWidget):
    """Displays project assets."""

    def __init__(self, context):
        super().__init__()

        self.context = context

        layout = QHBoxLayout(self)

        self.grid = ThumbnailGrid()
        self.preview = ImagePreview()

        layout.addWidget(self.grid, 2)
        layout.addWidget(self.preview, 3)

    def load_project(self, project_name: str):

        project_path = Path("projects") / project_name

        images = self.context.asset_manager.get_images(
            project_path
        )

        self.grid.load_images(images)

        if images:
            self.preview.show_image(images[0])