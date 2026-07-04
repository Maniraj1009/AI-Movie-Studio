"""
Thumbnail Grid
"""

from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QGridLayout,
)

from gui.widgets.thumbnail_item import ThumbnailItem


class ThumbnailGrid(QWidget):
    """Grid displaying image thumbnails."""

    def __init__(self):
        super().__init__()

        self.layout = QGridLayout(self)
        self.layout.setSpacing(15)

    def load_images(self, images: list[Path]):

        while self.layout.count():

            child = self.layout.takeAt(0)

            if child.widget():
                child.widget().deleteLater()

        row = 0
        column = 0

        for image in images:

            widget = ThumbnailItem(image)

            self.layout.addWidget(
                widget,
                row,
                column,
            )

            column += 1

            if column == 4:
                column = 0
                row += 1