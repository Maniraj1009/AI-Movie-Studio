"""
Startup Manager

Responsible for starting and shutting down
AI Movie Studio.
"""

from app.application import MovieStudioApplication
from app.application_context import ApplicationContext
from gui.main_window import MainWindow


class StartupManager:
    """Coordinates application startup."""

    def __init__(self):
        self.context = ApplicationContext()
        self.application = MovieStudioApplication()
        self.window = MainWindow()

    def run(self):
        """Start the application."""

        self.application.run(self.window)

        self.context.shutdown()
        