from app.application import MovieStudioApplication
from gui.main_window import MainWindow


def main():
    app = MovieStudioApplication()
    window = MainWindow()
    app.run(window)


if __name__ == "__main__":
    main()