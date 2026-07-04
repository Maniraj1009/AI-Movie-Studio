from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class DashboardPage(QWidget):
    """Main dashboard page."""

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("AI Movie Studio")

        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet("""
            font-size:32px;
            font-weight:bold;
        """)

        subtitle = QLabel(
            "Welcome!\n\nCreate a new project or open an existing one."
        )

        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle.setStyleSheet("""
            font-size:18px;
            color:gray;
        """)

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addStretch()

        self.setLayout(layout)