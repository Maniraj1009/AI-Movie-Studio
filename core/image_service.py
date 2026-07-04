"""
Image Service
"""

from pathlib import Path

from PySide6.QtGui import QImage


class ImageService:

    @staticmethod
    def get_metadata(image_path: Path) -> dict:

        image = QImage(str(image_path))

        size = image_path.stat().st_size / (1024 * 1024)

        return {
            "filename": image_path.name,
            "width": image.width(),
            "height": image.height(),
            "format": image_path.suffix.upper().replace(".", ""),
            "size": f"{size:.2f} MB",
        }