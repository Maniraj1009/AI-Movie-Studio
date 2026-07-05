"""
Thumbnail Grid

Scrollable thumbnail browser with dynamic grid.
"""

from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget,
    QGridLayout,
    QScrollArea,
    QVBoxLayout,
)

from gui.widgets.thumbnail_item import ThumbnailItem


class ThumbnailGrid(QWidget):
    """Scrollable thumbnail grid."""

    image_selected = Signal(Path)

    THUMBNAIL_WIDTH = 190

    def __init__(self):
        super().__init__()

        self.images = []
        self.selected_item = None

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QScrollArea.Shape.NoFrame)

        self.container = QWidget()

        self.grid = QGridLayout(self.container)
        self.grid.setSpacing(10)
        self.grid.setContentsMargins(15, 15, 15, 15)

        self.scroll.setWidget(self.container)

        main_layout.addWidget(self.scroll)

    def load_images(self, images: list[Path]):
        """Load images into the grid."""

        self.images = images
        self.selected_item = None
        self.rebuild_grid()

    def resizeEvent(self, event):
        """Rebuild the grid when the widget is resized."""

        super().resizeEvent(event)
        self.rebuild_grid()

    def thumbnail_clicked(self, image_path: Path, widget: ThumbnailItem):
        """Handle thumbnail selection."""

        if self.selected_item is not None:
            self.selected_item.set_selected(False)

        self.selected_item = widget
        widget.set_selected(True)

        self.image_selected.emit(image_path)

    def rebuild_grid(self):
        """Build the responsive thumbnail grid."""

        while self.grid.count():
            item = self.grid.takeAt(0)

            if item.widget():
                item.widget().deleteLater()

        if not self.images:
            return

        available_width = max(1, self.scroll.viewport().width())

        columns = max(
            1,
            available_width // self.THUMBNAIL_WIDTH,
        )

        row = 0
        column = 0

        for image in self.images:

            widget = ThumbnailItem(image)

            widget.clicked.connect(
                lambda path=image, w=widget: self.thumbnail_clicked(path, w)
            )

            self.grid.addWidget(widget, row, column)

            column += 1

            if column >= columns:
                column = 0
                row += 1

        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
