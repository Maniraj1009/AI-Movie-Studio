from PySide6.QtWidgets import (
    QMainWindow,
    QLabel,
    QWidget,
    QVBoxLayout,
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Movie Studio")
        self.resize(1400, 850)

        self.setup_ui()

    def setup_ui(self):
        central = QWidget()

        layout = QVBoxLayout()

        title = QLabel("Welcome to AI Movie Studio")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        layout.addStretch()

        layout.addWidget(title)

        layout.addStretch()

        central.setLayout(layout)

        self.setCentralWidget(central)

        self.statusBar().showMessage("Ready")