from pathlib import Path
from tempfile import TemporaryDirectory

from core.asset_manager import AssetManager


manager = AssetManager()

with TemporaryDirectory() as temporary_folder:
    root = Path(temporary_folder)

    image_path = root / "scene.png"
    image_path.write_bytes(b"fake image")

    success, message = manager.delete_image(image_path)

    assert success is True
    assert message == "Image deleted successfully."
    assert not image_path.exists()

    success, message = manager.delete_image(image_path)

    assert success is False
    assert message == "Image does not exist."

    text_path = root / "notes.txt"
    text_path.write_text("not an image", encoding="utf-8")

    success, message = manager.delete_image(text_path)

    assert success is False
    assert message == "Selected asset is not a supported image."

print("Asset manager tests passed.")
