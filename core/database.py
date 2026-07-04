"""
Database Manager
AI Movie Studio
"""

from pathlib import Path
import sqlite3
from typing import List, Tuple


DATA_FOLDER = Path("data")
DATABASE_FILE = DATA_FOLDER / "movie_studio.db"


class DatabaseManager:
    """Handles all SQLite operations."""

    def __init__(self):
        DATA_FOLDER.mkdir(exist_ok=True)

        self.connection = sqlite3.connect(DATABASE_FILE)
        self.cursor = self.connection.cursor()

    def initialize(self):
        """Create all required tables."""

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            created_at TEXT,
            updated_at TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings(
            key TEXT PRIMARY KEY,
            value TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS plugins(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            enabled INTEGER DEFAULT 1
        )
        """)

        self.connection.commit()

    def create_project(
        self,
        name: str,
        created_at: str,
        updated_at: str
    ) -> None:
        """Insert a new project."""

        self.cursor.execute(
            """
            INSERT INTO projects
            (name, created_at, updated_at)
            VALUES (?, ?, ?)
            """,
            (name, created_at, updated_at)
        )

        self.connection.commit()

    def get_projects(self) -> List[Tuple]:
        """Return every project."""

        self.cursor.execute(
            """
            SELECT id, name, created_at
            FROM projects
            ORDER BY name
            """
        )

        return self.cursor.fetchall()

    def project_exists(self, name: str) -> bool:
        """Check whether a project already exists."""

        self.cursor.execute(
            "SELECT id FROM projects WHERE name=?",
            (name,)
        )

        return self.cursor.fetchone() is not None

    def close(self):
        """Close the database."""

        self.connection.close()