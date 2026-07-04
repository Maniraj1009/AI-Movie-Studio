"""
Timeline Panel
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
)


class TimelinePanel(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("Timeline")

        title.setStyleSheet("""
            QLabel{
                font-size:15px;
                font-weight:bold;
            }
        """)

        layout.addWidget(title)
        layout.addWidget(
            QLabel("Timeline coming in Sprint 2.")
        )