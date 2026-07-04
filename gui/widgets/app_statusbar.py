"""
Application Status Bar
"""

from PySide6.QtWidgets import (
    QLabel,
    QStatusBar,
)


class AppStatusBar(QStatusBar):
    """Application status bar."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.project_label = QLabel("Project : None")
        self.images_label = QLabel("Images : 0")
        self.selection_label = QLabel("Selected : None")

        self.addPermanentWidget(self.project_label)
        self.addPermanentWidget(self.images_label)
        self.addPermanentWidget(self.selection_label)

        self.showMessage("Ready")

    def set_project(self, name: str):
        self.project_label.setText(
            f"Project : {name}"
        )

    def set_image_count(self, count: int):
        self.images_label.setText(
            f"Images : {count}"
        )

    def set_selection(self, name: str):
        self.selection_label.setText(
            f"Selected : {name}"
        )