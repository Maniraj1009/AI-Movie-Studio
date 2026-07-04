"""
Image Preview Widget
"""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class ImagePreview(QWidget):
    """Displays the selected image."""

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.image = QLabel("No image selected")
        self.image.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.image)

    def show_image(self, image_path: Path):

        pixmap = QPixmap(str(image_path))

        if pixmap.isNull():
            self.image.setText("Unable to load image.")
            return

        pixmap = pixmap.scaled(
            700,
            500,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )

        self.image.setPixmap(pixmap)