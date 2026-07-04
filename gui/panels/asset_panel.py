"""
Asset Panel
"""

from pathlib import Path

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
)

from gui.widgets.thumbnail_grid import ThumbnailGrid


class AssetPanel(QWidget):
    """Displays project assets."""

    image_selected = Signal(Path)

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)

        title = QLabel("Assets")
        title.setStyleSheet("""
            QLabel {
                font-size:15px;
                font-weight:bold;
            }
        """)

        self.grid = ThumbnailGrid()

        layout.addWidget(title)
        layout.addWidget(self.grid)

        self.grid.image_selected.connect(
            self.image_selected.emit
        )

    def load_images(self, images):
        self.grid.load_images(images)