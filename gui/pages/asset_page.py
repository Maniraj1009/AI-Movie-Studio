"""
Asset Page
"""

from pathlib import Path

from PySide6.QtCore import Qt

from PySide6.QtGui import QAction

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QSplitter,
    QToolBar,
)

from gui.widgets.thumbnail_grid import ThumbnailGrid
from gui.widgets.image_preview import ImagePreview


class AssetPage(QWidget):
    """Displays project assets."""

    def __init__(self, context):
        super().__init__()

        self.context = context

        self.build_ui()

    def build_ui(self):

        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # ----------------------------
        # Toolbar
        # ----------------------------
        toolbar = QToolBar()

        toolbar.addAction(QAction("Import", self))
        toolbar.addAction(QAction("Refresh", self))
        toolbar.addSeparator()
        toolbar.addAction(QAction("Delete", self))

        root_layout.addWidget(toolbar)

        # ----------------------------
        # Splitter
        # ----------------------------
        splitter = QSplitter(Qt.Horizontal)

        self.grid = ThumbnailGrid()
        self.preview = ImagePreview()

        splitter.addWidget(self.grid)
        splitter.addWidget(self.preview)

        # 60% Assets | 40% Preview
        splitter.setSizes([900, 600])

        root_layout.addWidget(splitter)

        # ----------------------------
        # Signals
        # ----------------------------
        self.grid.image_selected.connect(
            self.image_selected
        )

    def load_project(self, project_name: str):
        """Load project assets."""

        project_path = Path("projects") / project_name

        images = self.context.asset_manager.get_images(
            project_path
        )

        self.grid.load_images(images)

        if images:
            self.image_selected(images[0])

    def image_selected(self, image_path: Path):
        """Handle image selection."""

        self.context.workspace.select_image(image_path)

        self.preview.show_image(image_path)