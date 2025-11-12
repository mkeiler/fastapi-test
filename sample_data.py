"""
Script to create a sample XLS file for testing the Event Records Manager application.
Run this script to generate a sample_events.xlsx file.
"""

from openpyxl import Workbook
from datetime import datetime, timedelta

def create_sample_file():
    # Create a new workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Events"

    # Add headers
    headers = ["Academic Registration", "Name", "Event Date", "Event Type", "Message"]
    ws.append(headers)

    # Sample data
    sample_data = [
        ["2023001", "John Doe", datetime(2024, 1, 15), "Workshop", "Attended full session"],
        ["2023002", "Jane Smith", datetime(2024, 1, 16), "Seminar", "Completed with certificate"],
        ["2023003", "Bob Johnson", datetime(2024, 1, 17), "Conference", "Keynote speaker"],
        ["2023004", "Alice Williams", datetime(2024, 1, 18), "Workshop", "Participated actively"],
        ["2023005", "Charlie Brown", datetime(2024, 1, 19), "Seminar", "Attended online"],
        ["2023006", "Diana Prince", datetime(2024, 1, 20), "Conference", "Panel discussion participant"],
        ["2023007", "Eve Anderson", datetime(2024, 1, 21), "Workshop", "Completed all exercises"],
        ["2023008", "Frank Miller", datetime(2024, 1, 22), "Seminar", "Guest speaker"],
        ["2023009", "Grace Lee", datetime(2024, 1, 23), "Conference", "Poster presentation"],
        ["2023010", "Henry Davis", datetime(2024, 1, 24), "Workshop", "First time attendee"],
    ]

    # Add sample data to worksheet
    for row in sample_data:
        ws.append(row)

    # Adjust column widths
    ws.column_dimensions['A'].width = 20
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 15
    ws.column_dimensions['E'].width = 30

    # Save the file
    filename = "sample_events.xlsx"
    wb.save(filename)
    print(f"Sample file created: {filename}")
    print(f"Contains {len(sample_data)} sample event records")

if __name__ == "__main__":
    create_sample_file()
