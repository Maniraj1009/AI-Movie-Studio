from pathlib import Path

from core.asset_manager import AssetManager

manager = AssetManager()

success, message, imported, skipped = manager.import_images(
    Path("sample_images"),
    Path("projects/Earth Stops Spinning"),
)

print(message)
print("Imported:", imported)
print("Skipped:", skipped)