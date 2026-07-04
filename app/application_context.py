"""
Application Context

Creates and owns all shared application services.
"""

from core.logger import configure_logging
from core.config_manager import ConfigManager
from core.database import DatabaseManager
from core.project_manager import ProjectManager
from core.asset_manager import AssetManager
from core.workspace import WorkspaceManager


class ApplicationContext:
    """Application service container."""

    def __init__(self):

        self.logger = configure_logging()

        self.logger.info("Creating application context...")

        self.config = ConfigManager()

        self.database = DatabaseManager()
        self.database.initialize()

        self.project_manager = ProjectManager(self.database)

        # NEW
        self.asset_manager = AssetManager()

        # NEW
        self.workspace = WorkspaceManager()

        self.logger.info("Application context initialized.")

    def shutdown(self):

        self.logger.info("Shutting down application...")

        self.database.close()

        self.logger.info("Application closed successfully.")