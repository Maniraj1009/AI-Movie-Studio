"""
Preview Panel
"""

from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
)

from gui.widgets.image_preview import ImagePreview


class PreviewPanel(QWidget):
    """Displays the selected image."""

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)

        title = QLabel("Preview")
        title.setStyleSheet("""
            QLabel{
                font-size:15px;
                font-weight:bold;
            }
        """)

        self.preview = ImagePreview()

        layout.addWidget(title)
        layout.addWidget(self.preview)

    def show_image(self, image_path: Path):
        self.preview.show_image(image_path)