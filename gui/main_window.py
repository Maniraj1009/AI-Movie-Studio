"""
AI Movie Studio
Main Window
"""

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QDockWidget,
    QWidget,
)

from gui.widgets.app_toolbar import AppToolBar
from gui.widgets.app_statusbar import AppStatusBar

from gui.panels.project_panel import ProjectPanel
from gui.panels.asset_panel import AssetPanel
from gui.panels.preview_panel import PreviewPanel
from gui.panels.properties_panel import PropertiesPanel
from gui.panels.timeline_panel import TimelinePanel


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self, context):
        super().__init__()

        self.context = context

        self.setWindowTitle("AI Movie Studio v0.3")
        self.resize(1600, 900)

        self.build_ui()

    # -----------------------------------------------------

    def build_ui(self):

        self.create_menu()

        self.create_toolbar()

        self.create_panels()

        self.create_statusbar()

    # -----------------------------------------------------

    def create_menu(self):

        menu = self.menuBar()

        file_menu = menu.addMenu("&File")
        edit_menu = menu.addMenu("&Edit")
        project_menu = menu.addMenu("&Project")
        asset_menu = menu.addMenu("&Assets")
        timeline_menu = menu.addMenu("&Timeline")
        ai_menu = menu.addMenu("&AI")
        render_menu = menu.addMenu("&Render")
        help_menu = menu.addMenu("&Help")

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(QApplication.quit)

        file_menu.addAction(exit_action)

    # -----------------------------------------------------

    def create_toolbar(self):

        self.toolbar = AppToolBar(self)

        self.addToolBar(self.toolbar)

    # -----------------------------------------------------

    def create_statusbar(self):

        self.status = AppStatusBar(self)

        self.setStatusBar(self.status)

    # -----------------------------------------------------

    def create_panels(self):

        self.project_panel = ProjectPanel()
        self.asset_panel = AssetPanel()
        self.preview_panel = PreviewPanel()
        self.properties_panel = PropertiesPanel()
        self.timeline_panel = TimelinePanel()

        self.addDockWidget(
            Qt.LeftDockWidgetArea,
            self.wrap_panel(
                self.project_panel,
                "Projects",
            ),
        )

        self.addDockWidget(
            Qt.LeftDockWidgetArea,
            self.wrap_panel(
                self.asset_panel,
                "Assets",
            ),
        )

        self.addDockWidget(
            Qt.RightDockWidgetArea,
            self.wrap_panel(
                self.preview_panel,
                "Preview",
            ),
        )

        self.addDockWidget(
            Qt.RightDockWidgetArea,
            self.wrap_panel(
                self.properties_panel,
                "Properties",
            ),
        )

        self.addDockWidget(
            Qt.BottomDockWidgetArea,
            self.wrap_panel(
                self.timeline_panel,
                "Timeline",
            ),
        )

        self.setCentralWidget(QWidget())

    # -----------------------------------------------------

    def wrap_panel(self, widget, title):

        dock = QDockWidget(title)

        dock.setWidget(widget)

        dock.setFeatures(

            QDockWidget.DockWidgetMovable
            |
            QDockWidget.DockWidgetFloatable

        )

        return dock