"""
AI Movie Studio
Main Window
"""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QDockWidget,
    QWidget,
    QMessageBox,
    QFileDialog,
)

from gui.controllers.workspace_controller import WorkspaceController
from gui.dialogs.new_project_dialog import NewProjectDialog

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

    # ---------------------------------------------------------
    # Build UI
    # ---------------------------------------------------------

    def build_ui(self):
        """Create the application interface."""

        self.create_menu()
        self.create_toolbar()
        self.create_statusbar()      # Must exist before controller
        self.create_panels()

    # ---------------------------------------------------------
    # Menu
    # ---------------------------------------------------------

    def create_menu(self):

        menu = self.menuBar()

        file_menu = menu.addMenu("&File")
        menu.addMenu("&Edit")
        menu.addMenu("&Project")
        menu.addMenu("&Assets")
        menu.addMenu("&Timeline")
        menu.addMenu("&AI")
        menu.addMenu("&Render")
        menu.addMenu("&Help")

        self.new_project_action = QAction("New Project", self)
        self.new_project_action.triggered.connect(
            self.show_new_project_dialog
        )

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(QApplication.quit)

        file_menu.addAction(self.new_project_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

    # ---------------------------------------------------------
    # Toolbar
    # ---------------------------------------------------------

    def create_toolbar(self):

        self.toolbar = AppToolBar(self)
        self.toolbar.new_project_action.triggered.connect(
            self.show_new_project_dialog
        )
        self.toolbar.import_action.triggered.connect(
            self.show_import_images_dialog
        )

        self.addToolBar(self.toolbar)

    # ---------------------------------------------------------
    # Status Bar
    # ---------------------------------------------------------

    def create_statusbar(self):

        self.status = AppStatusBar(self)

        self.setStatusBar(self.status)

    # ---------------------------------------------------------
    # Panels
    # ---------------------------------------------------------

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

        # Empty central widget
        self.setCentralWidget(QWidget())

        # -------------------------------------------------
        # Controller
        # -------------------------------------------------

        self.workspace_controller = WorkspaceController(
            context=self.context,
            project_panel=self.project_panel,
            asset_panel=self.asset_panel,
            preview_panel=self.preview_panel,
            properties_panel=self.properties_panel,
            statusbar=self.status,
        )

        self.asset_panel.import_requested.connect(
            self.show_import_images_dialog
        )

    def show_new_project_dialog(self):
        """Open the new project dialog and create the project."""

        dialog = NewProjectDialog(self)

        if dialog.exec() != dialog.Accepted:
            return

        success, message = self.workspace_controller.create_project(
            dialog.get_project_name()
        )

        if success:
            QMessageBox.information(
                self,
                "Project Created",
                message,
            )
            return

        QMessageBox.warning(
            self,
            "Unable to Create Project",
            message,
        )

    def show_import_images_dialog(self):
        """Open a folder picker and import images."""

        folder = QFileDialog.getExistingDirectory(
            self,
            "Import Images",
            str(Path("sample_images")),
        )

        if not folder:
            return

        success, message = self.workspace_controller.import_images(
            Path(folder)
        )

        if success:
            QMessageBox.information(
                self,
                "Images Imported",
                message,
            )
            return

        QMessageBox.warning(
            self,
            "Unable to Import Images",
            message,
        )

    # ---------------------------------------------------------
    # Helper
    # ---------------------------------------------------------

    def wrap_panel(self, widget, title):

        dock = QDockWidget(title, self)

        dock.setWidget(widget)

        dock.setFeatures(
            QDockWidget.DockWidgetMovable
            | QDockWidget.DockWidgetFloatable
        )

        return dock
