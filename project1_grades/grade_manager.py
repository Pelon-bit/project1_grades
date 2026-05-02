"""
Handles grade logic.
"""

def validate_scores(scores):
    """Checks scores are 0-100."""
    return all(0 <= s <= 100 for s in scores)


def assign_grades(scores):
    """Assigns letter grades."""
    grades = []
    for s in scores:
        if s >= 90:
            grades.append("A")
        elif s >= 80:
            grades.append("B")
        elif s >= 70:
            grades.append("C")
        elif s >= 60:
            grades.append("D")
        else:
            grades.append("F")
    return grades