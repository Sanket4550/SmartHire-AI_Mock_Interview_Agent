"""
SmartHire AI Agent
Saves the final interview report as a timestamped text file.
"""

import os
import re
from datetime import datetime


def save_report(student_name, report):
    """Save the report in the reports folder and return its file path."""
    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
    safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", student_name.strip())
    if not safe_name:
        safe_name = "Student"

    filename = os.path.join(
        "reports",
        f"SmartHire_{safe_name}_Interview_Report_{timestamp}.txt"
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)

    print("\nInterview report generated successfully.")
    print("Report file:", filename)
    return filename
