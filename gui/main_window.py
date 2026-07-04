from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QWidget,
)

from gui.components.menu_bar import MenuBar
from gui.components.sidebar import Sidebar
from gui.pages.dashboard import DashboardPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Movie Studio")

        self.resize(1600, 900)

        self.build_ui()

    def build_ui(self):

        self.setMenuBar(MenuBar(self))

        container = QWidget()

        layout = QHBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(Sidebar())

        layout.addWidget(DashboardPage())

        container.setLayout(layout)

        self.setCentralWidget(container)

        self.statusBar().showMessage("Ready")