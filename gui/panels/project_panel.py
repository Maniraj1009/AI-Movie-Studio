"""
Project Panel

Displays and manages all projects.
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QFrame,
)

from gui.widgets.project_sidebar import ProjectSidebar


class ProjectPanel(QWidget):
    """Panel that hosts the project sidebar."""

    project_selected = Signal(str)

    def __init__(self):
        super().__init__()

        self.build_ui()

    def build_ui(self):

        layout = QVBoxLayout(self)

        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)

        title = QLabel("Projects")

        title.setStyleSheet("""
            QLabel{
                font-size:16px;
                font-weight:bold;
                padding:4px;
            }
        """)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)

        self.sidebar = ProjectSidebar()

        layout.addWidget(title)
        layout.addWidget(separator)
        layout.addWidget(self.sidebar)

        self.sidebar.project_selected.connect(
            self.project_selected.emit
        )

    def load_projects(self, projects):
        """Load all projects."""

        self.sidebar.load_projects(projects)