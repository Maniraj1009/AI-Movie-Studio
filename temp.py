import sys

from PySide6.QtWidgets import QApplication

from gui.pages.asset_page import AssetPage
from core.asset_manager import AssetManager
from core.workspace import WorkspaceManager


class DummyContext:
    def __init__(self):
        self.asset_manager = AssetManager()
        self.workspace = WorkspaceManager()


app = QApplication(sys.argv)

context = DummyContext()

page = AssetPage(context)

page.load_project("Earth Stops Spinning")

page.resize(1400, 800)
page.show()

app.exec()