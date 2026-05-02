"""
GUI controller for the Student Grade Tracker using Qt Designer.
"""

import os
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget, QMessageBox, QLineEdit, QLabel, QHBoxLayout

from grade_manager import validate_scores, assign_grades
from file_handler import save_to_csv


class GradeApp(QWidget):
    """Main GUI window for the Student Grade Tracker."""

    def __init__(self) -> None:
        """Loads UI and connects buttons."""
        super().__init__()

        ui_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grade_tracker.ui")
        uic.loadUi(ui_path, self)

        self.setWindowTitle("Student Grade Tracker")
        self.attempts_input.setPlaceholderText("1-4")

        self.score_rows: list[QHBoxLayout] = []
        self.score_inputs: list[QLineEdit] = []

        self.generate_button.clicked.connect(self.generate_score_boxes)
        self.calculate_button.clicked.connect(self.calculate_grades)
        self.clear_button.clicked.connect(self.clear_all)

    def clear_score_boxes(self) -> None:
        """Removes old score boxes."""
        for row in self.score_rows:
            while row.count():
                item = row.takeAt(0)
                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()

        self.score_rows.clear()
        self.score_inputs.clear()

    def generate_score_boxes(self) -> None:
        """Creates score boxes with labels."""
        attempts_text = self.attempts_input.text().strip()

        try:
            attempts = int(attempts_text)
        except ValueError:
            QMessageBox.warning(self, "Error", "Attempts must be a number.")
            return

        if attempts < 1 or attempts > 4:
            QMessageBox.warning(self, "Error", "Attempts must be between 1 and 4.")
            return

        self.clear_score_boxes()

        for index in range(attempts):
            row = QHBoxLayout()
            label = QLabel(f"Score {index + 1}:")
            score_input = QLineEdit()

            row.addWidget(label)
            row.addWidget(score_input)

            self.layout().insertLayout(6 + index, row)

            self.score_rows.append(row)
            self.score_inputs.append(score_input)

        self.status_label.setText("Score boxes created.")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")

    def calculate_grades(self) -> None:
        """Validates input, calculates grades, and saves results to CSV."""
        name = self.name_input.text().strip()

        if name == "":
            QMessageBox.warning(self, "Error", "Name cannot be empty.")
            return

        if len(self.score_inputs) == 0:
            QMessageBox.warning(self, "Error", "Generate score boxes first.")
            return

        scores = []

        try:
            for score_input in self.score_inputs:
                score_text = score_input.text().strip()

                if score_text == "":
                    QMessageBox.warning(self, "Error", "Fill all score boxes.")
                    return

                scores.append(int(score_text))
        except ValueError:
            QMessageBox.warning(self, "Error", "Scores must be numbers.")
            return

        if not validate_scores(scores):
            QMessageBox.warning(self, "Error", "Scores must be 0-100.")
            return

        grades = assign_grades(scores)

        try:
            save_to_csv(name, scores, grades)
        except Exception:
            QMessageBox.critical(self, "Error", "Failed to save file.")
            return

        result = f"Student Name: {name}\n\n"

        for index in range(len(scores)):
            result += f"Score {index + 1}: {scores[index]} | Grade: {grades[index]}\n"

        self.result_box.setPlainText(result)
        self.status_label.setText("Grades calculated and saved.")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")

    def clear_all(self) -> None:
        """Clears all input fields, score boxes, and results."""
        self.name_input.clear()
        self.attempts_input.clear()
        self.attempts_input.setPlaceholderText("1-4")
        self.result_box.clear()
        self.clear_score_boxes()

        self.status_label.setText("Cleared.")
        self.status_label.setStyleSheet("color: gray; font-weight: bold;")