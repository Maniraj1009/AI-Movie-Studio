"""
Main Window
"""

from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QLabel,
    QMainWindow,
    QWidget,
    QHBoxLayout,
)

from gui.dialogs.new_project_dialog import NewProjectDialog
from gui.widgets.project_sidebar import ProjectSidebar


class MainWindow(QMainWindow):
    """Application main window."""

    def __init__(self, context):
        super().__init__()

        self.context = context

        self.setWindowTitle("AI Movie Studio")
        self.resize(1400, 900)

        self.build_ui()

        self.load_projects()

    def build_ui(self):

        self.create_menu()

        container = QWidget()

        layout = QHBoxLayout(container)

        self.sidebar = ProjectSidebar()

        self.workspace = QLabel(
            "Welcome to AI Movie Studio"
        )

        layout.addWidget(self.sidebar, 1)
        layout.addWidget(self.workspace, 4)

        self.setCentralWidget(container)

        self.statusBar().showMessage("Ready")

    def create_menu(self):

        file_menu = self.menuBar().addMenu("&File")

        action = QAction("New Project", self)

        action.triggered.connect(
            self.open_new_project_dialog
        )

        file_menu.addAction(action)

    def load_projects(self):
        """Load projects from database."""

      projects = self.context.project_manager.get_projects()

        self.sidebar.load_projects(projects)

    def open_new_project_dialog(self):

        dialog = NewProjectDialog(
            self.context,
            self
        )

        if dialog.exec():
            self.load_projects()