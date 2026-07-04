"""
Main Window

Primary application window.
"""

from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QMainWindow,
    QLabel,
)

from gui.dialogs.new_project_dialog import NewProjectDialog


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self, context):
        super().__init__()

        self.context = context

        self.setWindowTitle("AI Movie Studio")
        self.resize(1400, 900)

        self.build_ui()

    def build_ui(self):
        """Build the main window."""

        self._create_menu()

        self.setCentralWidget(
            QLabel(
                "Welcome to AI Movie Studio"
            )
        )

        self.statusBar().showMessage("Ready")

    def _create_menu(self):
        """Create menu bar."""

        menu = self.menuBar()

        file_menu = menu.addMenu("&File")

        new_project = QAction("New Project", self)

        new_project.triggered.connect(
            self.open_new_project_dialog
        )

        file_menu.addAction(new_project)

    def open_new_project_dialog(self):
        """Open the New Project dialog."""

        dialog = NewProjectDialog(
            self.context,
            self
        )

        dialog.exec()