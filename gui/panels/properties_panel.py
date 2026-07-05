"""
Properties Panel

Displays information about the selected object.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QFrame,
    QFormLayout,
)


class PropertiesPanel(QWidget):
    """Displays editable properties."""

    def __init__(self):
        super().__init__()

        self.build_ui()

    def build_ui(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(8, 8, 8, 8)
        root.setSpacing(10)

        title = QLabel("Properties")

        title.setStyleSheet("""
            QLabel{
                font-size:16px;
                font-weight:bold;
            }
        """)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)

        form = QFormLayout()

        self.name = QLabel("-")
        self.type = QLabel("-")
        self.size = QLabel("-")
        self.status = QLabel("Nothing selected")

        form.addRow("Name:", self.name)
        form.addRow("Type:", self.type)
        form.addRow("Size:", self.size)

        root.addWidget(title)
        root.addWidget(separator)
        root.addLayout(form)
        root.addStretch()
        root.addWidget(self.status)

    def clear(self):
        """Clear the property values."""

        self.name.setText("-")
        self.type.setText("-")
        self.size.setText("-")
        self.status.setText("Nothing selected")

    def update_properties(
        self,
        name: str,
        item_type: str,
        size: str,
    ):
        """Update displayed properties."""

        self.name.setText(name)
        self.type.setText(item_type)
        self.size.setText(size)
        self.status.setText("Ready")