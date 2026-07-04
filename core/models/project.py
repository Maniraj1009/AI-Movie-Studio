"""
Project Model

Represents a project stored in the database.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Project:
    """Project domain model."""

    id: int
    name: str
    created_at: str
    updated_at: str