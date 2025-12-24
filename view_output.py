import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

print("All records:")
rows = cursor.execute("SELECT * FROM student_marks").fetchall()
for row in rows:
    print(row)

print("\nAverage marks per subject:")
avg_rows = cursor.execute("""
    SELECT subject, ROUND(AVG(marks), 2)
    FROM student_marks
    GROUP BY subject
""").fetchall()

for row in avg_rows:
    print(row)

conn.close()
