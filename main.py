# Assignment5.py
# Course: IT3883/Section W01
# Student Name: Christian Scott
# Assignment Number: Lab 5
# Due Date: 11/18/2025
# Description: This program reads a file containing temperature readings for different days of the week and stores them in an SQLite database. It then calculates and prints the average temperature for Sunday and Thursday.
# Resources used: W3Schools, coodeacademy, and course materials.D


# SQLite database
DB_FILE = "temperatures.db"                     

# Connect to the database
conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()

# Table creation
    # Deletes the table named readings if they already exist.
cur.execute("DROP TABLE IF EXISTS readings")
cur.execute("""
    CREATE TABLE readings (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Day_Of_Week TEXT,
        Temperature_Value REAL
    )
""")

# Read input file and edit table
with open("Assignment5input.txt", "r") as f:
    rows = []
    for line in f:
        line = line.strip()
        if not line:
            continue
        # Split strings into day and value. The last part is the number.
        day, value = line.rsplit(" ", 1)
        rows.append((day, float(value)))

# Bulk inserts.
cur.executemany(
    "INSERT INTO readings (Day_Of_Week, Temperature_Value) VALUES (?, ?)",
    rows
)
conn.commit()

# Averages for Sunday and Thursday 
cur.execute("SELECT AVG(Temperature_Value) FROM readings WHERE Day_Of_Week = 'Sunday'")
avg_sunday = cur.fetchone()[0]

cur.execute("SELECT AVG(Temperature_Value) FROM readings WHERE Day_Of_Week = 'Thursday'")
avg_thursday = cur.fetchone()[0]

# Print results
print(f"Average temperature for Sunday:   {avg_sunday:.2f}")
print(f"Average temperature for Thursday: {avg_thursday:.2f}")

conn.close()
