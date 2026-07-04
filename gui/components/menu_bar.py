from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMenuBar


class MenuBar(QMenuBar):

    def __init__(self, parent=None):
        super().__init__(parent)

        file_menu = self.addMenu("&File")

        file_menu.addAction(QAction("New Project", self))
        file_menu.addAction(QAction("Open Project", self))
        file_menu.addSeparator()
        file_menu.addAction(QAction("Exit", self))

        self.addMenu("&Edit")
        self.addMenu("&Project")
        self.addMenu("&Tools")
        self.addMenu("&Plugins")
        self.addMenu("&Help")