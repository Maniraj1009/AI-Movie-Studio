import sys
from PySide6.QtWidgets import QApplication


class MovieStudioApplication:
    """Main Qt application."""

    def __init__(self):
        self.app = QApplication(sys.argv)

    def run(self, window):
        window.show()
        sys.exit(self.app.exec())