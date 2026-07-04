"""
AI Movie Studio

Entry Point
"""

from app.startup import StartupManager


def main():

    startup = StartupManager()

    startup.run()


if __name__ == "__main__":
    main()