import sqlite3
import csv

# Create database file
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS student_marks (
    student_id INTEGER,
    name TEXT,
    subject TEXT,
    marks INTEGER,
    semester INTEGER
)
""")

# Read CSV and insert data
with open("student_marks.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute("""
        INSERT INTO student_marks VALUES (?, ?, ?, ?, ?)
        """, (
            row["student_id"],
            row["name"],
            row["subject"],
            row["marks"],
            row["semester"]
        ))

conn.commit()
conn.close()

print("Database created and data inserted successfully!")
