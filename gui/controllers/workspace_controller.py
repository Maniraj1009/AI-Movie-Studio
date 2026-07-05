"""
Workspace Controller
"""

from pathlib import Path

from core.image_service import ImageService


class WorkspaceController:
    """Coordinates communication between panels."""

    def __init__(
        self,
        context,
        project_panel,
        asset_panel,
        preview_panel,
        properties_panel,
        statusbar,
    ):

        self.context = context

        self.project_panel = project_panel
        self.asset_panel = asset_panel
        self.preview_panel = preview_panel
        self.properties_panel = properties_panel
        self.statusbar = statusbar

        self.current_project = None

        self.connect_signals()

        self.load_projects()

    # -------------------------------------------------

    def connect_signals(self):

        self.project_panel.project_selected.connect(
            self.project_selected
        )

        self.asset_panel.image_selected.connect(
            self.image_selected
        )

    # -------------------------------------------------

    def load_projects(self):
        """Load all projects into the sidebar."""

        projects = self.context.project_manager.get_projects()

        self.project_panel.load_projects(projects)

    def create_project(self, project_name: str) -> tuple[bool, str]:
        """Create a project and refresh the project browser."""

        success, message = self.context.project_manager.create_project(
            project_name
        )

        if success:
            self.load_projects()
            self.statusbar.showMessage(message, 4000)

        return success, message

    # -------------------------------------------------

    def project_selected(self, project_name: str):
        """Load images for the selected project."""

        self.current_project = project_name

        project_folder = Path("projects") / project_name

        images = self.context.asset_manager.get_images(
            project_folder
        )

        self.asset_panel.load_images(images)

        self.statusbar.set_project(project_name)
        self.statusbar.set_image_count(len(images))

        self.properties_panel.clear()

        if images:
            self.image_selected(images[0])

    # -------------------------------------------------

    def image_selected(self, image_path: Path):
        """Display the selected image."""

        self.preview_panel.show_image(image_path)

        metadata = ImageService.get_metadata(image_path)

        self.properties_panel.update_properties(
            name=metadata["filename"],
            item_type=metadata["format"],
            size=metadata["size"],
        )

        self.statusbar.set_selection(
            metadata["filename"]
        )
