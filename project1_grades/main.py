"""
Main entry point for the Student Grade Tracker application.
"""

import sys
from PyQt6.QtWidgets import QApplication
from gui import GradeApp


def main() -> None:
    """Starts the application."""
    app = QApplication(sys.argv)
    window = GradeApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()