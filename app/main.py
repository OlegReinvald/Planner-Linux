import sys
from PySide6.QtWidgets import QApplication
from app.utils.logging import setup_logging
from app.data.db import init_db
from app.ui.main_window import MainWindow


def main():
    setup_logging()
    init_db()
    app = QApplication(sys.argv)
    w = MainWindow()
    w.resize(900, 600)
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
