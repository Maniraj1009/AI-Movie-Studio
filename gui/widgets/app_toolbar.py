"""
Application Toolbar
"""

from PySide6.QtGui import QAction
from PySide6.QtWidgets import QToolBar


class AppToolBar(QToolBar):
    """Main application toolbar."""

    def __init__(self, parent=None):
        super().__init__("Main Toolbar", parent)

        self.setMovable(False)

        self.build_toolbar()

    def build_toolbar(self):
        """Build toolbar actions."""

        self.new_project_action = QAction("New", self)
        self.open_action = QAction("Open", self)
        self.import_action = QAction("Import", self)
        self.save_action = QAction("Save", self)
        self.render_action = QAction("Render", self)

        self.addAction(self.new_project_action)
        self.addSeparator()

        self.addAction(self.open_action)
        self.addSeparator()

        self.addAction(self.import_action)
        self.addSeparator()

        self.addAction(self.save_action)
        self.addSeparator()

        self.addAction(self.render_action)
