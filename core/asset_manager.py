"""
Asset Manager

Handles importing and managing project assets.
"""

from __future__ import annotations

from pathlib import Path
import shutil


SUPPORTED_IMAGE_FORMATS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".bmp",
}


class AssetManager:
    """Handles project assets."""

    def import_images(
        self,
        source_folder: Path,
        project_folder: Path,
    ) -> tuple[bool, str, int, int]:
        """
        Import all supported images.

        Returns:
            (success, message, imported, skipped)
        """

        if not source_folder.exists():
            return False, "Source folder does not exist.", 0, 0

        if not source_folder.is_dir():
            return False, "Source path is not a folder.", 0, 0

        destination = project_folder / "assets" / "images"

        destination.mkdir(
            parents=True,
            exist_ok=True,
        )

        imported = 0
        skipped = 0

        for file in source_folder.iterdir():

            if not file.is_file():
                continue

            if file.suffix.lower() not in SUPPORTED_IMAGE_FORMATS:
                continue

            target = destination / file.name

            if target.exists():
                skipped += 1
                continue

            shutil.copy2(file, target)

            imported += 1

        return (
            True,
            "Images imported successfully.",
            imported,
            skipped,
        )

    def get_images(self, project_folder: Path) -> list[Path]:
        """
        Return all supported image files for a project.
        """

        image_folder = project_folder / "assets" / "images"

        if not image_folder.exists():
            return []

        images = []

        for file in image_folder.iterdir():

            if file.is_file() and file.suffix.lower() in SUPPORTED_IMAGE_FORMATS:
                images.append(file)

        return sorted(images)

    def delete_image(self, image_path: Path) -> tuple[bool, str]:
        """Delete a supported image asset."""

        if not image_path.exists():
            return False, "Image does not exist."

        if not image_path.is_file():
            return False, "Selected asset is not a file."

        if image_path.suffix.lower() not in SUPPORTED_IMAGE_FORMATS:
            return False, "Selected asset is not a supported image."

        image_path.unlink()

        return True, "Image deleted successfully."
