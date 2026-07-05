"""
New Project Dialog

Allows the user to create a new AI Movie Studio project.
"""

from __future__ import annotations

from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)


class NewProjectDialog(QDialog):
    """Collect a project name from the user."""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("New Project")
        self.setFixedWidth(420)

        self.build_ui()

    def build_ui(self):
        """Build the dialog interface."""

        layout = QVBoxLayout(self)

        title = QLabel("Project Name")

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Enter project name...")

        layout.addWidget(title)
        layout.addWidget(self.name_edit)

        button_layout = QHBoxLayout()

        cancel_button = QPushButton("Cancel")
        create_button = QPushButton("Create")

        cancel_button.clicked.connect(self.reject)
        create_button.clicked.connect(self.create_project)

        button_layout.addStretch()
        button_layout.addWidget(cancel_button)
        button_layout.addWidget(create_button)

        layout.addSpacing(10)
        layout.addLayout(button_layout)

    def get_project_name(self) -> str:
        """Return the entered project name."""

        return self.name_edit.text().strip()

    def create_project(self):
        """Accept the dialog for controller-backed creation."""

        self.accept()
