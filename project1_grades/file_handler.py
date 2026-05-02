"""
Handles CSV saving.
"""

import csv
import os


def save_to_csv(name, scores, grades):
    """Saves data to CSV."""
    path = os.path.join(os.path.dirname(__file__), "grades.csv")

    file_exists = os.path.isfile(path)

    with open(path, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["Name", "Scores", "Grades"])

        writer.writerow([name, scores, grades])