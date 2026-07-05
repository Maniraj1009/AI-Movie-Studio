"""
Timeline Panel

Placeholder for the movie timeline.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QFrame,
)


class TimelinePanel(QWidget):
    """Timeline workspace."""

    def __init__(self):
        super().__init__()

        self.build_ui()

    def build_ui(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(8, 8, 8, 8)
        root.setSpacing(10)

        title = QLabel("Timeline")

        title.setStyleSheet("""
            QLabel{
                font-size:16px;
                font-weight:bold;
            }
        """)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)

        placeholder = QLabel(
            "Timeline will be implemented in Sprint 2."
        )

        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)

        placeholder.setMinimumHeight(140)

        root.addWidget(title)
        root.addWidget(separator)
        root.addWidget(placeholder)