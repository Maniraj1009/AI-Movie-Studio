"""
Thumbnail Item Widget
"""

from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QFrame,
    QSizePolicy,
)


class ThumbnailItem(QFrame):
    """Professional thumbnail card."""

    clicked = Signal(Path)

    CARD_WIDTH = 170
    CARD_HEIGHT = 150

    def __init__(self, image_path: Path):
        super().__init__()

        self.image_path = image_path
        self.selected = False

        self.setObjectName("ThumbnailCard")
        self.setFixedSize(self.CARD_WIDTH, self.CARD_HEIGHT)

        self.setStyleSheet(self.default_style())

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        self.image = QLabel()
        self.image.setAlignment(Qt.AlignCenter)
        self.image.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        pixmap = QPixmap(str(image_path))

        if not pixmap.isNull():
            pixmap = pixmap.scaled(
                150,
                90,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )

        self.image.setPixmap(pixmap)

        self.name = QLabel(image_path.stem)

        self.name.setAlignment(Qt.AlignCenter)
        self.name.setWordWrap(False)
        self.name.setMaximumHeight(20)

        layout.addWidget(self.image)
        layout.addWidget(self.name)

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:
            self.clicked.emit(self.image_path)

        super().mousePressEvent(event)

    def set_selected(self, value: bool):

        self.selected = value

        if value:
            self.setStyleSheet(self.selected_style())
        else:
            self.setStyleSheet(self.default_style())

    @staticmethod
    def default_style():

        return """
        QFrame#ThumbnailCard{
            background:#2b2b2b;
            border:1px solid #3c3c3c;
            border-radius:10px;
        }

        QLabel{
            color:white;
        }

        QFrame#ThumbnailCard:hover{
            border:1px solid #5b9cff;
        }
        """

    @staticmethod
    def selected_style():

        return """
        QFrame#ThumbnailCard{
            background:#303030;
            border:3px solid #3b82f6;
            border-radius:10px;
        }

        QLabel{
            color:white;
        }
        """