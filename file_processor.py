import openpyxl
from datetime import datetime
from typing import List, Dict
import os


def process_xls_file(file_path: str) -> List[Dict]:
    """
    Process XLS/XLSX file and extract event records.
    Expected columns: academic_registration, name, event_date, event_type, message
    """
    records = []

    try:
        # Load the workbook
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook.active

        # Get header row to map column names
        headers = []
        for cell in sheet[1]:
            headers.append(cell.value.lower().strip() if cell.value else "")

        # Process each row (skip header)
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if not any(row):  # Skip empty rows
                continue

            record = {}
            for i, value in enumerate(row):
                if i < len(headers):
                    header = headers[i]

                    # Map column names
                    if "registration" in header or "academic" in header:
                        record["academic_registration"] = str(value) if value else ""
                    elif "name" in header:
                        record["name"] = str(value) if value else ""
                    elif "date" in header:
                        # Handle date parsing
                        if isinstance(value, datetime):
                            record["event_date"] = value
                        elif value:
                            try:
                                record["event_date"] = datetime.strptime(str(value), "%Y-%m-%d")
                            except:
                                try:
                                    record["event_date"] = datetime.strptime(str(value), "%d/%m/%Y")
                                except:
                                    record["event_date"] = datetime.now()
                    elif "type" in header:
                        record["event_type"] = str(value) if value else ""
                    elif "message" in header:
                        record["message"] = str(value) if value else ""

            # Validate required fields
            if record.get("academic_registration") and record.get("name"):
                # Set defaults for missing fields
                if "event_date" not in record:
                    record["event_date"] = datetime.now()
                if "event_type" not in record:
                    record["event_type"] = "Unknown"
                if "message" not in record:
                    record["message"] = ""

                records.append(record)

        workbook.close()

    except Exception as e:
        raise Exception(f"Error processing file: {str(e)}")

    return records
