"""
Startup Manager
"""

from app.application import MovieStudioApplication
from app.application_context import ApplicationContext
from gui.main_window import MainWindow


class StartupManager:
    """Application startup."""

    def __init__(self):

        self.context = ApplicationContext()

        self.application = MovieStudioApplication()

        self.window = MainWindow(
            self.context
        )

    def run(self):

        self.application.run(
            self.window
        )

        self.context.shutdown()