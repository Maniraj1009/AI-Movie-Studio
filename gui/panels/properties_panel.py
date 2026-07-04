"""
Properties Panel
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
)


class PropertiesPanel(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("Properties")

        title.setStyleSheet("""
            QLabel{
                font-size:15px;
                font-weight:bold;
            }
        """)

        layout.addWidget(title)
        layout.addWidget(
            QLabel("No item selected.")
        )