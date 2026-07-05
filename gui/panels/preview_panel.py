"""
Preview Panel

Displays the selected asset.
"""

from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QFrame,
)

from gui.widgets.image_preview import ImagePreview


class PreviewPanel(QWidget):
    """Panel responsible for previewing assets."""

    def __init__(self):
        super().__init__()

        self.build_ui()

    def build_ui(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(8, 8, 8, 8)
        root.setSpacing(10)

        title = QLabel("Preview")

        title.setStyleSheet("""
            QLabel{
                font-size:16px;
                font-weight:bold;
            }
        """)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)

        self.preview = ImagePreview()

        root.addWidget(title)
        root.addWidget(separator)
        root.addWidget(self.preview)

    def show_image(self, image_path: Path):
        """Display the selected image."""

        self.preview.show_image(image_path)

    def clear(self):
        """Clear the preview."""

        self.preview.clear()
