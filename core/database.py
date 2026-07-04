"""
Database Manager
"""

from pathlib import Path
import sqlite3

from core.models import Project


DATA_FOLDER = Path("data")
DATABASE_FILE = DATA_FOLDER / "movie_studio.db"


class DatabaseManager:
    """SQLite database manager."""

    def __init__(self):

        DATA_FOLDER.mkdir(exist_ok=True)

        self.connection = sqlite3.connect(DATABASE_FILE)
        self.cursor = self.connection.cursor()

    def initialize(self):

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
    ):

        self.cursor.execute(
            """
            INSERT INTO projects
            (name, created_at, updated_at)
            VALUES (?, ?, ?)
            """,
            (
                name,
                created_at,
                updated_at,
            ),
        )

        self.connection.commit()

    def get_projects(self) -> list[Project]:
        """Return all projects."""

        self.cursor.execute("""
        SELECT
            id,
            name,
            created_at,
            updated_at
        FROM projects
        ORDER BY name
        """)

        rows = self.cursor.fetchall()

        return [
            Project(
                id=row[0],
                name=row[1],
                created_at=row[2],
                updated_at=row[3],
            )
            for row in rows
        ]

    def project_exists(self, name: str) -> bool:

        self.cursor.execute(
            "SELECT id FROM projects WHERE name=?",
            (name,),
        )

        return self.cursor.fetchone() is not None

    def close(self):

        self.connection.close()