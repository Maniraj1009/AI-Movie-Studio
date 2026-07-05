"""
Image Preview Widget
"""

from pathlib import Path

from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QLabel,
    QVBoxLayout,
    QWidget,
    QSizePolicy,
    QFrame,
)

from core.image_service import ImageService


class ImagePreview(QWidget):
    """Displays the selected image and its metadata."""

    def __init__(self):
        super().__init__()

        self.current_image = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        self.image = QLabel("No image selected")
        self.image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding,
        )

        self.image.setMinimumSize(400, 300)

        self.info = QFrame()

        info_layout = QVBoxLayout(self.info)

        self.info_label = QLabel("No image selected")
        self.info_label.setAlignment(
            Qt.AlignmentFlag.AlignTop |
            Qt.AlignmentFlag.AlignLeft
        )

        info_layout.addWidget(self.info_label)

        layout.addWidget(self.image, 1)
        layout.addWidget(self.info)

    def show_image(self, image_path: Path):
        """Display the selected image."""

        self.current_image = image_path

        pixmap = QPixmap(str(image_path))

        if pixmap.isNull():
            self.image.setText("Unable to load image.")
            return

        target_size = self.image.size().boundedTo(
            QSize(650, 500)
        )

        pixmap = pixmap.scaled(
            target_size,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )

        self.image.setPixmap(pixmap)

        data = ImageService.get_metadata(image_path)

        self.info_label.setText(
            f"""Filename : {data['filename']}

Resolution : {data['width']} × {data['height']}

Format : {data['format']}

Size : {data['size']}"""
        )

    def clear(self):
        """Clear the preview."""

        self.current_image = None
        self.image.clear()
        self.image.setText("No image selected")
        self.info_label.setText("No image selected")

    def resizeEvent(self, event):
        """Update preview when resized."""

        super().resizeEvent(event)

        if self.current_image is not None:
            self.show_image(self.current_image)
