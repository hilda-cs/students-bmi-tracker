"""CSV persistence for student records."""
import csv
import os

DATA_FILE = "students_records.csv"
FIELDNAMES = ["ID", "Name", "Gender", "Age", "Height", "Weight", "BMI", "Status"]

def load_students_from_file():

    students = []
    if not os.path.exists(DATA_FILE):
        return students

    try:
        with open(DATA_FILE, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    "ID": int(row["ID"]),
                    "Name": row["Name"],
                    "Gender": row["Gender"],
                    "Age": int(row["Age"]),
                    "Height": float(row["Height"]),
                    "Weight": float(row["Weight"]),
                    "BMI": float(row["BMI"]),
                    "Status": row["Status"]
                })
    except Exception as e:
        print(f"Error loading file: {e}")

    return students

def save_students_to_file(students):
    
    
    try:
        with open(DATA_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(students)
    except Exception as e:
        print(f"Error saving to file: {e}")
