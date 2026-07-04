"""
Project Sidebar
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QListWidget


class ProjectSidebar(QListWidget):
    """Displays all projects."""

    project_selected = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.itemDoubleClicked.connect(
            self._project_double_clicked
        )

    def load_projects(self, projects):
        """Load projects into the sidebar."""

        self.clear()

        for project in projects:
            self.addItem(project.name)

    def _project_double_clicked(self, item):
        """Emit selected project name."""

        self.project_selected.emit(item.text())