"""
Asset Panel

Hosts the asset browser and asset tools.
"""

from pathlib import Path

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QFrame,
    QHBoxLayout,
    QPushButton,
)

from gui.widgets.thumbnail_grid import ThumbnailGrid


class AssetPanel(QWidget):
    """Panel responsible for displaying project assets."""

    image_selected = Signal(Path)
    import_requested = Signal()
    refresh_requested = Signal()
    delete_requested = Signal()

    def __init__(self):
        super().__init__()

        self.selected_image: Path | None = None

        self.build_ui()
        self.set_project_active(False)

    def build_ui(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(8, 8, 8, 8)
        root.setSpacing(10)

        # --------------------------------------------------
        # Title
        # --------------------------------------------------

        title = QLabel("Assets")

        title.setStyleSheet("""
            QLabel{
                font-size:16px;
                font-weight:bold;
            }
        """)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)

        # --------------------------------------------------
        # Toolbar
        # --------------------------------------------------

        toolbar = QHBoxLayout()

        self.import_button = QPushButton("Import")
        self.refresh_button = QPushButton("Refresh")
        self.delete_button = QPushButton("Delete")

        toolbar.addWidget(self.import_button)
        toolbar.addWidget(self.refresh_button)
        toolbar.addWidget(self.delete_button)
        toolbar.addStretch()

        # --------------------------------------------------
        # Asset Browser
        # --------------------------------------------------

        self.grid = ThumbnailGrid()

        # --------------------------------------------------
        # Status
        # --------------------------------------------------

        self.status = QLabel("Images : 0")

        self.status.setStyleSheet("""
            QLabel{
                color:gray;
            }
        """)

        # --------------------------------------------------
        # Layout
        # --------------------------------------------------

        root.addWidget(title)
        root.addWidget(separator)
        root.addLayout(toolbar)
        root.addWidget(self.grid)
        root.addWidget(self.status)

        # --------------------------------------------------
        # Signals
        # --------------------------------------------------

        self.grid.image_selected.connect(
            self._image_selected
        )

        self.import_button.clicked.connect(
            self.import_requested.emit
        )

        self.refresh_button.clicked.connect(
            self.refresh_requested.emit
        )

        self.delete_button.clicked.connect(
            self.delete_requested.emit
        )

    def load_images(self, images: list[Path]):
        """Load project images."""

        self.selected_image = None
        self.grid.load_images(images)
        self.delete_button.setEnabled(False)

        self.status.setText(
            f"Images : {len(images)}"
        )

    def get_selected_image(self) -> Path | None:
        """Return the selected image path."""

        return self.selected_image

    def set_project_active(self, active: bool):
        """Enable asset tools when a project is active."""

        self.import_button.setEnabled(active)
        self.refresh_button.setEnabled(active)
        self.delete_button.setEnabled(
            active and self.selected_image is not None
        )

    def _image_selected(self, image_path: Path):
        """Track and emit the selected image."""

        self.selected_image = image_path
        self.delete_button.setEnabled(True)
        self.image_selected.emit(image_path)
