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

        self.current_project: str | None = None
        self.current_image: Path | None = None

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

        self.asset_panel.refresh_requested.connect(
            self.refresh_assets
        )

        self.asset_panel.delete_requested.connect(
            self.delete_selected_image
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
        self.current_image = None

        self.asset_panel.set_project_active(True)
        self.refresh_assets()

        self.statusbar.set_project(project_name)

    def refresh_assets(self):
        """Reload images for the current project."""

        if self.current_project is None:
            self.statusbar.showMessage("Select a project first.", 4000)
            return

        images = self._get_current_project_images()

        self.current_image = None
        self.asset_panel.load_images(images)
        self.statusbar.set_image_count(len(images))
        self.statusbar.set_selection("None")
        self.properties_panel.clear()
        self.preview_panel.clear()

        if images:
            self.image_selected(images[0])

    def import_images(self, source_folder: Path) -> tuple[bool, str]:
        """Import images into the current project and refresh assets."""

        if self.current_project is None:
            return False, "Select a project before importing assets."

        success, message, imported, skipped = (
            self.context.asset_manager.import_images(
                source_folder,
                self._get_current_project_folder(),
            )
        )

        if success:
            message = (
                f"{message} Imported: {imported}. Skipped: {skipped}."
            )
            self.refresh_assets()

        self.statusbar.showMessage(message, 5000)

        return success, message

    def delete_selected_image(self) -> tuple[bool, str]:
        """Delete the selected image and refresh assets."""

        image_path = self.asset_panel.get_selected_image()

        if image_path is None:
            message = "Select an image before deleting."
            self.statusbar.showMessage(message, 4000)
            return False, message

        success, message = self.context.asset_manager.delete_image(
            image_path
        )

        if success:
            self.refresh_assets()

        self.statusbar.showMessage(message, 4000)

        return success, message

    # -------------------------------------------------

    def image_selected(self, image_path: Path):
        """Display the selected image."""

        self.current_image = image_path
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

    # -------------------------------------------------

    def _get_current_project_folder(self) -> Path:
        """Return the current project folder."""

        return Path("projects") / str(self.current_project)

    def _get_current_project_images(self) -> list[Path]:
        """Return images for the current project."""

        images = self.context.asset_manager.get_images(
            self._get_current_project_folder()
        )

        return images
