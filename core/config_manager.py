"""
Configuration Manager

Loads and saves application settings.
"""

from pathlib import Path
import json


CONFIG_FILE = Path("config.json")


DEFAULT_CONFIG = {
    "theme": "dark",
    "language": "en",
    "fps": 30,
    "default_clip_duration": 8,
    "default_resolution": "1920x1080"
}


class ConfigManager:
    """Application configuration manager."""

    def __init__(self):
        self.config = {}
        self.load()

    def load(self):
        """Load configuration."""

        if not CONFIG_FILE.exists():
            self.config = DEFAULT_CONFIG.copy()
            self.save()
            return

        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            self.config = json.load(file)

    def save(self):
        """Save configuration."""

        with open(CONFIG_FILE, "w", encoding="utf-8") as file:
            json.dump(
                self.config,
                file,
                indent=4
            )

    def get(self, key, default=None):
        """Return a configuration value."""

        return self.config.get(key, default)

    def set(self, key, value):
        """Set a configuration value."""

        self.config[key] = value