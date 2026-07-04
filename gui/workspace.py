from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel


class Workspace(QLabel):

    def __init__(self):
        super().__init__("Welcome to AI Movie Studio")

        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setStyleSheet("""
            font-size:28px;
            color:white;
        """)