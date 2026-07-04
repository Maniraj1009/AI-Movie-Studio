"""
Thumbnail Item Widget
"""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class ThumbnailItem(QWidget):
    """Displays one image thumbnail."""

    def __init__(self, image_path: Path):
        super().__init__()

        self.image_path = image_path

        layout = QVBoxLayout(self)

        self.image = QLabel()
        self.image.setAlignment(Qt.AlignCenter)

        pixmap = QPixmap(str(image_path))

        if not pixmap.isNull():
            pixmap = pixmap.scaled(
                160,
                90,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )

        self.image.setPixmap(pixmap)

        self.name = QLabel(image_path.name)
        self.name.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.image)
        layout.addWidget(self.name)