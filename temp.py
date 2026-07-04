from pathlib import Path
import sys

from PySide6.QtWidgets import QApplication

from gui.pages.asset_page import AssetPage

class DummyContext:
    from core.asset_manager import AssetManager
    asset_manager = AssetManager()

app = QApplication(sys.argv)

page = AssetPage(DummyContext())

page.load_project("Earth Stops Spinning")

page.resize(900, 600)
page.show()

app.exec()